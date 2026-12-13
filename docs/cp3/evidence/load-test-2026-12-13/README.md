# Several devices recording at the same time (#100)

`eval/multi_device_load.py` on 2026-12-13, against the workstation demo: speaker roles (#102, at 8e17a5f), whisper
medium, gemma4:e4b on Ollama, one RTX 3090 that another user's workload was also using (79 % busy between runs).
Each simulated device is a nurse session with its own WebSocket, as the browser opens it. In each of 5 rounds,
every device sends one recording at the same moment, so this is the worst case. A device keeps its session
across rounds, so its transcript grows as in a real interview. The recordings are 18 local one-sentence
recordings (`evidence/stt-audio/N01_*_plain.webm`, about 7 s each, not in the repository).

Times are from the moment the audio is sent:

- **transcript**: the line appears;
- **speakers**: the line has been given a speaker (only with `SPEAKER_ROLES=on`);
- **draft**: the AI draft has been updated.

p95 is the nearest-rank value; with 5 to 20 recordings per row it is close to the slowest one.
All rows: `results.jsonl`; all tables: `report.txt` (`eval/multi_device_load.py --out <file> --report`).

## Result: normal setup (STT on the GPU, speaker roles on), three runs

| Devices at once | Recordings | Transcript p50 / p95 (s) | Draft p50 / p95 (s), run 1 | Draft p50 / p95 (s), run 2 | Draft p50 / p95 (s), run 3 |
|---:|---:|---:|---:|---:|---:|
| 1 | 5 | 0.3 / 0.4 | 3.0 / 3.3 | 2.9 / 5.6 | 2.6 / 3.1 |
| 2 | 10 | 0.4 / 0.9 | 3.7 / 6.1 | 3.5 / 6.1 | 3.6 / 6.3 |
| 3 | 15 | 0.8 / 1.3 | 5.2 / 7.6 | 5.0 / 7.2 | 5.2 / 7.1 |
| 4 | 20 | 1.1 / 1.8 | 6.2 / 10.2 | 7.6 / 15.0 | 6.9 / 10.2 |

## Other setups (one run each)

| Devices at once | Speaker roles off: draft p50 / p95 (s) | `OLLAMA_NUM_PARALLEL=4`: draft p50 / p95 (s) | STT on CPU: transcript p50 / p95 (s) | STT on CPU: draft p50 / p95 (s) |
|---:|---:|---:|---:|---:|
| 1 | 3.5 / 4.6 | 2.7 / 5.4 | 5.5 / 5.8 | 7.9 / 8.2 |
| 2 | 1.9 / 3.6 | 5.3 / 15.0 | 5.9 / 12.0 | 8.9 / 14.6 |
| 3 | 2.8 / 5.6 | 5.4 / 7.3 | 11.4 / 17.6 | 13.0 / 20.1 |
| 4 | 4.0 / 8.3 | 7.8 / 17.9 | 17.1 / 23.9 | 18.4 / 27.2 |

"STT on CPU" is not a choice. When the demo started, the shared GPU had no free memory, so Whisper fell back to
the CPU and stays there until the stt container restarts.

## What this shows

- 300 recordings, none failed or timed out.
- **On the GPU the STT queue (`INFERENCE_LOCK`) does not matter.** A clip takes about 0.3 s, so with 4 devices the
  last transcript arrives within 2 s. The wait is now in the LLM: Ollama runs one request at a time, and each clip
  needs one call to label speakers and one to re-draft.
- **Speaker roles cost about 1.3 s per clip.** With 4 devices the draft p95 is 8.3 s with them off and about 10 s
  with them on (15 s in one of three runs).
- **`OLLAMA_NUM_PARALLEL=4` did not help** on this shared GPU: the p95 was worse (15 s with 2 devices, 18 s with
  4), because the four requests share the same GPU.
- **If the STT falls back to the CPU, the lock is the bottleneck.** Every clip takes about 6 s and waits behind the
  others; with 4 devices the transcript p95 is 24 s and the draft p95 is 27 s.

## Limits

- The devices all send at the same moment. At the booth, people stop speaking at different times, so waits should
  be shorter.
- Each clip is one sentence (about 7 s). The parts that #112 sends can be up to 25 s, so each STT step takes longer.
- The GPU was shared. At 4 devices the three normal-setup runs gave a draft p95 of 10.2, 15.0 and 10.2 s. Run 3
  was started only after checking that no one else's process was on the GPU. These numbers
  show the size of the wait, not an exact value.
- The test ran on localhost from one speaker's recordings. Network delay is for the 12/18 campus-network test (#153).
