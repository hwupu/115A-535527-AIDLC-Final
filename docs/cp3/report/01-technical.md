# 1. Technical


## 1.1 What we built

A web app for the emergency-department triage desk. It listens to the conversation between the triage nurse and
the patient, turns it into a transcript, and drafts the structured triage record (主訴, 現在病史, TOCC, 量測禁忌,
vital signs, date of birth, who came along, mobility). **The nurse checks every draft field, corrects it and
confirms it, and decides 檢傷級數 alone.** The physician then reads the confirmed record on another device, so the
nurse writes the record once and the handoff is complete.

Four screens share one session: **patient** (answers fixed questions one at a time, by voice or text; [#109]),
**triage nurse** (recording, transcript, drafts, confirmation, triage level), **physician** (read-only confirmed
record) and **admin** (evaluation runs and timing). Only simulated data is used.

**Demo video (5 min):** <https://youtu.be/3dpFVylpZUc>. The three figures below are frames from it, in scenario
S03 (a dialysis patient who is short of breath); a team member plays the patient and all data are fictional.

![Nurse screen when the record is opened](img/demo-nurse-screen.png)

*Figure 1. Nurse screen. Recording starts only after the patient consents; the patient's tablet answers are
already in the transcript; the checklist marks what is answered (AI 草稿 = AI draft); the yellow banner is a
量測禁忌 the nurse must confirm.*

![Transcript with speaker labels, drafts with source quotes, and the triage level chosen by the nurse](img/demo-quotes-and-level.png)

*Figure 2. Left: transcript with speaker labels the nurse can change. Right: each confirmed field with its
source quote (來源). Bottom: saving is blocked while one AI draft is unconfirmed, and 檢傷級數 is chosen by the
nurse.*

![Physician view of the confirmed report](img/demo-physician-report.png)

*Figure 3. Physician view: read-only, only after the nurse confirms; the nurse's level, the 量測禁忌, vital
signs with the BP site, and each field with its source quote.*

**Not built.** Danger-sign flags: the screens can show them as suggestions, but no clinician gave us thresholds,
so the backend sends none; the TTAS reference level covers SpO₂ and temperature from the official table instead
([#18]). Speaker separation by voice: lines are labelled by content and the nurse corrects them ([#9], [#102]).

## 1.2 How it works

```
 browser (Vue 3)                     api (FastAPI, SQLite)              stt (faster-whisper)
 nurse / patient screen ── audio ──▶ session + audit log ── clip ────▶ transcript + times
        ▲                            │        ▲                          (GPU float16, CPU int8)
        │  field.update (WebSocket)  │        └── drafted fields ──── llm service ── Ollama
        └────────────────────────────┘             (checked)            (prompt v5 + JSON Schema)
 physician screen ◀── polls confirmed record ── api
```

1. **Recording.** The nurse records on the nurse screen after the patient consents. A long recording is cut into
   parts at a pause after 12 s (at 25 s at the latest), so drafts appear while the nurse is still talking ([#145]).
   Audio is decoded in memory and never stored.
2. **Speech to text.** [`services/stt`][stt] runs Whisper (`small` on laptops, `medium` on the workstation) on the GPU
   when one works, otherwise on the CPU ([#117]), with a 27-term medical vocabulary hint ([#144]). Each part is
   placed after the earlier audio, so transcript times run on.
3. **Drafting.** The api sends the whole transcript so far to [`services/llm`][llm], which calls a local model
   through Ollama (`gemma3:1b` on laptops, `gemma4:e4b` on the workstation GPU) with prompt [v5][v5] and a JSON Schema
   of the allowed fields. Every field comes back as `{value, source_span}`.
4. **Checks in code** (1.4) keep or drop each field. Kept fields appear on the nurse screen as 「AI 草稿」 with their
   quote; tapping the quote highlights it in the transcript.
5. **Confirmation.** The nurse confirms or edits each field, or a whole section at once except the safety fields
   ([#138]). Saving is blocked while any AI draft is unconfirmed. The nurse picks 檢傷級數; a rule table may show a
   TTAS reference level next to the picker, never selected for the nurse ([#140]).
6. **Handoff.** The confirmed record becomes read-only. The physician screen polls for it; it can also be printed
   as an ED-style record ([#99]). Every action is in the audit log with before and after values.

## 1.3 Key architecture decisions

| Decision | Why | Evidence |
|---|---|---|
| Local models only (Ollama, Whisper) | No patient speech or text leaves the machine; the model is a setting | [`DECISIONS.md`][decisions] 2026-11-21, 2026-11-22 |
| Extraction is one prompt in a fixed workflow, not an agent | Each step can be tested and its failures named; the model has one narrow job | 1.4 |
| Every field quotes the transcript, and code checks the quote | A nurse can verify a field in one glance; an unsupported value is dropped, not shown | [`services/llm/app/main.py`][llmmain] |
| Numbers and dates are computed in code from the quote | The model miscounted 民國87 as 1997; STT heard 血壓 as 「斜壓兩」 and BP became 2 | [#133], [#136] |
| The TTAS reference level comes from a rule table, not the model | The level must be predictable and testable; the nurse still decides | [`services/api/app/ttas.py`][ttas], [#140], [#146] |
| SQLite with an audit table | One file, no extra service; every edit keeps before and after values | [`services/api/app/db.py`][db] |
| GPU first, CPU fallback | The workstation drafts in about 1 s; laptops without a GPU still run | [#117], [#144] |
| Cut recordings at pauses | Drafts during the conversation; each part is a complete, decodable file | [#145] |

## 1.4 How the AI is used

**Approach: a fixed workflow with two models.** Speech goes to Whisper, the transcript goes to one extraction
prompt, and code checks the result. We chose this over an agent because the task is narrow (copy facts the
patient or nurse said into known fields) and every wrong output must be caught by a rule we can test. There is no
retrieval: the model is not allowed to use outside knowledge ([`DECISIONS.md`][decisions], "No RAG").

**What the model decides and what the code decides**

| The model decides | The code decides |
|---|---|
| Which allowed field a sentence belongs to | Which fields exist (JSON Schema; anything else is rejected) |
| The value's wording for text fields (主訴, 現在病史) | Whether the quote really appears in the transcript (else dropped) |
| Which quote supports each value | Numbers and dates, recomputed from the quote; impossible vital signs dropped (e.g. SpO₂ 9, BP 2) |
| | Readings the patient took at home are not current measurements |
| | No triage level, diagnosis or treatment advice can be written (checked in the llm service and again in the api) |
| | An AI value never overwrites a field the nurse edited or confirmed |
| | The TTAS reference level (rule table), shown only after the nurse confirms its inputs |
| The nurse decides | Every field's final value, and 檢傷級數 |

**When the AI is wrong, slow or unavailable**

| Situation | What the nurse sees | Safeguard |
|---|---|---|
| Wrong value with a real quote | An 「AI 草稿」 field with its quote; the nurse corrects it | Nothing is saved until confirmed; the audit log keeps the AI value and the nurse's value |
| Real quote, wrong person (a relative's illness, e.g. 「我媽媽有糖尿病」) | The illness as the patient's own 相關病史, with the quote | None in code: the quote check cannot tell whose illness it is, and 相關病史 can be confirmed with its section. Known failure, T15–T17 fail 5/5 each ([#174]) |
| Value without support, or impossible number | Nothing: the field stays 「未提及」 for the nurse to fill | Quote check, plausibility bounds ([#133]) |
| Misheard medical word | The quote shows the misheard word (e.g. 樓管 for 瘻管) | Vocabulary hint ([#144]); 瘻管 still fails. An automatic correction was measured and not adopted, because it inserted 瘻管 where nobody said it ([#89]); the nurse corrects it against the quote |
| Slow model | Transcript appears first; drafts follow. On the workstation GPU a draft takes about 1 s; in November, on the CPU, 51–117 s | Parts of a long recording are drafted while talking ([#145]) |
| Model or STT down, timeout, broken reply | 「草稿功能暫停，請手動填寫欄位。」; transcript and edits are kept | api returns an error instead of guessing ([#80]); every field can be typed by hand |
| Patient does not consent to recording | 「病患不同意錄音：請手動填寫報告。」 | The whole record can be filled manually |

## 1.5 Tests and versions

- Automated tests on `main`: api 36, llm 57, stt 9, web 106, eval 5; CI runs lint, tests and a
  Docker build on every PR.
- Prompt test suite ([`eval/cases.json`][cases], 18 cases): prompt v5 on gemma4:e4b passes 10/12 whole cases on
  T01–T12, the same on 2026-11-22, 2026-12-10, 2026-12-14 and, on the demo commit `556b8c9`, 2026-12-20; fields on
  T01–T14 were 36/43 and are 36/42 on 2026-12-20, the same 36 correct with one fewer unsupported field
  ([evidence][ps], [demo commit][ps20]). T15–T18, added from the Week 15 ethics review, pass 1/4: a relative's
  illness is filed as the patient's history ([#174], [evidence][ps14]). T18's pass is unstable: at temperature 0
  its answer still depended on earlier requests (氣喘 found in 12 of 44 calls on 2026-12-14).
- STT on the workstation GPU (18 sentences, plain and masked): Whisper medium 0.3 s per clip; medical-term
  character error 0.087 without and 0.049 with the vocabulary hint, and no inserted terms ([evidence][stt]).
- Version demoed at the Final Presentation (2026-12-21): [`556b8c9`][demo-commit] on `main`; fixes after 12/21 are
  listed in the appendix.

[#80]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/80
[#99]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/99
[#109]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/109
[#117]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/117
[#133]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/133
[#136]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/136
[#138]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/138
[#140]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/140
[#144]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/144
[#145]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/145
[#146]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/146
[#89]: https://github.com/hwupu/115A-535527-AIDLC-Final/issues/89
[#174]: https://github.com/hwupu/115A-535527-AIDLC-Final/issues/174
[stt]: https://github.com/hwupu/115A-535527-AIDLC-Final/tree/main/docs/cp3/evidence/stt-hotwords-2026-12-10
[ps]: https://github.com/hwupu/115A-535527-AIDLC-Final/tree/main/docs/cp3/evidence/prompt-v5-2026-12-10
[ps14]: https://github.com/hwupu/115A-535527-AIDLC-Final/tree/main/docs/cp3/evidence/prompt-v5-2026-12-14
[ps20]: https://github.com/hwupu/115A-535527-AIDLC-Final/tree/main/docs/cp3/evidence/prompt-v5-2026-12-20
[v5]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/services/llm/prompts/v5.txt
[llm]: https://github.com/hwupu/115A-535527-AIDLC-Final/tree/main/services/llm
[llmmain]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/services/llm/app/main.py
[ttas]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/services/api/app/ttas.py
[db]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/services/api/app/db.py
[decisions]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/DECISIONS.md
[cases]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/eval/cases.json
[#18]: https://github.com/hwupu/115A-535527-AIDLC-Final/issues/18
[#9]: https://github.com/hwupu/115A-535527-AIDLC-Final/issues/9
[#102]: https://github.com/hwupu/115A-535527-AIDLC-Final/issues/102
[demo-commit]: https://github.com/hwupu/115A-535527-AIDLC-Final/commit/556b8c94e0103c3610b9bf68758c3ddd00006b8f
