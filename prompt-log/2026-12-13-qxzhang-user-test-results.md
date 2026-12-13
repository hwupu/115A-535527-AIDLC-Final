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
