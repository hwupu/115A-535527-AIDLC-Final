# Drop physically impossible vital signs (#19)
- Date: 2026-12-10
- Author: 張棨翔
- Tool / model: Claude Code / Opus 5.5
- PR: #133

## Prompt
Fix #19: in the U01/U02 run STT heard 血壓 as 「斜壓兩」 and systolic BP became 2. Test first.

## Output summary
- `services/llm/app/main.py`: `vital_number` now returns None when the value is outside wide plausibility bounds
  per vital (BP 40–300 / 20–200, pulse 20–250, SpO2 30–100, temperature 30–45 °C). The nurse fills the field.
- `services/llm/tests/test_stub.py`: the 11/23 quote, impossible values dropped, abnormal-but-possible values kept,
  and the end-to-end `/extract` case. 29 → 42 tests.

## Outcome
- Kept: the bounds are sanity limits, not clinical thresholds (those need a nurse, #18).
- Changed: found the exact 11/23 quote is already rejected by the labelled-value guard added in the #95 review; the
  remaining gap was a short quote such as 「斜壓兩」, so the fix is a range check, not another label rule.
- Rejected (and why): narrow "normal" ranges, which would hide real critical values such as pulse 42.
