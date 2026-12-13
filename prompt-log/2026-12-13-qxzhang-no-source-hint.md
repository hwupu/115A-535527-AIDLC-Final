# Fields without a transcript source say where the value came from (#24)
- Date: 2026-12-13
- Author: 張棨翔 (working with 林均澔, the card's owner; 吳普軒, frontend lead, agreed on LINE)
- Tool / model: Claude Code / Opus 5.5
- PR: —

## Prompt
「#48 和 #24 做掉」. The remaining #24 item: a field without `source_span` shows a hint.

## Output summary
- Tests first: `apps/web/src/components/report/FieldRow.test.ts`, 5 tests. The 3 tests for the new behaviour
  failed before the change.
- `FieldRow.vue`: a filled field that has no quote shows a muted line:
  - 「護理師填寫，沒有逐字稿來源」 (nurse_edit);
  - 「病患填寫，沒有逐字稿來源」 (patient_input);
  - 「沒有逐字稿來源，請核對」 (an AI value without a quote; the api normally drops these).
- An empty field (未提及) shows no hint. A field with a quote is unchanged.
- web: 106 → 111 tests; vue-tsc and eslint clean.

## Outcome
- Kept: the props and emits (C13 contract). The physician's read-only report is unchanged.
- Changed: only the nurse-screen field row.
- Rejected (and why): fuzzy matching across transcript lines. It was left for C5 in a comment, but exact quotes
  are enforced in code, so every kept quote is found.
