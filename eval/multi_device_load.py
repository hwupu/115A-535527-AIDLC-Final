"""D8 (#100): how long each device waits when several record at the same time.

Each simulated device is one nurse session with its own WebSocket, as the browser opens it.
In every round all devices send one recording at the same moment (the worst case), and the
script times, from the moment the audio is sent:
  transcript  the line appears              (stt, one clip at a time: INFERENCE_LOCK)
  speakers    the line is labelled          (only with SPEAKER_ROLES=on, #102)
  draft       the AI draft has been updated (llm, Ollama)
A device keeps its session across rounds, so its transcript grows as in a real interview.
Sessions are deleted at the end. Recordings stay local (evidence/stt-audio/, gitignored).

Run against a running stack, from services/api:
  uv run python ../../eval/multi_device_load.py --api http://127.0.0.1:18000 --devices 1 2 3 4
"""
import argparse
import asyncio
import json
import time
from pathlib import Path

import httpx
from websockets.asyncio.client import connect

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument("--api", default="http://127.0.0.1:8000")
parser.add_argument("--audio", type=Path, nargs="+",
                    default=sorted((ROOT / "evidence" / "stt-audio").glob("*_plain.*")))
parser.add_argument("--devices", type=int, nargs="+", default=[1, 2, 3])
parser.add_argument("--rounds", type=int, default=5)
parser.add_argument("--timeout", type=float, default=240)
parser.add_argument("--label", default="", help="free text stored with each row, e.g. stt=cuda")
parser.add_argument("--out", type=Path, default=ROOT / "evidence" / "load-test.jsonl")
parser.add_argument("--report", action="store_true",
                    help="run nothing; print the tables for the rows already in --out, per label")
args = parser.parse_args()


async def record(ws, audio, start):
    """Send one recording as the browser does; return seconds until each event (None = never)."""
    await ws.send(json.dumps({"type": "recording.start"}))
    await ws.send(json.dumps({"type": "recording.stop"}))
    await start.wait()
    await ws.send(audio)
    sent = time.monotonic()
    times = {"transcript": None, "speakers": None, "draft": None, "error": None}
    while True:
        event = json.loads(await asyncio.wait_for(ws.recv(), args.timeout))
        took = round(time.monotonic() - sent, 2)
        kind = event.get("type")
        if kind == "transcript.segment" and times["transcript"] is None:
            times["transcript"] = took
        elif kind == "transcript.speaker" and times["speakers"] is None:
            times["speakers"] = took
        elif kind == "error":
            times["error"] = event.get("code")
            if event.get("code") == "stt_unavailable":
                return times
        elif kind == "status" and times["transcript"] is not None:
            times["draft"] = took if event.get("llm") == "ok" else None
            return times


async def device(client, n, clips, rounds, ready, starts, rows, devices):
    sid = (await client.post("/sessions", json={"created_by": "nurse"})).json()["session_id"]
    url = args.api.replace("http", "ws", 1) + f"/sessions/{sid}/ws?role=nurse"
    try:
        async with connect(url, max_size=None) as ws:
            await ws.recv()  # the status sent on connect
            for r in range(rounds):
                clip = clips[(n * rounds + r) % len(clips)]
                ready[r].release()
                try:
                    times = await record(ws, clip.read_bytes(), starts[r])
                except TimeoutError:
                    times = {"transcript": None, "speakers": None, "draft": None,
                             "error": "timeout"}
                rows.append({"devices": devices, "round": r + 1, "device": n + 1,
                             "clip": clip.name, "label": args.label, **times})
    finally:
        await client.delete(f"/sessions/{sid}")


async def level(devices):
    rows = []
    ready = [asyncio.Semaphore(0) for _ in range(args.rounds)]
    starts = [asyncio.Event() for _ in range(args.rounds)]
    async with httpx.AsyncClient(base_url=args.api, timeout=30) as client:
        tasks = [asyncio.create_task(device(client, n, args.audio, args.rounds, ready, starts,
                                            rows, devices)) for n in range(devices)]
        for r in range(args.rounds):
            for _ in range(devices):  # every device has finished the last round
                await ready[r].acquire()
            await asyncio.sleep(1)
            starts[r].set()
        await asyncio.gather(*tasks)
    return rows


def pct(values, p):
    values = sorted(values)
    return values[min(len(values) - 1, round(p / 100 * (len(values) - 1)))] if values else None


def summary(rows):
    print(f"{'devices':>7} {'n':>3} {'fail':>4} | {'transcript p50/p95':>18} | "
          f"{'speakers p50/p95':>16} | {'draft p50/p95':>14}")
    for devices in sorted({r["devices"] for r in rows}):
        group = [r for r in rows if r["devices"] == devices]
        fails = sum(r["draft"] is None for r in group)
        cells = []
        for key in ("transcript", "speakers", "draft"):
            values = [r[key] for r in group if r[key] is not None]
            cells.append(f"{pct(values, 50)}/{pct(values, 95)}" if values else "—")
        print(f"{devices:>7} {len(group):>3} {fails:>4} | {cells[0]:>18} | {cells[1]:>16} | "
              f"{cells[2]:>14}")


async def main():
    if args.report:
        rows = [json.loads(line) for line in args.out.read_text(encoding="utf-8").splitlines()]
        for label in dict.fromkeys(r["label"] for r in rows):
            print(f"\n## {label}")
            summary([r for r in rows if r["label"] == label])
        return
    if not args.audio:
        raise SystemExit("no recordings: put them in evidence/stt-audio/ or pass --audio")
    rows = []
    for devices in args.devices:
        found = await level(devices)
        rows += found
        print(f"{devices} device(s): {len(found)} recordings done")
    print()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("a", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    summary(rows)


asyncio.run(main())
