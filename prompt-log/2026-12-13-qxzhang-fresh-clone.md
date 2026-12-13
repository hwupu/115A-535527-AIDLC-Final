# Fresh-clone test following only the README; README fixes
- Date: 2026-12-13
- Author: 張棨翔
- Tool / model: Claude Code / Opus 5.5
- PR: —

## Prompt
「照 README 做全新 clone 測試」

## Output summary
- Cloned `main` from GitHub into an empty folder and followed the README's Docker path, with other ports
  because 8000 and 8001 were taken on the workstation.
- Ran the main task through the api:
  - a session, one recording and one typed line;
  - drafts, refused to save before checking them, confirmed them;
  - the triage level, the physician report, the audit log;
  - deleted the session.
- Waited until no other user's job was on the GPU before starting.
- Removed the test stack, its volumes and its images afterwards.
- Evidence: `docs/cp3/evidence/fresh-clone-2026-12-13/README.md`.
- README:
  - recording text corrected for #112;
  - what to do when ports are taken (script and Docker);
  - `corepack enable` for pnpm.

## Outcome
- Kept: the README's steps. They work as written.
- Changed: the three README lines above.
- Rejected (and why): testing `start.sh` on the workstation. It has Node 22 without pnpm, and its ports are taken.
  A teammate should test it on a laptop.

## Follow-up (same day): README and ROADMAP brought up to date
- Prompt: 「README 和 ROADMAP 一起併進 #164」.
- README:
  - "only on localhost" now names the booth's HTTPS tunnel, which is open only on test and event days (#153);
  - the schedule follows the course pages: CP3 and peer evaluation on 12/24; poster 12/17; freeze 12/20;
    presentation 12/21 10:10–12:00, with attendance and the vote;
  - a row for `docs/cp3/`;
  - shadcn-vue is no longer "to be confirmed".
- ROADMAP: CP3 moved from Dec 14 to Dec 24 in all places. The Final Presentation and peer evaluation rows follow
  the course pages.
