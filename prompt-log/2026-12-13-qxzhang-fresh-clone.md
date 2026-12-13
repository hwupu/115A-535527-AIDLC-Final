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
