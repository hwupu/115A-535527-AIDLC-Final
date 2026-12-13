# Architecture

How the system is built, how to run it and how to debug it. Current as of 2026-12-13: `main` plus the open PRs
marked "(PR #n)". Remove the marks once they are merged. Why each choice was made: `DECISIONS.md`. What the
product does and its results: `docs/cp3/report/01-technical.md`. Screens and flows: [`frontend/`](frontend/).

## 1. Constraints

- A web app in the browser; there is no native app. The nurse records on the nurse screen after the patient
  consents.
- **The AI never decides 檢傷級數** and gives no advice. A rule table in code may show a TTAS reference level next
  to the picker. The rule table is not the model, and the level is never selected for the nurse
  (`services/api/app/ttas.py`).
- Local models only: no patient speech or text leaves the machine. Simulated data only. Audio is decoded in memory
  and not stored.
- Every AI field quotes the transcript (`source_span`), and code checks the quote. A value without support stays
  「未提及」.

## 2. Components

```
 browser: apps/web (Vue 3, Vite, Pinia, Tailwind)
   /patient  /nurse  /doctor  /doctor/:id  /admin
      │  REST /api/...            ▲ WebSocket /api/sessions/{id}/ws
      │  audio parts (binary)     │ transcript.segment, field.update, status, error ...
 ┌────▼───────────────────────────┴───────────────────────────┐
 │ services/api (FastAPI)                                     │
 │ sessions · WebSocket hub · checks on AI fields · audit log  │──▶ SQLite: sessions, audit_events, runs
 │ TTAS reference (rule table)                                │
 └────────┬─────────────────────────────────┬─────────────────┘
          │ POST /transcribe (HTTP)         │ POST /extract (HTTP)
 ┌────────▼──────────────┐       ┌──────────▼─────────────────┐
 │ services/stt          │       │ services/llm               │──▶ Ollama (gemma3:1b / gemma4:e4b)
 │ faster-whisper,       │       │ prompt v5 + JSON Schema,   │
 │ OpenCC s2twp, hints   │       │ value tidy-up, guard       │
 └───────────────────────┘       └────────────────────────────┘
```

| Component | Does | Does not |
|---|---|---|
| `apps/web` | records (MediaRecorder), shows transcript and drafts, edits and confirms, physician read-only view, evaluation screen | call stt or llm directly; decide anything clinical |
| `services/api` | owns all state; sends audio to stt and transcripts to llm; drops unsupported fields; never overwrites nurse edits; audit log; TTAS reference | inference |
| `services/stt` | audio clip → zh-TW text with times; GPU float16 or CPU int8; medical vocabulary hint (`app/hotwords.txt`) | extraction, state |
| `services/llm` | transcript → `{field: {value, source_span}}`; numbers and dates recomputed from the quote; blocks triage levels and advice | state, persistence |
| Ollama | runs the model (`LLM_MODEL`) | anything else |

stt and llm are stateless, so the model or runtime can change without touching the api or the web app.

## 3. Data flow

1. **Session.** The nurse opens one (`POST /sessions`, status `in_progress`). A patient's own intake starts as
   `intake` and becomes `ready` with a simulated 就診號 `SIM-######` (`finish-intake`); the nurse then claims it
   (`claim` → `in_progress`). Unfinished intakes older than 30 minutes are deleted when a new session starts.
2. **Recording.** The browser sends `recording.start` / `recording.stop` and the audio as binary WebSocket
   messages. A long recording is cut at a pause after 12 s (at 25 s at the latest), and each part is sent as a
   complete file (#112). Clips over 16 MiB are refused (`audio_too_large`).
3. **Speech to text.** The api posts each part to stt and places it after the audio recorded earlier, so times
   run on. Each line is broadcast as `transcript.segment`. Typed text uses `POST /sessions/{id}/inputs` instead.
4. **Speaker roles** (PR #155, switch `SPEAKER_ROLES`, off by default). New recorded lines show 「AI 判斷中」. The
   llm labels them nurse, patient or family by content (`transcript.speaker`), and the nurse can change them.
5. **Drafting.** The api sends the whole transcript to `llm /extract`. The api keeps a field only if it is
   allowed, its value is valid, and its quote is in the transcript. It also checks for triage levels and advice,
   and skips fields the nurse has edited or confirmed. Kept fields go out as `field.update` with status
   「AI 草稿」. Then a `status` event follows: `llm: ok`, or `llm: down` plus `error llm_unavailable`.
6. **Confirmation.** `PATCH /sessions/{id}/fields` edits or confirms one field, and every change is an audit event
   with before and after values. `POST /sessions/{id}/confirm` saves the nurse's 檢傷級數 and is refused while
   any field is still 「AI 草稿」. `GET /sessions/{id}/ttas-reference` gives the reference level only after its
   inputs are confirmed.
7. **Handoff.** The physician screen polls `GET /sessions` every 5 s; the list uses an ETag, so it returns 304
   when nothing changed. It shows `GET /sessions/{id}/report` once the session is confirmed. The report is
   read-only and can be printed.

The WebSocket does not reconnect by itself. The nurse screen then says 「與伺服器的連線中斷…」. The state is on
the server, so reloading the page resumes the session.

## 4. Data model

SQLite (`data/triage.sqlite` at the repo root, or `DATABASE_URL`; in compose, the `/srv/data` volume), migrated with Alembic
(`services/api/migrations`). Each row keeps a JSON document:

| Table | Row | Main contents |
|---|---|---|
| `sessions` | one encounter | `status` (intake → ready → in_progress → confirmed), `visit_no`, `segments` (text, start, end, speaker), `fields`, `triage_level`, `inference` (model, prompt version, Whisper model) |
| `audit_events` | one event | `type`, `actor`, `at`, `payload`. Types include `session_created`, `ai_extract` (with rejected fields), `field_edit` (before/after), `level_entered` (with the TTAS reference), `report_confirmed` |
| `runs` | one evaluation run | scenario, participant code, timings (only with `EVAL_MODE=1`) |

Every field is `{value, status, source_span, source}`:

- `status` is one of 未提及, AI 草稿 or 護理師已確認;
- `source` is one of `ai`, `nurse_edit` or `patient_input`.

The allowed fields are the `FIELDS` list in `services/api/app/contracts.py`. The output schema has no triage-level
field, so the model has nowhere to write one.

## 5. Safety in code

A prompt alone is not enough, so each rule is enforced in code and has tests:

1. **Schema.** The llm asks Ollama for JSON that follows a schema with known fields only. Anything else is
   rejected.
2. **Quotes.** A value whose `source_span` is not in the transcript is dropped. The llm checks this, and the api
   checks it again.
3. **Numbers and dates.** These are recomputed from the quote. Impossible vital signs are dropped (#133, #136).
4. **Boundary.** Triage levels, diagnoses and treatment advice are blocked by pattern in the llm, and again in the
   api.
5. **Nurse first.** An AI value never overwrites a field the nurse edited or confirmed. Saving is refused while
   any draft is unconfirmed.
6. **TTAS reference.** It comes from a rule table, not the model. Denied complaints (「沒有喘」) do not match
   (PR #157). The audit log keeps the table version, the rule code and its inputs (PR #157).

## 6. How to run

- **Laptop, no Docker:** `./scripts/start.sh --setup` (Windows: `./scripts/start.ps1 -Setup`), then open
  http://localhost:5173. Needs Ollama running with `gemma3:1b` pulled. The Python services read process
  environment variables, not `.env`. Details: `README.md` §快速開始.
- **Docker:** `cp .env.example .env`, then `docker compose up --build`. Compose starts Ollama and pulls
  `LLM_MODEL`. With an NVIDIA GPU, add `-f docker-compose.yml -f docker-compose.gpu.yml`. `COMPOSE_PROFILES=dev`
  runs the Vite dev server; `demo` serves the built app through nginx.
- **Frontend only:** `VITE_API_MOCK=1 pnpm dev` uses an in-memory mock api.
- **Workstation demo** (the presentation): Docker with the GPU file, `WHISPER_MODEL=medium`, `LLM_MODEL=gemma4:e4b`.
  Second devices use the HTTPS address of a Cloudflare Tunnel. Its host name goes in `ALLOWED_HOSTS` (PR #160).
  The address is not in the repo; booth steps are in #153.

Settings (`.env.example` lists them all):

| Setting | Values |
|---|---|
| `WHISPER_MODEL` | `small` by default; `medium` on the workstation |
| `WHISPER_DEVICE` | `auto` / `cuda` / `cpu` |
| `WHISPER_HOTWORDS` | `on` / `off` |
| `LLM_MODEL` | `gemma3:1b` by default; `gemma4:e4b` on the workstation |
| `SPEAKER_ROLES` | `on` / `off` (PR #155) |
| `STT_CORRECTIONS` | `on` / `off` (PR #156) |
| `EVAL_MODE` | `1` turns on the admin evaluation endpoints |
| `GIT_COMMIT` | stamped into run records (PR #158) |
| `ALLOWED_HOSTS` | extra host names for the Vite dev server (PR #160) |

Ports are bound to `127.0.0.1`: web 5173, api 8000, stt 8001, llm 8002 (`*_PORT` changes them).

**Checks:** `./scripts/check.sh` runs lint, typecheck, tests and build for every part, with logs in `evidence/`.
CI runs the same on every PR, plus a Docker build. The evaluation tools are in `eval/`:

- `run_prompt_suite.py`: the prompt suite;
- `stt_benchmark.py`: STT error rate and latency;
- `multi_device_load.py`: several devices at once (PR #159).

## 7. How to debug

**First look**

- `curl localhost:8000/health`, `:8001/health`, `:8002/health`: is each server up?
- `curl localhost:8002/ready`: has the model answered once? `/health` alone does not mean the model is loaded.
- API docs: http://localhost:8000/docs.
- `GET /sessions/{id}` shows the whole session. `GET /sessions/{id}/audit` shows every event, including the
  fields the checks rejected and why (`ai_extract`).
- Logs: `docker compose logs -f api stt llm` (in the demo, add `-p g1demo`).
- Extraction alone, without audio: `curl -X POST localhost:8002/extract -H 'content-type: application/json'
  -d '{"transcript": "從昨天開始發燒，咳嗽"}'`. The reply includes `raw_output` and `rejected`.

**Symptoms**

| What you see | Likely cause | What to do |
|---|---|---|
| 「草稿功能暫停，請手動填寫欄位」 | llm or Ollama down, model not pulled, or timeout (180 s) | `docker compose logs llm`; `ollama list`; `/ready` |
| Drafts slow (more than ~5 s on the workstation) | model on the CPU: the container lost the GPU (`Failed to initialize NVML`) or GPU memory was full | `docker exec <ollama> ollama ps` must show `100% GPU`; otherwise `docker restart` the ollama container |
| Transcript slow (more than ~1 s per part on the workstation) | Whisper fell back to the CPU at its first request and stays there | stt log must say `on cuda float16`; restart stt when the GPU has free memory |
| 「語音辨識失敗，請改用文字輸入」 | stt down or the audio could not be decoded | `docker compose logs stt` |
| Said something but the field stays 未提及 | the quote was not in the transcript, the value was invalid, or the guard blocked it | `rejected` in the `ai_extract` audit event; misheard words are visible in the transcript |
| No microphone prompt on a second device | not a secure context | use `localhost` or the HTTPS address |
| `Blocked request. This host is not allowed` (403) | the host name is not in `ALLOWED_HOSTS` | add it to the env file, recreate `web` |
| 「與伺服器的連線中斷…」 | WebSocket closed (api restart, network) | reload the page; the session is on the server |
| Physician sees no report | the nurse has not confirmed yet | the list refreshes every 5 s |
| `Port 8000 is already in use` from `start.sh` | an earlier run is still going | stop it first |
| Several devices recording at once are slow | Ollama runs one request at a time | at most 3 devices recording at once (#100) |

The workstation GPU is shared with other users, so a restart can push a model onto the CPU. On the
presentation day, check the GPU after the 9:30 restart and do not restart again (#153).

## 8. Repository layout

```
apps/web/            Vue 3 app (views, components, stores, composables, api client and mock)
services/api/        sessions, WebSocket, checks, audit, TTAS rule table; migrations/ (Alembic)
services/stt/        Whisper wrapper, hotwords.txt
services/llm/        Ollama client, prompts/v1–v5.txt (v5 is the default)
eval/                prompt suite (cases.json), metrics and their tests, STT benchmark, load test
scripts/             start, check, audio helpers
docs/                plans, decisions, course submissions (cp2/, cp3/)
docker-compose.yml   web or web-demo, api, stt, llm, ollama; docker-compose.gpu.yml adds the GPU
```
