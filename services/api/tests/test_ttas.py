"""TTAS reference level (#115): a rule-table lookup, never the LLM; the nurse decides 檢傷級數."""

from fastapi.testclient import TestClient

from app.main import app
from app.ttas import reference

client = TestClient(app)


def vitals(**kw):
    return {f"measurement.vitals.{k}": v for k, v in kw.items()}


def test_s03_dyspnoea_with_spo2_93_is_reference_level_3():
    r = reference("喘到走不動", vitals(spo2=93))
    assert r["status"] == "matched"
    assert r["level"] == 3
    assert r["complaint"] == {"code": "A0101", "name": "呼吸短促"}
    assert r["criterion"]["code"] == "A010110"  # 輕度呼吸窘迫(92-94%)


def test_spo2_bands_follow_the_table():
    assert reference("喘", vitals(spo2=89))["level"] == 1
    assert reference("喘", vitals(spo2=91))["level"] == 2
    assert reference("喘", vitals(spo2=94))["level"] == 3


def test_normal_spo2_alone_gives_no_level_and_lists_what_the_nurse_must_assess():
    r = reference("胸悶", vitals(spo2=96))
    assert r["status"] == "needs_assessment"
    assert r["level"] is None
    texts = {c["text"] for c in r["to_assess"]}
    assert "疑似心因性胸痛/胸悶" in texts
    assert "休克" in texts


def test_complaint_specific_criteria_are_listed_before_the_shared_ones():
    # The screen shows the first three: for 胸悶 they must be the chest-pain rows, not 休克/無意識.
    first = reference("胸悶", vitals(spo2=96))["to_assess"]
    assert [c["text"] for c in first[:3]] == [
        "急性中樞重度疼痛(8-10)",
        "疑似心因性胸痛/胸悶",
        "急性撕裂性疼痛",
    ]
    assert all(c["specific"] for c in first[:3])
    assert first[-1]["specific"] is False


def test_several_complaints_take_the_most_severe_numeric_match():
    r = reference("發燒、咳嗽、喉嚨痛", vitals(spo2=91, temp_c=38.5))
    assert [c["code"] for c in r["matched_complaints"]] == ["A0103", "A1302"]
    assert r["level"] == 2


def test_core_temperature_over_41_is_level_1_for_fever():
    r = reference("發燒", vitals(temp_c=41.5))
    assert r["level"] == 1
    assert r["criterion"]["code"] == "A130204"


def test_missing_or_unknown_complaint_is_not_guessed():
    assert reference(None, vitals(spo2=85))["status"] == "no_complaint"
    r = reference("頭暈", vitals(spo2=85))
    assert r["status"] == "unknown_complaint"
    assert r["level"] is None


def test_endpoint_uses_current_fields_and_marks_drafts():
    sid = client.post("/sessions", json={"created_by": "nurse"}).json()["session_id"]
    client.patch(f"/sessions/{sid}/fields", json={"path": "chief_complaint", "value": "喘"})
    client.patch(f"/sessions/{sid}/fields", json={"path": "measurement.vitals.spo2", "value": 93})
    r = client.get(f"/sessions/{sid}/ttas-reference").json()
    assert r["level"] == 3
    assert r["uses_drafts"] is False
    assert "護理師" in r["note"]


def test_confirm_records_reference_beside_the_nurses_level_and_never_sets_it():
    sid = client.post("/sessions", json={"created_by": "nurse"}).json()["session_id"]
    client.patch(f"/sessions/{sid}/fields", json={"path": "chief_complaint", "value": "喘"})
    client.patch(f"/sessions/{sid}/fields", json={"path": "measurement.vitals.spo2", "value": 93})
    client.post(f"/sessions/{sid}/claim")
    assert client.post(f"/sessions/{sid}/confirm", json={"triage_level": 2}).status_code == 200
    assert client.get(f"/sessions/{sid}/report").json()["triage_level"] == 2
    events = client.get(f"/sessions/{sid}/audit").json()
    level = next(e for e in events if e["type"] == "level_entered")
    assert level["payload"]["triage_level"] == 2
    assert level["payload"]["ttas_reference_level"] == 3


def test_no_level_while_an_input_is_an_unconfirmed_ai_draft():
    # #140 review: an AI draft (e.g. 血氧百分之八十八 misread as 100) must not produce a level.
    from app.main import ttas_for

    def field(value, status):
        return {"value": value, "status": status, "source_span": None, "source": "ai"}

    d = {
        "fields": {
            "chief_complaint": field("喘", "護理師已確認"),
            "measurement.vitals.spo2": field(93, "AI 草稿"),
            "measurement.vitals.temp_c": field(None, "未提及"),
        }
    }
    r = ttas_for(d)
    assert r["status"] == "awaiting_confirmation"
    assert r["level"] is None and r["criterion"] is None and r["to_assess"] == []
    d["fields"]["measurement.vitals.spo2"]["status"] = "護理師已確認"
    assert ttas_for(d)["level"] == 3


def test_matched_level_lists_every_stricter_criterion_to_assess():
    # #140 review: S03 at level 3 must still show the seven level 1-2 criteria (休克, 意識改變...).
    r = reference("喘", vitals(spo2=93))
    assert r["level"] == 3
    assert len(r["to_assess"]) == 7
    assert all(c["level"] < 3 for c in r["to_assess"])
    assert {"休克", "意識程度改變(GCS9-13)"} <= {c["text"] for c in r["to_assess"]}


# #143: codes must equal the 編碼 column of the official table, not a numbering of our own.
def test_codes_match_the_official_table():
    from app.ttas import COMPLAINTS

    code_of = {
        (complaint, text): code
        for complaint, spec in COMPLAINTS.items()
        for code, text, _, _ in spec["criteria"]
    }
    # Spot checks against 急診五級檢傷分類基準修正版（成人非外傷）.
    assert code_of[("A0101", "無呼吸窘迫徵象")] == "A010116"
    assert code_of[("A0103", "急性咳嗽，生命徵象正常")] == "A010310"
    assert code_of[("A0202", "疑似心因性胸痛/胸悶")] == "A020210"
    assert code_of[("A0202", "急性周邊輕度疼痛(<4)-肋膜性/胸壁")] == "A020220"
    assert code_of[("A1302", "紫斑或瘀斑，病容明顯")] == "A130210"


def test_the_source_names_the_version_and_the_official_page():
    from app import ttas

    assert "108.6.11" in ttas.__doc__
    assert "https://dep.mohw.gov.tw/doma/cp-5037-57687-106.html" in ttas.__doc__


# #141: a complaint the patient denies is not matched ("發燒，沒有喘" is fever only).
def test_denied_complaints_are_not_matched():
    def codes(text):
        return [c["code"] for c in reference(text, {})["matched_complaints"]]

    assert codes("發燒，沒有喘") == ["A1302"]
    assert codes("喘，無發燒") == ["A0101"]
    assert codes("不喘，咳嗽") == ["A0103"]
    assert codes("咳嗽，否認胸痛、發燒") == ["A0103"]  # the denial covers the whole list
    assert codes("沒有胸痛或胸悶，喘") == ["A0101"]
    assert reference("沒有發燒", vitals(temp_c=41.5))["status"] == "unknown_complaint"


def test_negation_does_not_reach_past_other_words():
    def codes(text):
        return [c["code"] for c in reference(text, {})["matched_complaints"]]

    assert codes("沒有發燒很喘") == ["A0101"]  # 喘 is not denied
    assert codes("胸口不舒服、喘") == ["A0101"]
    assert codes("吸不到氣") == ["A0101"]  # the synonym itself contains 不
    assert codes("喘不過氣，咳嗽不止") == ["A0101", "A0103"]
    assert codes("發燒，沒有喘，但是又喘起來") == ["A0101", "A1302"]  # one plain mention is enough


# #142: the audit keeps what the reference rested on.
def test_level_entered_records_table_version_rule_and_input_status():
    from app.ttas import TABLE_VERSION

    sid = client.post("/sessions", json={"created_by": "nurse"}).json()["session_id"]
    client.patch(f"/sessions/{sid}/fields", json={"path": "chief_complaint", "value": "喘"})
    client.patch(f"/sessions/{sid}/fields", json={"path": "measurement.vitals.spo2", "value": 93})
    client.post(f"/sessions/{sid}/claim")
    client.post(f"/sessions/{sid}/confirm", json={"triage_level": 2})
    events = client.get(f"/sessions/{sid}/audit").json()
    payload = next(e for e in events if e["type"] == "level_entered")["payload"]
    assert payload["triage_level"] == 2 and payload["ttas_reference_level"] == 3
    assert payload["ttas_table_version"] == TABLE_VERSION
    assert "108.6.11" in TABLE_VERSION
    assert payload["ttas_status"] == "matched"
    assert payload["ttas_complaint_code"] == "A0101"
    assert payload["ttas_criterion_code"] == "A010110"  # 輕度呼吸窘迫(92-94%)
    assert payload["ttas_inputs"]["chief_complaint"]["value"] == "喘"
    assert payload["ttas_inputs"]["measurement.vitals.spo2"]["value"] == 93
    assert payload["ttas_inputs"]["measurement.vitals.spo2"]["status"]
    assert set(payload["ttas_inputs"]) == {
        "chief_complaint",
        "measurement.vitals.spo2",
        "measurement.vitals.temp_c",
    }
