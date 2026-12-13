# Load test: several devices recording at the same time (#100)
- Date: 2026-12-13
- Author: 張棨翔
- Tool / model: Claude Code / Opus 5.5
- PR: —

## Prompt
「#100 多裝置負載測試幫我做掉」

## Output summary
- `eval/multi_device_load.py`: N nurse sessions, each with its own WebSocket, send one recording at the same moment, 5 rounds.
  It times the transcript, the speaker labels and the draft from the moment the audio is sent. `--report` prints the
  tables from a saved jsonl.
- Ran it on the workstation demo in five setups: STT on the GPU (three times; the third at the PO's request, after checking no one else was using the GPU), speaker roles off, `OLLAMA_NUM_PARALLEL=4`,
  and STT on the CPU. The CPU setup was not chosen: on start the shared GPU had no free memory, so Whisper had
  fallen back. Results: `docs/cp3/evidence/load-test-2026-12-13/`.
- The demo was restored afterwards: `SPEAKER_ROLES=on`, Ollama with its defaults, stt restarted onto the GPU. Every
  test session was deleted.
- `DECISIONS.md` entry (proposed): keep the STT lock and Ollama's default; at most 3 devices recording at once at
  the booth; run the #153 GPU check before opening.

## Outcome
- Kept: no code change. On the GPU the STT lock costs under 2 s with 4 devices.
- Changed: none in the services.
- Rejected (and why): `OLLAMA_NUM_PARALLEL=4`. On the shared GPU its p95 was worse.
