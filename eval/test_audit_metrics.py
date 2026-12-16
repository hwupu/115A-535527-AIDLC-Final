import json
import sqlite3

import pytest

from audit_metrics import analyze


@pytest.fixture
def db():
    with sqlite3.connect(":memory:") as connection:
        connection.executescript("""
            CREATE TABLE sessions (id INTEGER, session_id TEXT, data TEXT);
            CREATE TABLE audit_events (id INTEGER PRIMARY KEY, session_id TEXT, data TEXT);
        """)
        connection.execute(
            "INSERT INTO sessions VALUES (1, 'session', ?)",
            (json.dumps({"visit_no": "SIM-000008"}),),
        )
        yield connection


def record(db, event_type, seconds, payload=None):
    event = {"type": event_type, "at": f"2026-12-16T00:00:{seconds:02d}+00:00",
             "payload": payload or {}}
    db.execute("INSERT INTO audit_events (session_id, data) VALUES ('session', ?)",
               (json.dumps(event),))


def test_direct_intake_metrics(db):
    record(db, "session_created", 0)
    record(db, "ai_extract", 1, {"metadata": {"seconds": 2}})
    record(db, "ai_extract", 2, {"metadata": {"seconds": 10}})
    record(db, "ai_extract", 3)
    record(db, "field_edit", 4, {"kind": "confirm"})
    record(db, "field_edit", 5, {
        "kind": "edit", "path": "chief_complaint",
        "before": {"value": "draft"}, "after": {"value": "edited"},
    })
    record(db, "report_confirmed", 6)

    result = analyze(db, ["SIM-000008", "SIM-000010"])
    assert result["sessions"] == [{
        "visit": "SIM-000008",
        "confirmation_start_event": "session_created",
        "confirmation_seconds": 6,
        "value_edit_actions": 1,
        "distinct_fields_changed": 1,
        "draft_acceptances": 1,
        "successful_extractions": 3,
    }]
    assert result["confirmation_seconds"] == {"n": 1, "p50": 6, "p95": 6}
    assert result["llm_latency_seconds"] == {"n": 2, "p50": 6, "p95": 9.6}
    assert result["extractions_missing_valid_latency"] == 1
    assert result["missing_visits"] == ["SIM-000010"]


def test_patient_first_starts_at_nurse_claim(db):
    record(db, "session_created", 0)
    record(db, "intake_finished", 15)
    record(db, "session_claimed", 30)
    record(db, "report_confirmed", 38)

    [session] = analyze(db, ["SIM-000008"])["sessions"]
    assert session["confirmation_start_event"] == "session_claimed"
    assert session["confirmation_seconds"] == 8
