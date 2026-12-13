# CP3 report: Technical section draft (#148)
- Date: 2026-12-13
- Author: 張棨翔
- Tool / model: Claude Code / Opus 5.5
- PR: —

## Prompt
Draft the Technical section of the CP3 report (English): what was built, how it works, key architecture
decisions, the AI approach and why, what the model decides vs the code, and what users see when the AI is
wrong, slow or unavailable.

## Output summary
- `docs/cp3/report/README.md`: one file per report section with owners and cards, so four people can write in
  parallel; #50 joins them into the PDF.
- `docs/cp3/report/01-technical.md` (about 1,200 words): pipeline, 8 architecture decisions with evidence links,
  model-vs-code table, failure table quoting the on-screen messages, tests and benchmark numbers.

## Outcome
- Kept: every claim checked against the code on `main` (messages, checks, test counts) and every link resolved.
- Changed: test count updated after #145 merged (web 106).
- Rejected (and why): describing an agent or retrieval; the system has neither.
