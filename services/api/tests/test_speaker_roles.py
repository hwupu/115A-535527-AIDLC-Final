"""Speaker roles (#102), behind SPEAKER_ROLES (off by default): with it off nothing changes."""

import asyncio
import time

import httpx
from fastapi.testclient import TestClient

from app import main as api
from app.main import app

CLIP = {
    "segments": [
        {"text": "今天哪裡不舒服？", "start": 0.2, "end": 1.4},
        {"text": "我在家量體溫39度", "start": 1.6, "end": 3.0},
        {"text": "耳溫三十八點五", "start": 3.2, "end": 4.4},
    ],
    "duration": 4.6,
}


def fake_services(monkeypatch, roles=None, speakers_fail=False):
    """Fake STT, /speakers and /extract; return what was sent to /extract and /speakers."""
    sent = {"extract": [], "speakers": []}

    class FakeServices:
        async def __aenter__(self):
            return self

        async def __aexit__(self, *args):
            pass

        async def post(self, url, **kwargs):
            request = httpx.Request("POST", url)
            if url.endswith("/transcribe"):
                return httpx.Response(200, json={"model": "fake", **CLIP}, request=request)
            if url.endswith("/speakers"):
                lines = kwargs["json"]["lines"]
                sent["speakers"].append(lines)
                if speakers_fail:
                    return httpx.Response(503, json={"detail": "down"}, request=request)
                by_text = roles or {}
                reply = {line["id"]: by_text.get(line["text"], "unknown") for line in lines}
                return httpx.Response(200, json={"speakers": reply}, request=request)
            sent["extract"].append(kwargs["json"]["transcript"])
            return httpx.Response(200, json={"fields": {}}, request=request)

    monkeypatch.setattr("app.main.httpx.AsyncClient", lambda **kwargs: FakeServices())
    return sent


def record_one_clip(client, sid):
    with client.websocket_connect(f"/sessions/{sid}/ws?role=nurse") as ws:
        assert ws.receive_json()["type"] == "status"
        ws.send_json({"type": "recording.start"})
        ws.send_json({"type": "recording.stop"})
        ws.send_bytes(b"webm")
        ws.send_json({"type": "recording.start"})
        starts, messages = 0, []
        while starts < 2:
            message = ws.receive_json()
            messages.append(message)
            starts += message["type"] == "recording.state" and message["recording"]
    return messages


def wait_for(check, seconds=5):
    end = time.monotonic() + seconds
    while not check():
        assert time.monotonic() < end, "timed out"
        time.sleep(0.02)


def new_session(client):
    return client.post("/sessions", json={"created_by": "nurse"}).json()["session_id"]


def test_off_by_default_one_line_per_recording_and_no_role_edits(monkeypatch):
    sent = fake_services(monkeypatch)
    client = TestClient(app)
    sid = new_session(client)
    record_one_clip(client, sid)
    session = client.get(f"/sessions/{sid}").json()
    assert session["features"] == {"speaker_roles": False}
    assert [s["speaker"] for s in session["segments"]] == ["nurse"]
    assert sent["speakers"] == []
    assert "：" not in sent["extract"][-1]  # no labels sent to the model
    seg = session["segments"][0]["segment_id"]
    res = client.patch(f"/sessions/{sid}/segments/{seg}", json={"speaker": "patient"})
    assert res.status_code == 409


def test_on_splits_lines_labels_them_and_sends_a_labelled_transcript(monkeypatch):
    monkeypatch.setattr("app.main.SPEAKER_ROLES", True)
    roles = {"今天哪裡不舒服？": "nurse", "我在家量體溫39度": "patient", "耳溫三十八點五": "nurse"}
    sent = fake_services(monkeypatch, roles)
    client = TestClient(app)
    sid = new_session(client)
    messages = record_one_clip(client, sid)
    # Lines show at once as 「AI 判斷中」, then the labels follow.
    shown = [m for m in messages if m["type"] == "transcript.segment"]
    assert {(m["speaker"], m["speaker_source"]) for m in shown} == {("unknown", "pending")}
    labelled = [m for m in messages if m["type"] == "transcript.speaker"]
    assert [m["speaker"] for m in labelled] == ["nurse", "patient", "nurse"]
    segments = client.get(f"/sessions/{sid}").json()["segments"]
    assert [(s["text"], s["start"], s["speaker"], s["speaker_source"]) for s in segments] == [
        ("今天哪裡不舒服？", 0.2, "nurse", "ai"),
        ("我在家量體溫39度", 1.6, "patient", "ai"),
        ("耳溫三十八點五", 3.2, "nurse", "ai"),
    ]
    assert (
        sent["extract"][-1]
        == "護理師：今天哪裡不舒服？\n病患：我在家量體溫39度\n護理師：耳溫三十八點五"
    )


def test_unsure_or_failed_labelling_leaves_lines_unknown_and_unlabelled(monkeypatch):
    monkeypatch.setattr("app.main.SPEAKER_ROLES", True)
    sent = fake_services(monkeypatch, speakers_fail=True)
    client = TestClient(app)
    sid = new_session(client)
    record_one_clip(client, sid)
    segments = client.get(f"/sessions/{sid}").json()["segments"]
    assert {(s["speaker"], s["speaker_source"]) for s in segments} == {("unknown", None)}
    assert sent["extract"][-1] == "今天哪裡不舒服？\n我在家量體溫39度\n耳溫三十八點五"


def test_nurse_correction_is_audited_redrafts_and_is_never_overwritten(monkeypatch):
    monkeypatch.setattr("app.main.SPEAKER_ROLES", True)
    monkeypatch.setattr("app.main.REDRAFT_DELAY", 0)
    sent = fake_services(monkeypatch, {"我在家量體溫39度": "nurse"})  # the AI got it wrong
    with TestClient(app) as client:  # keeps the loop alive for the background re-draft
        sid = new_session(client)
        record_one_clip(client, sid)
        seg = client.get(f"/sessions/{sid}").json()["segments"][1]
        drafts = len(sent["extract"])
        url = f"/sessions/{sid}/segments/{seg['segment_id']}"
        res = client.patch(url, json={"speaker": "patient"})
        assert res.status_code == 200
        assert res.json()["speaker"] == "patient" and res.json()["speaker_source"] == "nurse"
        wait_for(lambda: len(sent["extract"]) > drafts)
        assert "病患：我在家量體溫39度" in sent["extract"][-1]  # re-drafted with the fix
        events = client.get(f"/sessions/{sid}/audit").json()
        edit = next(e for e in events if e["type"] == "speaker_edit")
        assert edit["payload"] == {
            "segment_id": seg["segment_id"],
            "before": "nurse",
            "after": "patient",
        }
        # A later recording relabels lines, but never one the nurse set.
        record_one_clip(client, sid)
        segments = client.get(f"/sessions/{sid}").json()["segments"]
        assert segments[1]["speaker"] == "patient" and segments[1]["speaker_source"] == "nurse"
        bad = client.patch(url, json={"speaker": "doctor"})
        assert bad.status_code == 422


def test_fixes_land_at_once_while_a_draft_runs_and_share_one_redraft(monkeypatch):
    """Live test 12/13: each tap waited for the session lock and its own draft, so taps queued
    and older replies flipped the label back. Now a tap returns at once; one draft follows."""
    monkeypatch.setattr("app.main.SPEAKER_ROLES", True)
    monkeypatch.setattr("app.main.REDRAFT_DELAY", 0.3)
    sent = fake_services(monkeypatch)
    with TestClient(app) as client:
        sid = new_session(client)
        record_one_clip(client, sid)
        segs = [s["segment_id"] for s in client.get(f"/sessions/{sid}").json()["segments"]]
        drafts = len(sent["extract"])
        busy = asyncio.Lock()
        client.portal.call(busy.acquire)  # a recording is still being labelled and drafted
        monkeypatch.setitem(api.locks, sid, busy)
        for seg, role in zip(segs, ["nurse", "patient", "nurse"], strict=True):
            res = client.patch(f"/sessions/{sid}/segments/{seg}", json={"speaker": role})
            assert res.status_code == 200
        session = client.get(f"/sessions/{sid}").json()
        assert [s["speaker"] for s in session["segments"]] == ["nurse", "patient", "nurse"]
        client.portal.call(busy.release)
        wait_for(lambda: len(sent["extract"]) > drafts)
        time.sleep(0.5)
        assert len(sent["extract"]) == drafts + 1


def test_no_extra_redraft_when_a_recordings_draft_already_read_the_fix(monkeypatch):
    """Live test 12/13: three fixes made while a recording was labelled gave four drafts."""
    monkeypatch.setattr("app.main.SPEAKER_ROLES", True)
    monkeypatch.setattr("app.main.REDRAFT_DELAY", 0.2)
    sent = fake_services(monkeypatch)
    with TestClient(app) as client:
        sid = new_session(client)
        record_one_clip(client, sid)
        seg = client.get(f"/sessions/{sid}").json()["segments"][0]["segment_id"]
        busy = asyncio.Lock()
        client.portal.call(busy.acquire)  # the recording is still being labelled
        monkeypatch.setitem(api.locks, sid, busy)
        client.patch(f"/sessions/{sid}/segments/{seg}", json={"speaker": "nurse"})
        drafts = len(sent["extract"])
        client.portal.call(api._draft, sid)  # the recording's own draft reads the fix
        client.portal.call(busy.release)
        time.sleep(0.6)
        assert len(sent["extract"]) == drafts + 1
