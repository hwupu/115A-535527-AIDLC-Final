# TTAS reference: denied complaints and audit details (#141, #142)
- Date: 2026-12-13
- Author: 張棨翔
- Tool / model: Claude Code / Opus 5.5
- PR: —

## Prompt
Do #141 (「沒有喘」 must not match 呼吸短促) and #142 (the level audit keeps the table version, input sources and
rule code) together in one PR.

## Output summary
- `services/api/app/ttas.py`: denial check per clause (cue just before the complaint word, only complaint words,
  joiners or fillers between); `TABLE_VERSION`, also in the reference response.
- `services/api/app/main.py`: `level_entered` adds status, table version, complaint and rule codes, and each input's
  value and status.
- Tests written first (3 new, 36 → 39): denials, words the denial must not reach, the audit payload.
- `docs/cp3/TTAS_RULE_CHECK.md`: the rule added for the clinician's check; `DECISIONS.md` entry (proposed).

## Outcome
- Kept: a fixed word list with a narrow scope, so a denial never hides a complaint said plainly elsewhere.
- Rejected (and why): asking the LLM whether a complaint is denied (the reference level must stay a rule table, not
  the AI, per 2026-11-24).
