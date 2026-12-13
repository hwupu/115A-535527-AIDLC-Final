# User tests U01–U04 gathered into one file (testers A–D)
- Date: 2026-12-13
- Author: 張棨翔
- Tool / model: Claude Code / Opus 5.5
- PR: —

## Prompt
「那也把原本問的題目和回答給我整理成md檔案」. Earlier in the conversation: the test data for testers A–D, and the
facilitator's data from the runs.

## Output summary
- `docs/cp3/USER_TESTS_U01-U04.md`:
  - the questionnaire questions as printed, with each tester's ratings and answers, and what each answer led to;
  - the triage interview of both runs, split into nurse questions and patient answers, with misheard words marked;
  - the timeline and edits from the audit log;
  - the limits.
- Read-only queries to the demo api for SIM-000008 and SIM-000010. No data changed.

## Outcome
- Kept: answers verbatim from `docs/cp2/USER_TEST_PROTOCOL.md`; transcript text as stored.
- Changed: none.
- Rejected (and why):
  - a Q6 answer for D: none was recorded, so the file says so instead of inferring one;
  - a current wait time: it would need a new timed run.

## Follow-up (same day): the paper baseline added
- The PO wrote `docs/cp3/BASELINE_TEST_FORM_FILLED.md` from the paper forms and the stopwatch (#151).
- The assistant checked it.
  - The demo database has no S01 sessions from 12-11: the PO ran the system entry on another computer. Times are
    therefore from the stopwatch, and the file says so.
  - Arithmetic: run 2 is −49.5 %, not −49.4 %.
- Added at the assistant's suggestion (the PO confirms in the PR):
  - The final records were **not more complete** with the AI tool (4 and 2 fields wrong or missing, against 3 and
    0 on paper), although all four testers thought they were.
  - S03 is the longer scenario.
  - Times cannot be checked against an audit log.
- `USER_TESTS_U01-U04.md` now points to the baseline.
