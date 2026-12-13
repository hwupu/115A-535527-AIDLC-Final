# docs/ARCHITECTURE.md rewritten to match the code, with how to run and debug (#52)
- Date: 2026-12-13
- Author: 張棨翔
- Tool / model: Claude Code / Opus 5.5
- PR: —

## Prompt
「#52 做掉」 (F5: architecture matches the implementation; how to run and debug; another member tries it).

## Output summary
- Replaced the October draft proposal with the system as built. Main sources: `services/api/app/main.py`,
  `db.py`, `contracts.py`; `services/llm/app/main.py`; `services/stt/app/main.py`; the web stores and
  composables; `docker-compose*.yml`; `.env.example`; `scripts/`.
- Sections: constraints, components, data flow (REST and WebSocket events), data model, safety in code, how to
  run, how to debug (first checks and a symptom table), layout. Items in open PRs are marked "(PR #n)".
- Running steps link to the README instead of repeating them. Product results stay in
  `docs/cp3/report/01-technical.md`.
- README link text: 「系統架構（提案）」 → 「系統架構、執行與除錯」.

## Outcome
- Kept: section 4 is still the data model (`docs/frontend/API_INTERFACE.md` links to it).
- Changed (corrections of the old draft):
  - the llm does not retry; on failure the api shows the manual-entry banner;
  - the WebSocket does not reconnect by itself;
  - the database is at `data/triage.sqlite` at the repository root;
  - the old open-decisions table is gone; `DECISIONS.md` holds the answers.
- Rejected (and why): the demo's HTTPS address. The repository is public and the demo has no login.
