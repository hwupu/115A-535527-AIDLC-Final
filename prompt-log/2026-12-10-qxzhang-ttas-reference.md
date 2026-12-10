# TTAS reference level by rule table (#115)
- Date: 2026-12-10
- Author: 張棨翔
- Tool / model: Claude Code / Opus 5.5
- PR: #140

## Prompt
Build #115: from the chief complaint and the vitals, look up a TTAS reference level in code (not the LLM); show it
next to the triage-level picker without selecting it; the nurse decides.

## Output summary
- `services/api/app/ttas.py`: rule table for 呼吸短促 (A0101), 咳嗽 (A0103), 胸痛/胸悶 (A0202), 發燒/畏寒 (A1302),
  rows copied in table order from the local TTAS PDF (not committed). Only SpO2 bands and core temperature >41 °C
  are rules; every other criterion is listed for the nurse to assess. No level is guessed.
- `services/api/app/main.py`: `GET /sessions/{id}/ttas-reference`; the confirm audit records
  `ttas_reference_level` beside the nurse's `triage_level`. 8 tests (API 23 → 31).
- Web: the nurse screen fetches the reference when the chief complaint, SpO2 or temperature changes and shows it
  under the picker ("僅供參考，請自行判定", flags unconfirmed AI drafts). 3 component tests (93 → 96).
- `CLAUDE.md`: the project rule mentions the reference table.

Review (吳普軒, Request changes), both fixed with tests:
- No level while the chief complaint, SpO2 or temperature is still an AI draft; the screen says to confirm first.
- With a level, every stricter criterion still to assess is listed (S03 at level 3 shows all seven level 1-2
  criteria); levels 1-2 are never cut off.
Follow-ups opened by the reviewer: #141 negation, #142 audit details, #143 table version and clinical check.

## Outcome
- Kept: the LLM output and prompt v5 are unchanged; the reference is never written to `triage_level`.
- Changed: after reading the TTAS rows, a level from the complaint alone was dropped: most criteria need judgment
  (shock, consciousness, pain score, fever appearance), so only numeric criteria give a level.
- Rejected (and why): guessing a level from the complaint's default row, which would look like a decision.
