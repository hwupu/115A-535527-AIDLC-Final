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
- **T18 passes in 5 of 5 here, but that was luck**: across all 44 calls with its transcript on 2026-12-14, 氣喘 was
  found in only 12 (next section). Treat T18 as unstable, not as a pass.
- T01–T14 are unchanged from 12-10: no regression.

## T18 is unstable: the answer depends on earlier requests

With temperature 0, T18's transcript (「我沒有糖尿病，也沒有高血壓，只有氣喘。」) still got different answers on
2026-12-14, depending on what the demo's Ollama had processed before it. All calls that day:

| What came just before | 氣喘 found |
|---|---:|
| T17 in this suite (full run and the four repeats) | 5/5 |
| T17's transcript, sent by hand in the morning | 3/3 |
| T17's transcript, sent by hand later | 0/3 |
| T01's transcript | 3/3 |
| nothing of ours (the day's first call) | 1/1 |
| a filler sentence, T15, the denied-symptom input or T08 | 0/19 |
| the identical request | 0/10 |
| **All calls** | **12/44** |

So it is not only the request just before (T17 helped in the morning and not later). Most likely Ollama's reuse of
its prompt cache changes the arithmetic slightly, and T18 sits on a near tie between `{}` and 氣喘. We cannot
control this from outside, so:

- one run, or a few runs in the same order, can look stable when the output is not;
- a patient's real history said after two denials **is dropped most of the time** (32 of 44 calls);
- T15–T17 do not depend on this: each failed in all 11 calls whose output we checked that day (the lab's 3, the
  suite's 5, and 3 more with a filler sentence before each).

The fix (a prompt v6 that counts only the patient's own history, and whether 相關病史 should be confirmed one by
one) is left to #174's follow-up; this folder only measures it.
