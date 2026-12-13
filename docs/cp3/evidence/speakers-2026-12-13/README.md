# Speaker roles (#102): labelling accuracy, 2026-12-13

`eval/run_speaker_suite.py` on `eval/speaker_cases.json`: three scripted dialogues from the scenario cards
(S01 17 lines, S03 16, S04 14 with the daughter answering), each line with its true speaker. Workstation demo,
Ollama on the GPU. **Wrong** is the safety number (for example a patient's home reading taken as the nurse's);
**unknown** is an abstention the nurse resolves with one tap.

| Prompt | Model | Correct | Wrong | Unknown |
|---|---|---:|---:|---:|
| speakers-v1 | gemma4:e4b | 43 | 4 | 0 |
| speakers-v1 | gemma3:1b | 9 | 6 | 32 |
| **speakers-v2** | **gemma4:e4b** | **41** | **1** | **5** |
| speakers-v2 | gemma3:1b | 11 | 7 | 29 |

Fail → fix → re-run: v1 labelled one-word replies (「沒有。」「都可以。」) and took the nurse's 「阿嬤哪裡不舒服？」 for
family. v2 makes a reply of three characters or fewer unknown in code, and adds an example of a nurse addressing the
patient and of a patient mentioning a relative. The one v2 error: 「胸口悶悶的，大概兩個小時了。」 (patient) → family.

gemma3:1b labelled 「今天早上在家量耳溫三十八度四」 as the nurse's, so the llm service refuses speaker labelling for
any model not listed in `SPEAKER_MODELS` (default `gemma4:e4b`); the lines then stay unknown.

Limits: scripted dialogues written by the team, one sentence per line; real Whisper segments can split or join
sentences. Not yet run on recorded speech.
