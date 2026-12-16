# Clinician check results recorded (#143, #34, #89)

- Date: 2026-12-14
- Tool / model: Claude Code / Claude Opus 5.5
- Who: 張棨翔 (PO)

## Asked
The PO had one nurse fill in the three sheets (TTAS rules, STT hint words, scenarios S01, S03 and S04). The PO
asked whether the results could go into the repository.

## Produced
- `docs/cp3/evidence/clinician-check-2026-12-14/` holds the three filled sheets and a README.
  - The scenario and STT sheets are copied as the PO pasted them.
  - The TTAS sheet was generated from the blank sheet, filled with the nurse's ✓ marks and comments: 61 criteria,
    4 synonym lists and 3 general answers.
  - Only the role is recorded, never the name.
- A `DECISIONS.md` entry, status proposed. It records what the check settles (the answer keys, so the test scoring
  stands; the BP site is always recorded). It sorts each suggestion into three groups:
  - already in place: negation, most severe level wins, 會喘;
  - not before the 12/20 freeze: synonyms, hint words, allergy and pain fields, the 「瘻管？」 suggestion, 家屬代訴;
  - open for the PO: the BP-site checklist link.
- `docs/SCENARIOS.md` §6 marks S01, S03 and S04 as reviewed.
- The limits in `USER_TESTS_U01-U04.md` and `BASELINE_TEST_FORM_FILLED.md` now say the answer keys were confirmed.

## Checked
- Negation (#141) and "most severe level wins" against `services/api/app/ttas.py` on `main`. There are no allergy or
  pain-score fields in `apps/web/src/report/schema.ts`.

## Not done
- No code changes. The suggestions wait for the PO and the freeze rule.
