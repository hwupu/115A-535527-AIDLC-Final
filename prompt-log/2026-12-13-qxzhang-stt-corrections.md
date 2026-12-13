# STT post-correction dictionary for 瘻管 (#89)
- Date: 2026-12-13
- Author: 張棨翔
- Tool / model: Claude Code / Opus 5.5
- PR: —

## Prompt
Finish #89 (Whisper medical vocabulary, without hallucinations). The hint (#144) did not fix 瘻管, and the 12/13
demo recordings heard 攏管 and 瀧管.

## Output summary
- stt: `corrections.tsv` (context | wrong forms | correct) and `corrections.py`; applied to each line after the
  Traditional Chinese conversion; `STT_CORRECTIONS` (on by default). 3 tests (9 → 12): every mishearing seen so far
  is fixed, six sentences that must not change stay the same (輸卵管, 樓管 the building manager…), the switch.
- eval: `stt_corrections_check.py` applies the dictionary to saved benchmark transcripts.
- Evidence `docs/cp3/evidence/stt-corrections-2026-12-13/`: 144 transcripts, 8 changed, 8 fixed, 0 wrong.
- `DECISIONS.md` entry (proposed), compose and `.env.example` switch.
- `docs/cp3/STT_TERMS_CHECK.md`: a clinician check sheet for both lists, to go with `TTAS_RULE_CHECK.md` (#143);
  a test keeps its word list equal to `hotwords.txt` (12 → 13).

## Outcome
- Kept: the rule needs 洗腎 or 透析 just before the word.
- Rejected (and why): replacing 樓管 or 卵管 anywhere (輸卵管 is a real term).
- Still open in #89: 林均澔's review of the lists, and a nurse's or doctor's check (待確認).

## Follow-up (same day): not adopted after review
- 吳普軒 reviewed the PR and showed sentences where the rule inserts 瘻管 although nobody said it (「洗腎、卵管結紮」,
  「樓管理員」, 「洗腎的樓管說」). He also argued that a wrong correction is harder for the nurse to catch than an
  obvious misspelling, and that rewriting the transcript changes the source sentence the nurse checks against.
- The PO chose option A: no automatic correction; 瘻管 stays a known limitation the nurse corrects.
- The assistant removed the correction code, its switch, its three tests and the check script from the PR. Kept:
  - the hint-list consistency test;
  - the clinician sheet, now with the hint list only and a question about a 「瘻管？」 suggestion;
  - the evidence folder, marked "not adopted".
- `DECISIONS.md` now records the rejection and the counter-examples. `ARCHITECTURE.md` and the CP3 technical report
  were updated to match. The removed code is in commit `dd511ad`.
