# Final evidence fixes in Evaluation and Team process (#50)

- Date: 2026-12-21
- Tool / model: Claude Code / Claude Opus 5.5
- Who: 張棨翔 (PO)

## Asked
Another AI reviewed the final PDF. Check its suggestions and apply the four that hold up.

## Checked
- Tool run 1's wrong field in the final record is 相關病史 (感冒 instead of 血液透析); the systolic BP of 2 was
  corrected during the run (`docs/cp3/TOOL_RUNS_FINAL_RECORD.md`). The §3.3 table put the BP event next to
  "Wrong 1", which reads as if BP was the wrong field.
- Both the paper and the tool records were scored by the coding assistant (`BASELINE_TEST_FORM_FILLED.md` line on
  the S01 key, `TOOL_RUNS_FINAL_RECORD.md`); the report did not say so.
- U04 said nurses often type straight into the system when no one is waiting (`BASELINE_TEST_FORM_FILLED.md`,
  interview notes); not in the limitations.
- No table mapped each member to the three CP3 minimums. Evidence checked on GitHub: merged code PRs #136, #138,
  #140, #169, #171, #181 (code files changed, merged after CP2); review cycles on #136, #138, #171, #181; steward
  entries in `DECISIONS.md` (all anchors resolved).
- Not applied: the score estimates (the course has not published the grading tiers), page numbers and layout.

## Produced
- `03-evaluation.md`: §3.3 table and cause 3 name the wrong field in each tool run; §3.6 adds "Scoring by the
  coding assistant" and "Not every nurse re-enters from paper".
- `04-team-process.md`: "Minimum collaboration per student" table, with a note on the weaker steward records;
  張棨翔's merged PRs 46, counting this PR.

## Follow-up: contributor graph retaken
The user asked to retake the contributor graph screenshot (headless Chrome, 15:13). It shows claude 180 and
XiangLibra 105 (was 170 and 95); the others are unchanged. Report text and alt text updated. The graph counts
commits on `main`, so this PR's own commits are not in it; the report says so.
