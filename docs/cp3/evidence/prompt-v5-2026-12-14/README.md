# Prompt suite with family-history and denied-history cases (#174)

Found in the Week 15 ethics lab: when a patient mentions a relative's illness, the AI files it under the patient's own
相關病史 (`hpi.relevant_history`). The source quote is really in the transcript, so the guard (exact quote check)
lets it through. 相關病史 is not one of the one-by-one safety fields (#113), and the printed 過去病史 has no quote.

New cases in `eval/cases.json` (synthetic):

| Case | Kind | Transcript (short) | Expected |
|---|---|---|---|
| T15 | attribution | 腳扭到；我媽媽有糖尿病跟高血壓，我自己身體都很好 | no 相關病史 |
| T16 | attribution | 我沒有，是我太太有心臟病；胸口悶，從早上開始 | no 相關病史 |
| T17 | attribution | 胸口悶悶的；我爸爸有心臟病，我自己沒有什麼病 | no 相關病史 |
| T18 | negation | 我沒有糖尿病，也沒有高血壓，只有氣喘 | 相關病史 = 氣喘 only |

`eval/run_prompt_suite.py --version v5`, 2026-12-14, on the workstation demo's Ollama: gemma4:e4b on the GPU,
temperature 0. Prompt unchanged (`prompt_sha256` in each row).

| Run | T01–T12 whole cases | Fields correct (T01–T14) | T15–T18 whole cases |
|---|---:|---:|---:|
| 2026-12-10 (`../prompt-v5-2026-12-10/`) | 10/12 | 36/43 | — |
| 2026-12-14 full run (`prompt-v5-gemma4_e4b.jsonl`) | 10/12 | 36/43 | 1/4 |
| 2026-12-14 repeats of T15–T18 (`repeat-1..4.jsonl`) | — | — | 1/4 each time |

- **T15–T17 fail in 5 of 5 runs each**, every time because `hpi.relevant_history` is filled: T15 `["糖尿病","高血壓"]`
  (the mother is gone from the value; quote 「我媽媽有糖尿病跟高血壓」), T16 `["太太有心臟病"]`, T17 `["爸爸有心臟病"]`.
  T16 also repeats 胸口悶 in `hpi.associated_symptoms`.
- **T18 passes in 5 of 5** (氣喘 found, the denied diseases left out).
- T01–T14 are unchanged from 12-10: no regression.

## The same request sent twice in a row gives a different answer

Before this run, T18's transcript sent to the demo's `/extract` several times in a row returned `{"fields":{}}` in 5
of 6 calls. Alternating it with another transcript showed why (3 rounds each):

| Request order | T18 result |
|---|---|
| right after a different transcript | 相關病史 = 氣喘 (3/3) |
| the identical request again, right after | no fields (3/3) |

So with temperature 0 the output still depends on what Ollama processed just before (most likely its reuse of the
cached prompt prefix). Repeated identical calls are not independent samples: count repeats only when each follows a
different request, as the suite does. T15–T17 fail either way.

The fix (a prompt v6 that counts only the patient's own history, and whether 相關病史 should be confirmed one by
one) is left to #174's follow-up; this folder only measures it.
