# Design section brought up to date (#188)
- Date: 2026-12-18
- Author: 林均澔
- Tool / model: Claude Code / Claude Opus 5.5
- PR: (this PR)

## Prompt
#188 Design 節依現況更新：#27 已 not planned 關閉、BP site 已修正（#177／PR #178）、2.3 那句改過去式、2.4 補錄音按鈕說明（#167／PR #169）、TTAS 與詞彙提示補上護理師確認（#143／PR #176），最後刪掉編者註。

## Output summary
- `docs/cp3/report/02-design.md`: editor note removed; 2.2, 2.3 and 2.5 say the record button now explains itself (PR #169); 2.3 BP-site sentence in the past tense; 2.4 gains two rows (record button, BP-site checklist), the TTAS and vocabulary rows add the 12/14 clinician check, #27 moved to "not doing" with what the physician sees now, why, and the next step; the "Known gap" paragraph removed.
- Checked against the merged PRs (#169, #176, #178), #27's closing comment and `ReadonlyReport.vue` (source sentence and 「護理師修改」 mark).

## Outcome
- Kept: the card's list as the scope; no other wording changes.
- Changed: "every field has its quote" narrowed to AI fields, as `ReadonlyReport.vue` shows the quote only when there is one.
- Rejected (and why): a screenshot (editor-note item 7); the course does not require one.
