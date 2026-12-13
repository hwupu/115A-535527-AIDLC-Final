# TTAS table version, source and a clinician review sheet (#143)
- Date: 2026-12-10
- Author: 張棨翔
- Tool / model: Claude Code / Opus 5.5
- PR: —

## Prompt
#143 (from the #140 review): name the exact TTAS version and source, and prepare for a clinician to check the rules.

## Output summary
- Checked the Ministry's index: the latest adult non-trauma revision is 108.6.11. Its one-page attachment changes
  only A041011 and A041017 (stroke onset 4.5 h → 6 h); the local PDF (2015) still has 4.5 h, so it predates it,
  but the four complaints in `ttas.py` (A0101, A0103, A0202, A1302) are not in the amendment.
- `services/api/app/ttas.py`: docstring names the version, the official pages and that codes equal the table's 編碼.
  2 tests (API 34 → 36): spot checks of official codes; the version and source are named.
- `docs/cp3/TTAS_RULE_CHECK.md`: review sheet generated from `ttas.py` (61 rules, synonyms, how the program uses
  each), with blank ✓/✗ and comment columns for a nurse.

## Outcome
- Kept: the PDF stays out of the repository; no licence statement was found on the official pages.
- Changed: the "numbered in table order" comment now says the codes equal the official 編碼 (they always did).
- Rejected (and why): closing #143 now; the clinician check is still to be done.
