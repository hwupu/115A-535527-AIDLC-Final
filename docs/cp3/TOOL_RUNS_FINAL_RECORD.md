# Tool runs: completeness of the final record (for the before/after comparison)

The before form (`BASELINE_TEST_FORM.md`, page 3) scores the record **finally saved in the system** against the
scenario answer key. To compare like with like, this file scores the two tool runs the same way: the record the
nurse confirmed, not the AI draft before the nurse's edits (raised in the #134 review).

Source: the workstation demo database (sessions SIM-000008 and SIM-000010, read 2026-12-10). Scenario S03, answer
key in `docs/cp2/SCENARIO_CARDS.md`. ✓ correct, ✗ wrong, ○ missing. **Scored by the coding assistant; a nurse
should check the judgment calls marked †.**

| # | Field | S03 answer key | 2026-11-23 (U01 nurse, U02 patient) | 2026-11-24 (U03 nurse, U04 patient) |
|---|---|---|---|---|
| 1 | 主訴 | 呼吸喘、下肢水腫 | ○ empty | ✓ 喘 † (下肢水腫 is under 伴隨) |
| 2 | 發作時間 | 今天 | ✓ 今天 | ✗ 昨天 † (昨天 is the missed dialysis) |
| 3 | 伴隨症狀 | 平躺較喘、咳嗽、腳腫 | ✓ 喘、腳腫 | ✓ 咳嗽、腳腫 |
| 4 | TOCC 發燒咳嗽感冒 | 有（咳嗽） | ✓ 有 | ✓ 有 |
| 5 | TOCC 旅遊 | 無 | ✓ 無 | ✓ 無 |
| 6 | 量測禁忌 | 左手（洗腎瘻管） | ✓ (STT wrote 毆管 for 瘻管) | ✓ (STT wrote 樓管 for 瘻管) |
| 7 | 禁止治療手圈 | 需要 | ✓ | ✓ |
| 8 | 血壓部位 | 右手 | ○ | ○ |
| 9 | 收縮壓 | 158 | ✓ 158 (AI drafted 2; the nurse corrected it) | ✓ 158 |
| 10 | 舒張壓 | 92 | ✓ 92 | ✓ 92 (AI missed it; the nurse added it) |
| 11 | 脈搏 | 88 | ✓ | ✓ |
| 12 | 血氧 | 93 | ✓ | ✓ |
| 13 | 相關病史 | 血液透析 | ✗ 感冒 (confirmed by the nurse) | ✓ 洗腎 |
| 14 | 出生日期 | 1958-03-09 | ✓ | ✓ |
| 15 | 陪同 | 兒子 | ○ (the AI quote failed the source check) | ✓ 兒子 |
| 16 | 行動 | 輪椅 | ✓ | ✓ |
| | **Total (16 fields)** | | **✓ 12 · ✗ 1 · ○ 3** | **✓ 14 · ✗ 1 · ○ 1** |

Time from start to confirmation (same sessions, from the audit log): 5 min 02 s and 3 min 28 s. Wrong or missing
safety fields (vital signs, 量測禁忌, TOCC) in the final record: none in either run; in the first run the wrong
systolic BP was confirmed and corrected 11 s later.

Limits for the comparison: two runs; scenario S03 here and S01 in the before runs; tool runs came first in both
pairs; the AI draft wait was 117 s and 51 s because the demo's Ollama ran on the CPU at the time (about 1 s on the GPU).
