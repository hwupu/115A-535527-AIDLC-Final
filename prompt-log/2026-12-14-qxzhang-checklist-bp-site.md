# Checklist: the arms question also needs the BP site (#177)

- Date: 2026-12-14
- Tool / model: Claude Code / Claude Opus 5.5
- Who: 張棨翔 (PO)

## Asked
Open a card and fix the missing BP-site prompt. Both tool runs in the user tests saved records without the BP site,
and the nurse's check (#143) said it is always recorded when one arm cannot be used.

## Produced
- Test first: a test in `ChecklistPanel.test.ts` failed on `main`. With 量測禁忌 filled and no BP site, the arms item
  should be 「部分」, list 血壓量測部位 as not asked, and jump to it.
- Fix: in `apps/web/src/intake/nurseChecklist.ts`, the `arms` item's fields now include
  `measurement.vitals.bp_site`, and its note adds 「記下血壓量哪一手」. The checklist already counts an item as
  answered only when all its fields have values, so no other code changed.
- `docs/cp3/USER_TESTS_U01-U04.md` §4: the BP-site row moved from "Not fixed" to "Fixed". It notes that the prompt is
  unchanged and that no user re-tested it.

## Checked
- Web: 114 tests passed, eslint and vue-tsc clean (local Node 22; CI uses Node 24).

## Not done
- The AI prompt still does not draft the site from 「血壓量右手」. Changing it needs a new prompt version and a
  re-run of the suite, which is not planned before the 12/20 freeze.
