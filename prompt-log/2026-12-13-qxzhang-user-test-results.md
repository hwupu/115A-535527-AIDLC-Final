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

## Follow-up (same day): findings mapped to changes
- The PO asked for a table that links each user-test finding to what the team changed.
- The assistant added §4 "From findings to changes" to `USER_TESTS_U01-U04.md`, in three parts:
  - **Fixed**: each row names the PR and the test that checks it.
  - **Not fixed**: what still fails, stated plainly. For example, the BP site was missing in both tool runs: the
    checklist question 「兩隻手都可以量血壓嗎？」 points only to `measurement.restrictions`, never to `bp_site`.
  - **What we would test next**.
- Each claim was checked in the code and the merged PRs before it was written. The fixes are covered by unit or
  live tests. They have **not** been re-tested with users.

## Follow-up (same day): what the nurse was given
- The PO said A and C got a list of the questions to ask (questions only, no answers), and that the paper baseline
  used the same list.
- Recorded in both files. The shared question order is now described as following the list, and the list is a limit
  (the runs measure recording and confirming, not deciding what to ask).
- Corrected the baseline: the blood-pressure arm was said (「血壓量右手」); the AI did not draft it.

## Follow-up (same day): facilitator observations on paper
- The PO added two observations from the paper baseline (12-11), recalled on 12-13:
  - U01 hesitated over how to write the vital signs and said the notation is easy to misread;
  - U03 paused converting the 民國 year of birth.
- Recorded in `BASELINE_TEST_FORM_FILLED.md`, marked as added on 12-13.
- Two rows added to the §4 table, each linked to how the tool handles it, with tests and tool-run results checked:
  - vitals: one field per value;
  - date of birth: `date_in` converts the 民國 year in code.

## Follow-up (same day): observations from the tool runs
- The PO added one observation each for A and C (tool runs, 11-23 and 11-24), recalled on 12-13:
  - A pressed record before giving consent and hesitated until pressing the consent button;
  - C kept hesitating while confirming the AI drafts one by one.
- Recorded per person in `USER_TEST_PROTOCOL.md` (U01, U03) and in a new observations table in
  `USER_TESTS_U01-U04.md`, marked as added on 12-13.
- The assistant checked the code: the record button is disabled until consent is chosen, and nothing says why
  (`RecorderPanel.vue`). Added as "Not fixed" in §4. C's observation is added to the existing #138 row.

## Follow-up (same day): 瘻管 moved to "Not fixed"
- The PO chose not to correct 瘻管 automatically (PR #156, option A). In §4 the 瘻管 row moved from "Fixed" to
  "Not fixed", with the hint's result, the rejected correction and why.
