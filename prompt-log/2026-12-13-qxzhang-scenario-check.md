# Clinician check of the test scenarios, narrowed to S01, S03 and S04 (#143, #34)

- Date: 2026-12-13
- Tool / model: Claude Code / Claude Opus 5.5
- Who: 張棨翔 (PO)

## Asked
The PO agreed to narrow the third clinician sheet in #143: reviewing all 11 scenarios in `docs/SCENARIOS.md`
(English) would take too long.

## Produced
- `docs/cp3/SCENARIO_CHECK.md`, in Chinese and printable: the reference answers for S01 (paper baseline), S03
  (user tests) and S04 (demo), taken from `docs/cp2/SCENARIO_CARDS.md`. Each row is marked ✓ or ✗.
- Questions about the points the tests disputed:
  - S03 onset: 今天 or 昨天;
  - S03 BP site: is it always recorded when one arm is restricted?
  - S03 companion: a son who is outside parking;
  - S01 contact and cluster: from a pupil's sick leave;
  - S04 answers given by a family member.
- `docs/SCENARIOS.md` §6 says only these three are checked by a clinician.

## Not done
- No reference answer was changed. Changes wait for the clinician's answers.
