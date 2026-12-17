"""Summarize simulated voice-triage audit events from a read-only SQLite database."""

import argparse
from collections import Counter
from datetime import datetime
import json
import math
from pathlib import Path
import sqlite3


def percentile(values, fraction):
    if not values:
        return None
    ordered = sorted(values)
    position = (len(ordered) - 1) * fraction
    lower = math.floor(position)
    upper = math.ceil(position)
    return round(ordered[lower] + (ordered[upper] - ordered[lower]) * (position - lower), 3)


def summarize(values):
    return {"n": len(values), "p50": percentile(values, 0.5), "p95": percentile(values, 0.95)}


def event_time(event):
    return datetime.fromisoformat(event["at"].replace("Z", "+00:00"))


def analyze(db, visits):
    rows = db.execute(
        "SELECT session_id, data FROM sessions ORDER BY id"
    )
    output = []
    found = set()
    latencies = []
    excluded_latencies = 0
    for session_id, raw in rows:
        visit = json.loads(raw).get("visit_no")
        if visits and visit not in visits:
            continue
        found.add(visit)
        events = [
            json.loads(data) for (data,) in db.execute(
                "SELECT data FROM audit_events WHERE session_id = ? ORDER BY id",
                (session_id,),
            )
        ]
        counts = Counter(event["type"] for event in events)
        start = next((event for event in events if event["type"] == "session_claimed"), None)
        if start is None:
            start = next((event for event in events if event["type"] == "session_created"), None)
        confirmation = next((event for event in events if event["type"] == "report_confirmed"), None)
        seconds = None
        if start and confirmation:
            elapsed = (event_time(confirmation) - event_time(start)).total_seconds()
            if elapsed >= 0:
                seconds = elapsed

        edit_actions = 0
        changed_fields = set()
        draft_acceptances = 0
        for event in events:
            payload = event.get("payload", {})
            if event["type"] == "field_edit":
                if payload.get("kind") == "confirm":
                    draft_acceptances += 1
                elif (
                    payload.get("kind") == "edit"
                    and "value" in payload.get("before", {})
                    and "value" in payload.get("after", {})
                    and payload["before"]["value"] != payload["after"]["value"]
                ):
                    edit_actions += 1
                    changed_fields.add(payload["path"])
            elif event["type"] == "ai_extract":
                latency = payload.get("metadata", {}).get("seconds")
                if type(latency) in (int, float) and math.isfinite(latency) and latency >= 0:
                    latencies.append(latency)
                else:
                    excluded_latencies += 1

        output.append({
            "visit": visit if visits else len(output) + 1,
            "confirmation_start_event": start["type"] if start else None,
            "confirmation_seconds": seconds,
            "value_edit_actions": edit_actions,
            "distinct_fields_changed": len(changed_fields),
            "draft_acceptances": draft_acceptances,
            "successful_extractions": counts["ai_extract"],
        })

    return {
        "sessions": output,
        "missing_visits": sorted(set(visits) - found),
        "confirmation_seconds": summarize([
            row["confirmation_seconds"] for row in output
            if row["confirmation_seconds"] is not None
        ]),
        "llm_latency_seconds": summarize(latencies),
        "extractions_missing_valid_latency": excluded_latencies,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path, help="SQLite database containing simulated sessions")
    parser.add_argument("--visit", action="append", default=[], help="Exact simulated visit number, repeatable")
    args = parser.parse_args()
    if any(not visit.startswith("SIM-") or not visit[4:].isascii() or not visit[4:].isdigit() for visit in args.visit):
        parser.error("--visit requires a simulated visit number such as SIM-000008")
    try:
        with sqlite3.connect(args.database.resolve().as_uri() + "?mode=ro", uri=True) as db:
            result = analyze(db, args.visit)
    except (sqlite3.Error, ValueError, KeyError, TypeError) as error:
        parser.error(f"Unable to read compatible audit data ({type(error).__name__})")
    print(json.dumps(result, indent=2, allow_nan=False))
    return 1 if result["missing_visits"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
