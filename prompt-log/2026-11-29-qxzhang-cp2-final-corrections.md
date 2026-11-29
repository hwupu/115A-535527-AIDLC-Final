# CP2 final corrections and resubmission
- Date: 2026-11-29
- Author: 張棨翔
- Tool / model: Claude Code / Opus 5.5
- PR: (number added when the PR is opened)

## Prompt
Check the CP2 submission (uploaded 2026-11-28 from `849944c`) against the course pages for CP2 and the team
sessions, list what is missing, estimate the effect on the grade, and fix what can still be fixed honestly before
the deadline, so the package can be uploaded again.

## Output summary
- Review: all ten deliverables and every per-person minimum are met (merged code PRs, approvals with a written
  comment, a steward entry for each member). The problems were internal contradictions: the report §9 and the
  walking-skeleton checklist said every item was done, while Part 2 said the slice was still to be chosen, the Part
  3b "Explained by" column was empty and the status files said "not ready". Six of my prompt-log entries still said
  "(to fill)", which our own AI usage guidelines v0.3 forbid.
- `docs/cp2/WALKING_SKELETON.md`: a dated final-status note; the Part 3b explainers I supplied (given at the
  2026-11-26 meeting); the Part 2 goal actually chosen; the frontend box (explained by 張棨翔, with 吳普軒 correcting parts of it, as I
  reported); two commit
  hashes lost in a rebase replaced with `8f7dd0c`; #125 marked merged; a correction under the two checklist ticks that
  overstate what happened. Earlier notes are kept.
- `docs/cp2/Group01_CP2_Report.md`: §7 steward weeks, §8 counts through `849944c` with the area split and the
  contributor graph explained (`claude` is co-author credit; `414551016` and `LSS-580812` are both 劉順松, which I
  confirmed), §9 rewritten to match the worksheet, Known gaps and "AI use" updated.
- `SUBMISSION_STATUS.json` ready with "ready" defined as complete with gaps disclosed; dated final-status sections
  in `docs/cp2/README.md` and `CLOSEOUT_STATUS.md`; a 2026-11-29 `DECISIONS.md` entry; the TTAS row in
  `DESIGN_RATIONALE.md` points to the accepted decision.
- Six prompt-log outcomes filled from the PR history; I supplied the answers the history could not (no changes after
  review in #90 and #93; `medium` rejected as too slow).

Checked: every hash, PR number, date and count cited was looked up in git or on GitHub on 2026-11-29; no commit on
`main` is authored by Claude (the graph's `claude` comes from `Co-Authored-By` lines); the JSON parses.
Not done: a new product-feature slice (#131 stays open for Phase 3).

## Outcome
- Kept: (to fill after review)
- Changed: (to fill after review)
- Rejected (and why): rebuilding a code slice today and recording it as the 11/26 session (it would misstate the
  date); rewriting earlier notes instead of adding dated corrections.
