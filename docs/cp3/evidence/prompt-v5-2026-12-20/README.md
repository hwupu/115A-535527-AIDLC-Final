# Prompt suite on the demo commit (556b8c9), 2026-12-20

`eval/run_prompt_suite.py --version v5` on commit `556b8c9`, the commit deployed for the Final Presentation
(2026-12-21). Workstation demo's Ollama: gemma4:e4b, 100 % on the GPU (`ollama ps`), temperature 0. The prompt is
unchanged: `prompt_sha256` is the same as on 2026-12-14. `services/` and `eval/` on `main` at the time of the run
were identical to `556b8c9` (only documents changed after it).

Same procedure as on 2026-12-14 (`../prompt-v5-2026-12-14/`): one full run of the 18 cases, then four repeats of
T15–T18.

| Run | T01–T12 whole cases | Fields correct (T01–T14) | T15–T18 whole cases |
|---|---:|---:|---:|
| 2026-12-10 (`../prompt-v5-2026-12-10/`) | 10/12 | 36/43 | — |
| 2026-12-14 (`../prompt-v5-2026-12-14/`) | 10/12 | 36/43 | 1/4 |
| **2026-12-20 full run (`prompt-v5-gemma4_e4b.jsonl`)** | **10/12** | **36/42** | **1/4** |
| 2026-12-20 repeats of T15–T18 (`repeat-1..4.jsonl`) | — | — | 1/4 each time |

- **No regression.** The same cases fail as on 2026-12-14: T01 (onset omitted), T07 (fever/cough/cold omitted),
  T13 and T14 (partial).
- **Fields 36/42 instead of 36/43:** unsupported fields count in the total. On 2026-12-14, T13 also filled
  `hpi.course` without support (16/20); this time it did not (16/19). The number of correct fields is the same.
- **T15–T17 still fail every time** (5 of 5 runs each), because a relative's illness is filed as the patient's
  相關病史: T15 `["糖尿病","高血壓"]`, T16 `["太太有心臟病"]` (and 胸口悶 repeated as an associated symptom), T17
  `["我爸爸有心臟病"]`. The fix is left to #174's follow-up.
- **T18 passed in 5 of 5 runs here**, but on 2026-12-14 氣喘 was found in only 12 of 44 calls, depending on
  earlier requests. Still treat T18 as unstable, not as a pass.

## The demo lost the GPU before this run

A first attempt the same evening ran on the CPU: after 5 days of uptime, the demo's Ollama and Whisper containers
reported `Failed to initialize NVML` and `ollama ps` showed `100% CPU`, the same failure as on 2026-12-14. Those
results were discarded. After restarting the two containers, both used the GPU again (`ollama ps` 100 % GPU; the
Whisper log `whisper medium on cuda float16`), and the run above was made. The restart on the morning of the Final
Presentation and the three-step GPU check (#153) are needed for this reason.
