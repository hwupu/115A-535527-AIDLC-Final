# 3. Evaluation

Written by 林均澔 (text) and 劉順松 (audit numbers, [#41]). Every number below links to the record it comes from.

## 3.1 The question and the evidence we collected

The collaboration problem: the triage nurse writes the interview on a paper checklist, then types the same
content into the hospital system, and the physician receives whatever survived that second step. Our tool should
remove the second write without making the record less complete or less safe. So we asked two outcome questions
and one supporting question:

| Question | Evidence | Source |
|---|---|---|
| Does the nurse finish the record faster? | Time from start to confirmed record: the same four people outside the team, two paired runs on paper + re-entry and two with the tool | [Paper runs][base], [tool runs][ut] |
| Is the record the physician receives as complete and as safe? | The final confirmed record scored field by field against the scenario's answer key | [Paper scoring][base-score], [tool scoring][final] |
| Where does the AI fail, and is it caught? | Prompt test suite, speech-recognition benchmark, speaker-label suite, load test, and what the nurses changed in the audit log | §3.4 |

**Method.** Four testers (U01–U04: one nurse, one physician, two others) worked in pairs, one on the nurse screen
and one playing the patient from a fictional scenario card. Both nurse-screen users got the same list of questions
to ask (questions only, no answers) in both conditions ([tool runs][ut-list], [paper runs][base]).

- **With the tool** (2026-11-23 and 11-24, scenario S03, a dialysis patient who is short of breath): the nurse
  recorded the interview, checked the AI drafts and confirmed the record. Times come from the audit log.
- **Paper + re-entry** (2026-12-11, scenario S01, fever and cough): the nurse filled in the hospital's paper
  checklist, then typed it into the nurse screen with recording refused. Times come from a stopwatch (T0 start, T1
  paper done, T2 saved).
- Both final records were scored against the scenario's 16-field answer key. A nurse checked the answer keys of
  S01 and S03 on 2026-12-14 and marked every row correct ([clinician check][clin]).

## 3.2 Outcome: the record took 38–50 % less time in two paired runs

| Run | Paper + re-entry | of which re-entry | With the tool | Difference |
|---|---:|---:|---:|---:|
| 1 (U01 nurse, U02 patient) | 8:05 (485 s) | 3:22 (41.6 %) | 5:02 (302.2 s) | **−37.7 %** |
| 2 (U03 nurse, U04 patient) | 6:51 (411 s) | 2:45 (40.1 %) | 3:28 (207.6 s) | **−49.5 %** |

Sources: paper times and re-entry share, [baseline §2 and §4][base-time]; tool times, [user tests §3][ut-time].

- On paper, about 40 % of the time was spent typing in again what was already written. With the tool there is no
  second write: the nurse confirms drafts instead. Asked which step of the paper process took longest, the nurse
  (U03) answered 「量測數據後寫到紙本上後再次用到電腦上」 and the physician (U04) 「Key in」 ([baseline Q4][base-q4]).
- The tool runs still included a long wait for the AI: 117.1 s and 50.8 s for the first draft, because the model
  ran on the CPU at the time ([user tests §3][ut-time]). It now runs on the GPU. In the load test, with speaker labels
  on, a draft arrived after a median of 2.6–3.0 s for one device and a p95 of 7.1–7.6 s with three devices
  recording at once ([load test][load]). We have not re-timed a
  full run since, so we report the slower November times.

**Audit rerun ([#41], [#181], [run output][audit-rerun]).** We ran the merged analyzer read-only against a copy of
the December 16 demo SQLite snapshot and selected the two simulated visits from the tool runs.

| Simulated visit | Confirmation interval (s) | Start event | Value edits / distinct fields changed | Draft acceptances | Individual LLM extraction latencies (s) |
|---|---:|---|---:|---:|---|
| SIM-000008 | 302.135 | `session_created` | 1 / 1 | 17 | 117.113, 39.962 |
| SIM-000010 | 207.638 | `session_created` | 1 / 1 | 18 | 50.772 |

Neither visit logged `session_claimed`, so the analyzer measured from `session_created` through the first
`report_confirmed`. The first rerun interval is about 0.065 s shorter than the value in the original user-test
timeline. The paired comparison above retains the published timeline values. A value edit changed a stored
field value. Accepting a draft was counted separately. All three successful extractions had valid timing
values (median 50.772 s). The run output records the interpolated p95 for reproducibility.

## 3.3 Outcome: the record was not more complete

| Final record, 16 fields | Wrong | Missing | Wrong field in the final record; safety finding during the run | Source |
|---|---:|---:|---|---|
| Tool, run 1 (S03) | 1 | 3 | Wrong: 相關病史 confirmed as 感冒 (key: 血液透析). During the run: systolic BP drafted as 2, confirmed, corrected 10.7 s later, so the final value is right; BP arm missing | [scoring][final] |
| Paper, run 1 (S01) | 0 | 3 | pulse and temperature missing | [scoring][base-score] |
| Tool, run 2 (S03) | 1 | 1 | Wrong: onset 昨天 (key: 今天); BP arm missing | [scoring][final] |
| Paper, run 2 (S01) | 0 | 0 | none | [scoring][base-score] |

**The tool saved time but did not improve completeness.** All four testers said the tool's record was more
complete ([baseline Q3][base-q1]); the scoring does not support that. This is why we do not count testers'
opinions as outcome evidence. The errors had three causes:

1. **A field the AI never drafted.** Both tool runs left the arm used for blood pressure empty. It was said only
   inside 「血壓量右手」, the AI did not draft it, and an empty field gives the nurse nothing to confirm. For a
   patient with a dialysis fistula this is a safety field: the nurse who checked our scenarios said it must always
   be recorded ([clinician check][clin-dec]). The checklist question about both arms now also needs the BP site ([#177], PR
   [#178]); this has not been re-tested with users.
2. **Speech recognition.** 「血壓」 was heard as 「斜壓兩」 and the AI read the systolic BP as 2. The nurse confirmed
   it and corrected it 10.7 s later ([user tests §2][ut-run1]). Values outside physical bounds are now dropped and
   numbers are computed from the quote in code ([#133], [#136]).
3. **The wrong sentence as source.** Run 2 recorded onset as 昨天 because 「昨天沒有去洗腎」 is in the same sentence
   ([scoring][final]). Run 1 recorded 相關病史 as 感冒 instead of 血液透析, most likely from 「因為感冒不舒服」 in the
   same sentence, and the nurse confirmed it. On paper, run 1 missed pulse and temperature, which the tester said
   are easy to write down wrongly ([baseline observations][base-obs]).

The scenarios differ (S03 is longer, with a fistula, a wristband and two BP values), so the counts are compared as
"wrong or missing out of 16", not field by field.

## 3.4 How the AI parts were tested on the final version

| Test | Result | Source |
|---|---|---|
| Prompt suite, prompt v5 on gemma4:e4b, temperature 0 (18 synthetic cases) | Final run on the demo commit `556b8c9` (2026-12-20): T01–T12 whole cases 10/12 and T01–T14 fields 36/42. The same cases fail as on 2026-11-22, 12-10 and 12-14 (fields 36/43 then; one fewer unsupported field now). T15–T18 (relatives' illnesses, denied history), added after the Week 15 ethics lab: 1/4 in all five runs | [12-10][ps10], [12-14][ps14], [12-20][ps20] |
| Speech recognition, Whisper medium on the GPU, 36 clips | Medical-term character error 0.087 without and 0.049 with the vocabulary hint; no inserted terms; 瘻管 still misheard | [STT benchmark][stt] |
| Automatic 瘻管 correction | Fixed 8 of 144 transcripts, but review found it inserting 瘻管 where nobody said it, so it was not adopted | [corrections][corr] |
| Speaker labels, 47 scripted lines | 41 right, 1 wrong, 5 left for the nurse (prompt v2) | [speakers][spk] |
| Several devices recording at once | 300 recordings, none failed; with 4 devices the draft p95 is 10.2–15.0 s | [load test][load] |

What the nurse sees when the AI is wrong: every drafted value carries its quote, a value without a quote in the
transcript is dropped, and nothing reaches the physician until the nurse confirms it (Technical section 1.4). In
the two user runs, during the checking interval logged in the audit trail, the nurses confirmed 17 and 18 drafts
and changed 1 value each ([user tests §3][ut-time]).

## 3.5 What did not work

- **Completeness** did not improve (§3.3), and the BP arm was missing in both tool runs.
- **A relative's illness becomes the patient's history.** 「我媽媽有糖尿病」 is drafted as the patient's own 相關病史.
  The quote is real, so the quote check cannot catch it; T15–T17 fail in 5 of 5 runs each ([#174], [12-14][ps14]).
- **Same input, different answer.** At temperature 0, T18 found 氣喘 in only 12 of 44 calls on 2026-12-14; the
  answer depended on what the model had processed before ([12-14][ps14]).
- **瘻管** is still misheard (樓管, 毆管) after the vocabulary hint; the nurse corrects it against the quote ([stt]).

## 3.6 Limitations

- **Small sample.** Two paired runs, four people, one of them a nurse. No statistical claim is possible.
- **Different scenarios.** The tool runs used S03 and the paper runs S01, so that testers would not remember the
  answers. S03 is the longer interview, so if anything the time comparison favours paper.
- **No counterbalancing.** Every pair used the tool first (November) and paper second (December).
- **Stopwatch for paper.** The paper runs' system entry was on a computer whose database was not kept, so those
  times cannot be checked against an audit log; handwritten and computed totals differ by 1–5 s ([baseline §4][base-limits]).
- **Old AI timing.** The tool times include CPU-era AI waits; the current GPU setup has not been re-timed end to end.
- **One clinician check.** One nurse checked the answer keys of three scenarios; the other eight scenarios and our
  split of the transcripts into questions and answers have not been checked by a clinician ([clinician check][clin]).
- **Not re-tested with users.** Every change made after the user tests (§3.3) is checked by automated tests or
  recordings only.
- **Facilitator.** The PO ran the sessions and recorded the observations; no one else watched.
- **Scoring by the coding assistant.** Both the paper and the tool records were scored against the answer key by the
  coding assistant. The nurse checked the answer keys (§3.1), not each score; the judgment calls are marked † in
  the [scoring file][final].
- **Not every nurse re-enters from paper.** The physician tester (U04) said that when no one is waiting, nurses
  often type straight into the system during the interview and write only vital signs and keywords on paper
  ([baseline notes][base-obs]). Our baseline (paper, then re-entry) is the busy-desk case, so the time saving may
  be smaller where nurses already type directly.
- This is a prototype on fictional data. We make no claim of clinical safety.

## 3.7 What we would test next

1. The same comparison with nurses only, on the same scenario in both conditions, in both orders (tool first and
   paper first), after the fixes in §3.3. This would show whether the time saving holds and whether completeness
   changes.
2. Wrong or missing safety fields per run as the main safety measure, starting with the BP arm.
3. A full timed run on the GPU setup, to replace the CPU-era wait.
4. The relative's-illness failure (T15–T17) after a prompt change, with each case repeated to measure how stable
   the answer is.

[#41]: https://github.com/hwupu/115A-535527-AIDLC-Final/issues/41
[#133]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/133
[#136]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/136
[#174]: https://github.com/hwupu/115A-535527-AIDLC-Final/issues/174
[#177]: https://github.com/hwupu/115A-535527-AIDLC-Final/issues/177
[#178]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/178
[#181]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/181
[base]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/docs/cp3/BASELINE_TEST_FORM_FILLED.md
[base-q1]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/docs/cp3/BASELINE_TEST_FORM_FILLED.md#ratings--choices
[base-q4]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/docs/cp3/BASELINE_TEST_FORM_FILLED.md#open-question
[base-time]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/docs/cp3/BASELINE_TEST_FORM_FILLED.md#2-timeline-page-2-of-the-form-stopwatch--system-log
[base-score]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/docs/cp3/BASELINE_TEST_FORM_FILLED.md#3-data-completeness-delivered-to-physician-page-3-of-the-form-s01-answer-key
[base-obs]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/docs/cp3/BASELINE_TEST_FORM_FILLED.md#facilitator-observations--safety-findings
[base-limits]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/docs/cp3/BASELINE_TEST_FORM_FILLED.md#4-summary-comparison-before-vs-after--limits
[ut]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/docs/cp3/USER_TESTS_U01-U04.md
[ut-list]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/docs/cp3/USER_TESTS_U01-U04.md#user-tests-u01u04-testers-ad-questionnaire-interview-and-timeline
[ut-run1]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/docs/cp3/USER_TESTS_U01-U04.md#run-1-a-asks-b-answers-sim-000008-audio-579-s
[ut-time]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/docs/cp3/USER_TESTS_U01-U04.md#3-timeline-seconds-from-opening-the-session-audit-log
[final]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/docs/cp3/TOOL_RUNS_FINAL_RECORD.md
[clin]: https://github.com/hwupu/115A-535527-AIDLC-Final/tree/main/docs/cp3/evidence/clinician-check-2026-12-14
[clin-dec]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/DECISIONS.md#2026-12-14--clinician-check-a-nurse-confirmed-the-ttas-rules-the-hint-words-and-the-answer-keys-143-34-89
[ps10]: https://github.com/hwupu/115A-535527-AIDLC-Final/tree/main/docs/cp3/evidence/prompt-v5-2026-12-10
[ps14]: https://github.com/hwupu/115A-535527-AIDLC-Final/tree/main/docs/cp3/evidence/prompt-v5-2026-12-14
[ps20]: https://github.com/hwupu/115A-535527-AIDLC-Final/tree/main/docs/cp3/evidence/prompt-v5-2026-12-20
[stt]: https://github.com/hwupu/115A-535527-AIDLC-Final/tree/main/docs/cp3/evidence/stt-hotwords-2026-12-10
[corr]: https://github.com/hwupu/115A-535527-AIDLC-Final/tree/main/docs/cp3/evidence/stt-corrections-2026-12-13
[spk]: https://github.com/hwupu/115A-535527-AIDLC-Final/tree/main/docs/cp3/evidence/speakers-2026-12-13
[load]: https://github.com/hwupu/115A-535527-AIDLC-Final/tree/main/docs/cp3/evidence/load-test-2026-12-13
[audit-rerun]: https://github.com/hwupu/115A-535527-AIDLC-Final/issues/41#issuecomment-7809028829
