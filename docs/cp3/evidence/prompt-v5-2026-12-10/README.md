# Prompt suite re-run after the number fixes (#136)

`eval/run_prompt_suite.py --version v5` on the #136 branch (spoken shorthand 一百五 → 150 and 百分之 → percent),
2026-12-10, on the workstation demo: Ollama, gemma4:e4b on the GPU, temperature 0.

| Run | T01–T12 whole cases | Fields correct (T01–T14) |
|---|---:|---:|
| 2026-11-22 (`docs/cp2/evidence/prompt-v5-2026-11-22/`) | 10/12 | 36/43 |
| 2026-12-10 (this folder) | 10/12 | 36/43 |

No regression. The prompt is unchanged (`prompt_sha256` in each row); none of the 14 cases says 「百分之」 or a
shorthand like 「一百五」, so the new behaviour is covered by the unit tests, not by this suite.
