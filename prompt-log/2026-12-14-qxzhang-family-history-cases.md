# Prompt suite: family-history and denied-history cases (#174)
- Date: 2026-12-14
- Author: 張棨翔
- Tool / model: Claude Code / Opus 5.5
- PR: —

## Prompt
Week 15 ethics lab: test one possible harm on our own tool, then add the failing inputs to the prompt test suite
and open an issue.

## Output summary
- Tried six synthetic inputs on the demo's `/extract` (prompt v5, gemma4:e4b), three runs each. A relative's illness
  was filed as the patient's own 相關病史 every time; denied symptoms and a home BP reading were handled correctly.
- `eval/cases.json`: T15–T17 (family history), T18 (history said after two denials).
- `docs/cp3/evidence/prompt-v5-2026-12-14/`: full suite run plus four repeats of T15–T18 and a README.
- `docs/cp2/PROMPT_CARD.md`: case count and the known failure.
- Issue #174.

## Outcome
- Kept: the cases as known failures; the prompt is not changed here.
- Corrected: T18 first looked like it dropped 氣喘 in 5 of 6 runs. Those were identical requests sent back to back;
  after a different request it passes every time. The README records this, and repeats are now counted only when
  each follows a different request.
- Left for later: prompt v6, and whether 相關病史 should be confirmed one by one (#113).
