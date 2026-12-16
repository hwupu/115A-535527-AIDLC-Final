# Baseline tests U01–U04 (before): paper record followed by manual entry

Two paired runs with the same four people outside the team (U01–U04), facilitated by the PO (張棨翔). Instead of
using AI voice drafts, each nurse completed the traditional paper triage checklist (`docs/references/醫院檢傷問診病人查核表.md`)
and then manually entered the data into the nurse screen (with "病患不同意錄音" selected so the system audit log
recorded start and confirmation timestamps). All case details are fictional. Codes and roles only; no names.

Sources:
- Paper forms (pages 1–3) and stopwatch logs collected on 2026-12-11 (based on `BASELINE_TEST_FORM.md`).
- The system entry ran on another computer, whose database was not kept. **Times are from the stopwatch.**
- Scenario card S01 (發燒、咳嗽、喉嚨痛) used to avoid memorization from the earlier S03 tool runs.
- U01 and U03 got a list of the questions to ask (questions only, no answers), as in the tool runs.
- For comparison (after: the AI tool runs): `USER_TESTS_U01-U04.md`; final record scored in `TOOL_RUNS_FINAL_RECORD.md`.

| Run | Date | Nurse screen | Patient (S01 card) | Mode |
|---|---|---|---|---|
| 1 | 2026-12-11 | **U01** (其他) | **U02** (其他) | Paper + manual entry (Before) |
| 2 | 2026-12-11 | **U03** (護理師) | **U04** (醫師) | Paper + manual entry (Before) |

## 1. Questionnaire (page 1 of the form)

All four testers confirmed the verbal consent notice (fictional case, no audio recording, code-only records).

### Ratings & Choices

| # | Question (as printed) | U01 | U02 | U03 | U04 |
|---|---|---|---|---|---|
| 1 | 這次「寫紙本再打進系統」，比上次用 AI 草稿**更費力**。（1 = 非常不同意, 5 = 非常同意） | 5 | 5 | 4 | 5 |
| 2 | 哪一次比較快完成紀錄？ | AI 草稿 | AI 草稿 | AI 草稿 | AI 草稿 |
| 3 | 哪一次交給醫師的資料比較完整？ | AI 草稿 | AI 草稿 | AI 草稿 | AI 草稿 |

### Open question

**Q4. 紙本流程最花時間的是哪一步？**

| Tester | Role | Answer |
|---|---|---|
| U01 | 其他 | 「問診時寫紙本上」 |
| U02 | 其他 | 「量血壓的時候」 |
| U03 | 護理師 | 「量測數據後寫到紙本上後再次用到電腦上」 |
| U04 | 醫師 | 「Key in」 |

## 2. Timeline (page 2 of the form, stopwatch & system log)

| Step / Duration | Run 1 (U01 + U02) | Run 2 (U03 + U04) |
|---|---|---|
| T0 開始問診 | 0:00:00 | 0:00:00 |
| T1 紙本寫完 | 0:04:43 | 0:04:06 |
| T2 系統按下「確認並儲存」 | 0:08:05 | 0:06:51 |
| 問診＋寫紙本 (T1 − T0) | 4 分 43 秒 | 4 分 06 秒 |
| **重複輸入 (T2 − T1)** | **3 分 22 秒** *(note: handwritten 3:21 on form)* | **2 分 45 秒** |
| **紙本總時間 (T2 − T0)** | **8 分 05 秒 (485 s)** | **6 分 51 秒 (411 s)** *(note: handwritten 6:56 on form; 4:06 + 2:45 = 6:51)* |
| **對照：上次使用 AI 工具總時間 (After)** | **5 分 02 秒 (302.2 s)** | **3 分 28 秒 (207.6 s)** |
| **時間差異 (AI 工具 vs. 紙本基準)** | **快 3 分 03 秒 (−37.7%)** | **快 3 分 23 秒 (−49.5%)** |

*(Note: The AI tool times above are from November 2026 when Ollama ran on the CPU and included 117.1 s and 50.8 s of AI wait time. Duplicate manual entry time [T2 − T1] is 0 s in the AI workflow.)*

## 3. Data completeness delivered to physician (page 3 of the form, S01 answer key)

Checked against the final saved record in the system (`✓` correct, `✗` wrong, `○` omitted):

| # | Field | S01 Answer Key | Run 1 (U01 + U02) | Run 2 (U03 + U04) |
|---|---|---|---|---|
| 1 | 主訴 | 發燒、咳嗽、喉嚨痛 | ✓ | ✓ |
| 2 | 發作時間 | 昨天晚上 | ✓ | ✓ |
| 3 | 伴隨症狀 | 全身痠痛、咳嗽有痰、吞嚥痛 | ✓ | ✓ |
| 4 | TOCC 發燒咳嗽感冒 | 有 | ✓ | ✓ |
| 5 | TOCC 旅遊 | 無 | ✓ | ✓ |
| 6 | TOCC 職業 | 國小老師 | ✓ | ✓ |
| 7 | TOCC 接觸 | 有 | ✓ | ✓ |
| 8 | TOCC 群聚 | 有 | ✓ | ✓ |
| 9 | 量測禁忌 | 無（兩手都可以） | ✓ | ✓ |
| 10 | 血壓 | 122／80 | ✓ | ✓ |
| 11 | 脈搏 | 92 | **○ (漏掉)** | ✓ |
| 12 | 血氧 | 97 | ✓ | ✓ |
| 13 | 體溫 | **38.5**（在家量的 38.4 不算） | **○ (漏掉)** | ✓ |
| 14 | 出生日期 | 1998-05-14 | ✓ | ✓ |
| 15 | 陪同 | 無 | **○ (漏掉)** | ✓ |
| 16 | 行動 | 步行 | ✓ | ✓ |
| | **合計** | **16 欄** | **13 對 / 0 錯 / 3 漏** | **16 對 / 0 錯 / 0 漏** |

### Facilitator observations & safety findings

- **Run 1 (U01 + U02)**:
  - **Safety finding (vital signs / contraindications / TOCC omitted or wrong)**: **Yes** — omitted fields #11 (脈搏), #13 (體溫), and #15 (陪同). Both pulse and body temperature are critical vital signs.
  - **Transcription errors (written on paper but lost/mistyped during system entry)**: None (the fields were omitted during the initial interview/paper note-taking).
  - **General observation** (added by the facilitator on 2026-12-13): U01 hesitated over how to write down the
    blood pressure, pulse, SpO₂ and the other vital signs on paper, and said the way they are written is easy to
    misread. Pulse and temperature are the two vital signs missing from this record.
- **Run 2 (U03 + U04)**:
  - **General observation** (added by the facilitator on 2026-12-13): U03 hesitated for a moment when converting
    the date of birth from the 民國 year to the Western year. The final date was right (1998-05-14).
  - **Safety finding (vital signs / contraindications / TOCC omitted or wrong)**: **No** (all 16 fields accurate).
  - **Transcription errors (written on paper but lost/mistyped during system entry)**: None.
  - **Qualitative interview notes (from U04 clinical discussion)**:
    - In current clinical practice, nurses often click directly into the system during the interview if no queue is waiting, or jot down only vital signs and personal shorthand keywords (e.g., 「胸」, 「喘」) on paper rather than full sentences.
    - Emphasized that AI-generated drafts, vital signs, and TTAS reference levels must integrate directly into the hospital's HIS and TTAS six-category hierarchy; otherwise, staff still face manual key-in overhead.
    - Suggested positioning autonomous patient voice triage as a preliminary screening aid during peak congestion, while preserving nursing clinical judgment and sensitivity to anxious ED patients.

## 4. Summary comparison (Before vs. After) & Limits

- **Duplicate entry bottleneck**: In the traditional paper-to-system workflow, manual data re-entry (`T2 − T1`) consumed **41.6%** of total time in Run 1 (202 s / 485 s) and **40.1%** in Run 2 (165 s / 411 s).
- **Overall efficiency**: Even with legacy CPU inference delays, the AI draft workflow reduced total triage documentation time by **37.7%** (Run 1: 485 s → 302.2 s) and **49.5%** (Run 2: 411 s → 207.6 s). On paper, Q1 (paper was more effort) averaged **4.75 / 5**, and all four testers (4/4) said the AI run was faster.
- **Completeness: no gain.** The final records were not more complete with the AI tool, although all four testers
  (Q3) thought they were:

  | Final record, 16 fields | Wrong or missing | Safety findings |
  |---|---|---|
  | AI tool, run 1 (S03) | 4 (1 wrong, 3 missing) | systolic BP first confirmed as 2, then corrected; blood-pressure arm missing |
  | Paper, run 1 (S01) | 3 (0 wrong, 3 missing) | pulse and temperature missing |
  | AI tool, run 2 (S03) | 2 (1 wrong, 1 missing) | blood-pressure arm missing |
  | Paper, run 2 (S01) | 0 | none |

  The AI tool saved time. It did not make the record more complete, and its errors came from speech recognition
  (血壓 heard as 斜壓兩) and from a field the AI did not draft: the blood-pressure arm, said only inside
  「血壓量右手」, so the nurse had nothing to confirm.
- **Limits**:
  - Small sample size (two pairs, four participants); no statistical significance is claimed, nor are results generalized to all ED nurses.
  - Different scenarios were used across conditions (S03 for AI tool vs. S01 for paper baseline) to prevent answer memorization. S03 is the longer interview (dialysis, wristband, two BP values), so the time comparison, if anything, favours paper.
  - The field lists differ by scenario (see `TOOL_RUNS_FINAL_RECORD.md`), so compare "fields wrong or missing out of 16", not field by field.
  - No counterbalancing (all participants completed the AI tool run in November before the paper baseline in December).
  - Times come from the stopwatch. The system entry ran on another computer whose database was not kept, so they cannot be checked against an audit log. The handwritten totals differ from the computed ones by 1–5 s (3:21 vs 3:22; 6:56 vs 6:51); the computed values are used.
  - A nurse confirmed the S01 answer key on 2026-12-14 (#143); the scoring against it was done by the coding assistant.