# Confirm a section's AI drafts at once (#113)
- Date: 2026-12-10
- Author: 吳普軒 (hwupu)
- Tool / model: Claude Code / Claude Opus 5.5
- PR: (to fill when opened; Closes #113)

## Prompt
"Do step 2" (open my own code PR for CP3, suggested in the CP3 sprint plan as #113). The issue left one question
open for the frontend lead and PO: should section confirm skip safety fields? Answer given: "Skip safety fields",
and add a note in the PR for 張棨翔 that this PR is there to meet the CP3 requirements.

## Output summary
- `report/schema.ts`: `safety: true` on 量測禁忌, the 禁止治療 wristband and the five vital signs; `sectionDrafts()`
  lists a section's AI drafts that are not safety fields.
- `stores/nurseSession.ts`: `confirmSection(section)` sends one confirm per field (the api writes one audit record
  per field confirm), all at once; a rejected field rolls back on its own.
- `ReportForm.vue`: 「確認本區 AI 草稿（N 項）」 under each section title with non-safety drafts; when safety drafts
  remain, the line 「生命徵象、量測禁忌與手圈請逐項確認」. The per-field 確認 button is unchanged.
- Tests: store (only that section, nurse edits untouched, one PATCH per field, safety fields skipped) and the nurse
  screen (button counts, safety field left as AI 草稿, save still blocked). Web 93 → 97 tests.

## Outcome
- Kept: the issue's design (button per section, per-field audit, single-field confirm kept).
- Changed: confirms first ran one field after another; changed to all at once so the nurse does not wait for N
  round trips.
- Rejected: including vital signs in section confirm (a wrong systolic BP of 2 was confirmed in the 11/23 test, #19);
  removing the button from the whole 量測 section (血壓量測部位 is not a safety field).
