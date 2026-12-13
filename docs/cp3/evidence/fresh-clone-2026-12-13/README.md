# Fresh clone, following only the README (2026-12-13)

The CP3 handoff criterion: a fresh clone must run by following only the README. This file records one run.

**Setup.** `git clone` of `main` at b6bb050 from GitHub into an empty folder on the workstation. Then the README's
Docker path: `cp .env.example .env` and `docker compose up --build`. There was no GPU file, so every model ran on
the CPU, as on a laptop.

Three things on the workstation differed from a fresh laptop:
- Ports 8000 and 8001 were taken by other services, so `.env` set `WEB_PORT=25173` and `API_PORT=28000`–`LLM_PORT=28002`.
- Docker reused cached image layers, so the build took 8 s. A first build downloads more.
- The model `gemma3:1b` was downloaded into a new, empty volume.

| Step (README) | Result |
|---|---|
| `docker compose up --build` | api, llm, ollama healthy after 41 s (including the model download); web 200 |
| Nurse opens a session | `in_progress` |
| Records a sentence (one local recording, 「從昨天晚上開始發燒，咳嗽，喉嚨很痛」) | transcript and drafts in 16.5 s (Whisper small and gemma3:1b on the CPU, first use) |
| Types a sentence into the transcript | accepted (200) |
| Drafts with quotes | 主訴 發燒, onset 昨天晚上, 伴隨症狀 咳嗽／喉嚨很痛, 病史 洗腎瘻管 |
| Saves before checking drafts | refused: 409 `drafts_unconfirmed` |
| Confirms every draft, picks 檢傷級數 3 | 200 |
| Physician list and report | listed as confirmed (`SIM-000001`); report read-only (edit after confirm: 409) |
| Audit log | `session_created`, `ai_extract`, `field_edit`, `level_entered`, `report_confirmed` |
| Delete the session | 204 |

**Findings**
- The main task works from a fresh clone with the README alone.
- gemma3:1b on the CPU did not draft the typed vital signs (體溫, 血氧) or the 量測禁忌. This is the known
  small-model limit in the README; the workstation demo uses gemma4:e4b.
- `git_commit` in the run record was `uncommitted`; PR #158 fixes this with `GIT_COMMIT`.
- README fixes in the same PR:
  - The README said recordings are turned into text only after stopping. Since #112, longer recordings are
    transcribed while talking; the README now says so.
  - It now says what to do when the ports are taken.
  - It now says that `corepack enable` installs pnpm.
- Not tested here: the main path, `./scripts/start.sh --setup`. The workstation has Node 22 without pnpm, and
  ports 8000–8001 are taken. A teammate should run it once on a laptop (#52, PR #161).

The test stack, its volumes and its images were removed afterwards.
