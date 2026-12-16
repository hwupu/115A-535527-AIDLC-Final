# C5 no-source hint (#24) and the review fix
- Date: 2026-12-14
- Author: 林均澔
- Tool / model: Claude Code / Claude Opus 5.5
- PR: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/171

## Prompt
1. 實作 #24（C5）：當已填寫的欄位缺少 source_span（來源區段）時，須顯示對應的提示訊息；當點擊的引用句不存在於逐字稿中時，逐字稿區塊也須顯示相應提示。請保留原有的 C3/C13 傳入屬性（props）與觸發事件（emits）。
2. 修正張棨翔的審查意見：在開啟「說話者角色標示」的情況下，針對介面（API）已接受的引用句（包含帶有說話者標籤，或跨兩行的引用內容），系統卻錯誤顯示「找不到這句來源」的問題。

## Output summary
- `FieldRow.vue`: hint under a filled field with no quote (護理師填寫 / 請核對), hidden while editing; `FieldRow.test.ts` (7 tests).
- `TranscriptPanel.vue`: "not found" notice; after the review it checks the same text as the api's `transcript_of` (lines joined with `\n`, speaker labels when roles are on). Highlight stays per line. 5 tests added.
- Ran lint, typecheck, tests, build; removed the component changes once to confirm the new tests fail without them; checked the 職業 hint in mock mode.

## Outcome
- Kept: the two hint wordings and the api-matching check.
- Changed: wording is mine to confirm with the front-end lead.
- Rejected (and why): fuzzy matching across lines for the highlight itself; the api only keeps exact quotes, so per-line highlight plus the notice is enough.
