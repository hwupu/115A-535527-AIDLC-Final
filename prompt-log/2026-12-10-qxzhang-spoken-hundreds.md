# Spoken shorthand numbers: 一百五 is 150 (#135)
- Date: 2026-12-10
- Author: 張棨翔
- Tool / model: Claude Code / Opus 5.5
- PR: —

## Prompt
Fix #135 (found by 吳普軒 while reviewing #133): 「血壓一百五」 became 105 and 「兩百一」 201. Test first.

## Output summary
- `services/llm/app/main.py` and `eval/metrics.py`: `zh_digits` treats a single non-zero digit after 百 or 千, with
  nothing after it, as the next place down (一百五 → 150, 兩百一 → 210, 一千二 → 1200); 一百零五 stays 105.
- Tests: nine conversions and an end-to-end `/extract` case in the LLM service (42 → 52), one in `eval/test_metrics.py`.

## Outcome
- Kept: both copies of `zh_digits` behave the same, so STT scoring and extraction agree.
- Changed: —
- Rejected (and why): relying on the plausibility check from #133; 105 is a possible blood pressure, so it would pass.
