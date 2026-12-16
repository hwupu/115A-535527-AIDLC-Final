# User tests U01–U04 (testers A–D): questionnaire, interview and timeline

Two paired runs with four people outside the team, facilitated by the PO (張棨翔). In each run one person used the
nurse screen and one played the patient from scenario card S03 (洗腎病人喘、腳腫, `docs/cp2/SCENARIO_CARDS.md`). All
case details are fictional. Codes and roles only; no names.

Sources:
- Questionnaire answers and observations: `docs/cp2/USER_TEST_PROTOCOL.md` (from the paper forms; questions in
  `docs/cp2/USER_TEST_FORM.md`).
- Interview, timeline and edits: the workstation demo database (sessions SIM-000008 and SIM-000010, audit log),
  read on 2026-12-13.
- Final record against the answer key: `docs/cp3/TOOL_RUNS_FINAL_RECORD.md`.
- The same four people on paper (before): `docs/cp3/BASELINE_TEST_FORM_FILLED.md`.

| Run | Date | Nurse screen | Patient (S03 card) | Session |
|---|---|---|---|---|
| 1 | 2026-11-23 | **A** (U01, 其他) | **B** (U02, 其他) | SIM-000008 |
| 2 | 2026-11-24 | **C** (U03, 護理師) | **D** (U04, 醫師) | SIM-000010 |

Both runs: prompt v5, gemma4:e4b, Whisper small. At the time, Ollama ran on the CPU (now the GPU), and a recording
was transcribed only after stop (now in parts, #112).

**What the nurse was given.** Before each run, the nurse-screen user (A and C) got a list of the questions to ask:
questions only, no answers. They did not see the patient's role card, the measured-values card or the answer key.
The paper baseline (`BASELINE_TEST_FORM_FILLED.md`) used the same kind of list, so both conditions had the same
prompts. A and B are not nurses, so without a list they would not have known what to ask. (Source: the facilitator,
2026-12-13.)

## 1. Questionnaire (page 1 of the form)

### Ratings (1 = strongly disagree, 5 = strongly agree)

| # | Question (as printed) | A | B | C | D |
|---|---|---|---|---|---|
| 1 | AI 草稿讓我更快完成檢傷紀錄。 | 5 | 5 | 4 | 5 |
| 2 | 我很容易看出哪些是 AI 草稿、哪些已經確認。 | 5 | 5 | 5 | 5 |
| 3 | 如果工作中有這個工具，我會想用。 | 5 | 5 | 5 | 5 |

### Open questions (answers as written)

**Q4. 用起來最卡、最想改的是哪裡？**

| Tester | Answer |
|---|---|
| A | 「更正式的 PDF 格式，又或者對接醫院系統。」 |
| B | 「如果可以辨別對話的角色。」 |
| C | 「等待輸入時間（語音轉文字檔）、可同步帶入 HIS 系統」 |
| D | 「語音轉成AI草稿時，有蠻多的需要一個一個確認，希望可以減少一個一個確認的次數（可以一小個區塊來確認）來加快草稿確認時間」 |

**Q5. 如果明天就上線，您最擔心什麼？**

| Tester | Answer |
|---|---|
| A | 「有沒有考慮到多台裝置負載的問題」 |
| B | 「會比較在意資料摘要的精準度。」 |
| C | 「多一份工作，希望可以自動帶入 HIS 會更好」 |
| D | 「怕導入後會因為多了步驟而減少護理師的使用意願」 |

**Q6 (physicians only). 看完確認後的報告，發作時間和 TOCC 看得清楚嗎？還需要再問病人什麼？**
D is a physician, but no Q6 answer was recorded. D played the patient and did not read the report as a physician.

**Additional comment from D:** 「建議可以依照『急診五級檢傷分類基準』當中聽到的主訴內容來自動填寫檢傷級數，因為護理師填寫主訴的選項之後，就會自動帶入檢傷級數，大差不差，除非可能因為有很多病發症的話，才會多調嚴重一點級數」

### Facilitator observations (nurse-screen users)

| Tester | Where they hesitated |
|---|---|
| A, C | When the transcript and the 量測禁忌 draft showed the STT error for 瘻管; while waiting for the AI draft |
| A | Pressed the record button before choosing 「同意，可以錄音」. The button would not press, and A hesitated until pressing the consent button. The disabled button does not say why. *(added 2026-12-13)* |
| C | Kept hesitating while pressing 確認 on the AI drafts one by one *(added 2026-12-13)* |

No one needed help, and both reports were confirmed. B and D played the patient and did not use the screen.

### What each answer led to

| Feedback | Outcome |
|---|---|
| A: formal printout | #99 ED-style printed record, merged. C and D saw it on 11-24: more formal, but HIS import matters more. |
| A, C: HIS integration | Not done: the scope excludes writing to a real HIS. Exports are copy, print and JSON. |
| A: several devices at once | #100 load test (PR #159). On the GPU, 3 devices recording at once see a draft p95 of about 7 s. |
| B: tell the speakers apart | #102 speaker roles by content, which the nurse can correct (PR #155). Voice separation (#9) not done. |
| B: summary accuracy | #89 vocabulary hint (merged). Automatic 瘻管 correction measured but not adopted (PR #156). Numbers are recomputed from the quote (#133, #136). |
| C: waiting for speech-to-text | #88 Whisper on the GPU (merged). #112 drafts while talking (merged). |
| D: confirm one by one | #113 confirm a whole section, except the safety fields (merged, #138). |
| D: fewer steps | #87 checklist prompts (merged). |
| D: triage level from the chief complaint | #115 TTAS reference level from a rule table, never selected for the nurse (merged, #140). The nurse still decides. |

## 2. The interview (what the nurse asked, what the patient answered)

The transcript is one block per recording, labelled `nurse`, because speaker roles did not exist then. The coding
assistant split it into questions and answers. The text is Whisper's output as stored. Misheard words are marked
[→ meant]. Nurse statements and dictated measurements are in italics.

### Run 1 (A asks, B answers), SIM-000008, audio 57.9 s

| # | Nurse (A) | Patient (B) |
|---|---|---|
| 1 | 好，請問目前有發燒咳嗽或感冒症狀嗎？ | 沒有發燒，但是有一點咳嗽，湯汁 [→ 躺著] 比較喘 |
| 2 | 過去兩個月內有去過國內或國外旅遊嗎？ | 沒有 |
| 3 | 請問你的兩隻手都可以量解壓 [→ 血壓] 嗎？ | 左手不行，我的左手有洗腎的毆管 [→ 瘻管] |
| 4 | *好，我幫您的左手戴上禁止治療的手圈。斜壓兩 [→ 血壓量] 右手，體斜壓 [→ 血壓] 158，92，脈搏 88，斜壓 [→ 血氧] 93* | — |
| 5 | 請問這次是哪裡不舒服來掛急診呢？ | 我今天喘到走不動，腳也腫起來。昨天沒有去洗腎，因為感冒不舒服 |
| 6 | 平常是週幾洗腎？ | 一三五 |
| 7 | 出生年月日式 [→ 是]？ | 民國四十七年三月九日 |
| 8 | 今天有人陪你嗎？ | 我是 [→ 兒子] 在外面停車 |
| 9 | 走路還可以嗎？需要輪椅嗎？ | 我拿柺杖走還可以，但是今天喘，給我輪椅好了 |
| 10 | 卸壓 [→ 舒張壓] 多少（a second, 3-second recording） | — |

Effects of the mishearings:
- 「斜壓兩」 became systolic BP **2**. The nurse confirmed it, then corrected it to 158 10.7 s later.
- 兒子 was lost in #8, so the 陪同 quote failed the source check and the field stayed empty.

### Run 2 (C asks, D answers), SIM-000010, audio 69.2 s

| # | Nurse (C) | Patient (D) |
|---|---|---|
| 0 | *你們可以問這些問題* (said before the interview started; not part of it) | — |
| 1 | 請問目前有沒有發燒咳嗽或感冒症狀嗎？ | 沒有發燒，但是有一點咳嗽，躺著比較喘 |
| 2 | 過去兩個月內有沒有國內外旅遊？ | 沒有 |
| 3 | 請問你的兩隻手都可以測量血壓嗎？ | 左手不行，我左手有洗腎的樓管 [→ 瘻管] |
| 4 | *好，那我幫你在左手戴上靜置療 [→ 禁止治療] 的手圈。血壓量右手，血壓 158，心跳 92，158 over 92，心跳 88，血氧 93* (self-correction) | — |
| 5 | 請問這次是哪裡不舒服來掛急診？ | 我今天喘到走不動，腳也腫起來，昨天沒有去洗腎，因為感冒不舒服 |
| 6 | 那你平常都是什麼時候洗腎？ | 135 |
| 7 | 你的出生日日 [→ 日期] 是？ | 民國47年3月9日 |
| 8 | 今天有人陪你來嗎？ | 兒子在外面停車 |
| 9 | 走路還可以嗎？需要坐輪椅嗎？ | 我拿柺杖還可以，但是今天喘，給我輪椅好了 |

Effect of the self-correction: the AI did not draft the diastolic BP (92), so the nurse added it.

Both nurses asked in the same order. They had the same question list, so the order most likely follows the list,
not their own working habit:
1. TOCC;
2. both arms, then the 禁止治療 wristband;
3. vital signs;
4. chief complaint;
5. dialysis days;
6. date of birth;
7. companion;
8. mobility.

The chief complaint came after the measurements, not first.

## 3. Timeline (seconds from opening the session, audit log)

| Step | Run 1 (A + B) | Run 2 (C + D) |
|---|---|---|
| Transcript appears (speaking + STT) | about 80 s | about 89 s |
| First AI draft (LLM time) | 196.6 s (117.1 s) | 139.8 s (50.8 s) |
| Re-draft after the second recording | 236.6 s (40.0 s) | — |
| Nurse checks and confirms | 236.6–270.9 s: 17 confirmations, 1 edit | 146.9–202.0 s: 18 confirmations, 1 edit |
| Triage level entered and report confirmed | **302.2 s (5 min 02 s)**, level 3 | **207.6 s (3 min 28 s)**, level 3 |
| AI field rejected by the checks | 陪同 (quote not in the transcript), twice | 加重／緩解因素 |

Run 1: six confirmations are logged at 236.6 s, the moment the re-draft finished. They had waited for the
session lock while the re-draft ran. Edits no longer wait like this for a speaker change (#102), but a field
confirmation still waits while a draft is running.

Waiting for the AI was about 39 % of run 1 and 25 % of run 2. The nurse's own checking took about 35–55 s.

## 4. From findings to changes

This section is for the CP3 Evaluation section (failures and limitations) and the Design section (how user testing
changed the tool). Each row has a finding from these runs or from the paper baseline, its cause, what we changed,
and how the change was checked.

**"Checked by" matters.** None of these changes was re-tested with users. They are checked by automated tests or
by a measurement on recordings. Say so in the report.

### Fixed

| Finding (run) | Cause | Change | Checked by |
|---|---|---|---|
| Systolic BP drafted as **2**, confirmed, corrected 10.7 s later (run 1) | STT heard 血壓 as 「斜壓兩」; the number was read from the misheard quote | A vital sign outside wide physical bounds is dropped, e.g. systolic 40–300 (PR #133). Numbers are computed from the quote, not taken from the model (#136) | Unit test with the exact quote 「斜壓兩右手體斜壓158」 → no value (`services/llm/tests`) |
| AI wait 117 s and 51 s; testers hesitated while waiting (both runs; C's Q4) | Ollama and Whisper ran on the CPU | Both on the GPU, with CPU fallback (#88, #117). Drafts while talking (#112) | A draft takes about 1 s on the GPU. A clip takes 0.3 s in STT. 3 devices at once: draft p95 about 7 s (PR #159) |
| Confirming 17–19 fields one by one (D's Q4; C hesitated over it, run 2) | One button per field | Confirm a whole section at once; vital signs, 量測禁忌, the wristband and the BP site stay one by one (PR #138) | Web tests |
| Who said what is unclear (B's Q4) | One transcript block per recording, all labelled nurse | Speaker labels by content, which the nurse can correct (PR #155, behind a switch) | API and web tests. Live test: 4 of 6 lines right before the fixes in that PR |
| Concern about several devices (A's Q5) | Not measured before | Load test, 1–4 devices recording at the same moment (PR #159) | 300 recordings, none failed |
| On paper, A was unsure how to write down the vital signs and found the notation easy to misread; pulse and temperature were missing (baseline run 1) | Free handwriting, no fixed place per value | The tool drafts each vital sign into its own field from the spoken label (血壓, 脈搏, 血氧), and the nurse confirms each one | Tool run 1 (A): pulse and SpO₂ right; systolic BP drafted as 2 and corrected (see the first row). S03 has no temperature, so temperature is not tested |
| On paper, C paused to convert the date of birth from 民國 to the Western year (baseline run 2) | Mental arithmetic (+1911) | The tool converts the 民國 year in code from the quote, not by the model (`services/llm/app/main.py`, `date_in`); the model had once miscounted 民國87 as 1997 | Unit test (`services/llm/tests/test_stub.py`). Both tool runs: 1958-03-09, right |
| Paper took 8:05 and 6:51; re-entry was about 40 % of it (baseline) | The paper record is typed in again | The tool drafts from the conversation, so nothing is typed twice | Tool runs: 5:02 and 3:28 (−38 % and −50 %) |
| A pressed record before giving consent and hesitated (run 1) | The record button is disabled until 「同意，可以錄音」 is chosen, but showed no reason | While consent is not chosen, the panel says 「請先在上方選擇病患是否同意錄音。」 under the button, linked with `aria-describedby`; it disappears after consent, and a refusal keeps 「請手動填寫報告」 (#167) | Web tests (`RecorderPanel.test.ts`, `NurseSession.recorder.test.ts`). Not re-tested with users |
| **The BP site (右手) was missing from the final record in both tool runs** | It was said only inside 「血壓量右手」, the AI did not draft it, and an empty field has nothing to confirm. The checklist question 「兩隻手都可以量血壓嗎？」 was linked to 量測禁忌 only. A nurse confirmed the site is always recorded when one arm cannot be used (#143) | The checklist question now also needs the BP site: with 量測禁忌 filled and no site, it shows 「部分：還沒問：血壓量測部位」 and jumps to that field (#177). The AI prompt is unchanged, so the nurse still enters the site | Web test (`ChecklistPanel.test.ts`). Not re-tested with users |

### Not fixed (say so in the report)

| Finding | Why it is still open | What we would do next |
|---|---|---|
| **The final record was not more complete with the tool** (4 and 2 fields wrong or missing; paper 3 and 0), although all four testers thought it was | Small sample, longer scenario on the tool side, and the errors above | Re-run both conditions on the same scenario, in both orders, after the fixes above |
| 瘻管 misheard as 毆管 or 樓管, kept in the 量測禁忌 quote (both runs) | The vocabulary hint (PR #144) lowered the medical-term error rate on 36 recordings from 0.087 to 0.049 with no inserted terms, but did not fix 瘻管. An automatic correction after 洗腎 or 透析 fixed 8 of 144 transcripts, but review found it inserting 瘻管 where nobody said it (「洗腎、卵管結紮」 → 「瘻管結紮」), so it was not adopted (PR #156, `DECISIONS.md` 2026-12-13) | The nurse corrects it against the quote, as both testers did. Possible later: keep the heard word and suggest 「瘻管？」 for the nurse to accept |
| 陪同 lost: 「兒子在外面停車」 heard as 「我是在外面停車」 (run 1) | STT error; the quote check then correctly refused the field | Ask about the companion as a separate question. Measure Whisper medium on the GPU (used now; small was used then) on this sentence |
| 發作時間 drafted as 昨天 (run 2; the card says today) | 「昨天沒有去洗腎」 is in the same sentence as the onset | Add this sentence to the prompt test suite (`eval/cases.json`) as a known failure |
| Confirmations during a re-draft waited about 40 s (run 1) | A field confirmation waits for the session lock while a draft runs. Speaker changes no longer wait (#102) | Apply the #102 approach (immediate write, one re-draft later) to field confirmations |
| HIS integration (A, C, D) | Out of scope: the AI never writes to a real HIS | Exports are copy, print and JSON; a hospital would need its own integration |

### What we would test next

- The same four steps with nurses only, on two scenarios, in both orders (tool first and paper first), after the
  fixes above. This would tell whether the time saving holds and whether completeness changes.
- Wrong or missing safety fields per run, as the main safety measure. The BP site is the first one to watch.
- How often the nurse corrects an AI draft. This is low here: 1 edit per run.

## 5. Limits

- Two runs, four people, one scenario (S03). No statistical claim is possible.
- The tool ran first in both pairs.
- The nurse-screen users read from a question list (questions only). The runs measure recording and confirming,
  not how a nurse decides what to ask. The same list was used on paper, so the comparison is fair on this point.
- The paper baseline (before) with the same four people is in `BASELINE_TEST_FORM_FILLED.md` (#151): 8:05 and 6:51 on paper, against 5:02 and 3:28 with the tool.
- A nurse confirmed the S03 and S01 answer keys on 2026-12-14 (#143). The scoring against them, and the split of the
  transcript into questions and answers, were done by the coding assistant.
- The AI wait times are from when Ollama ran on the CPU. On the GPU a draft takes about 1 s; a new timed run is
  needed before reporting a current figure.
- The facilitator also reported the observations, and no one else watched the runs.
