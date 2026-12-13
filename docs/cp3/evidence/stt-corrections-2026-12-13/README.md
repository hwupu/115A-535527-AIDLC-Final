# STT post-correction dictionary (#89), 2026-12-13: measured, not adopted

**Not adopted** (`DECISIONS.md` 2026-12-13, "No automatic STT correction"). Review found sentences where the rule
inserts 瘻管 although nobody said it (「洗腎、卵管結紮」, 「樓管理員」). The code, `services/stt/app/corrections.tsv` and
`eval/stt_corrections_check.py` were removed before merging; they are in commit `dd511ad`. This folder keeps the
measurement that was made before that decision.

`python eval/stt_corrections_check.py docs/cp3/evidence/stt-hotwords-2026-12-10/*.jsonl` applies
`services/stt/app/corrections.tsv` to the saved transcripts of the 2026-12-10 hotword benchmark (36 clips × medium,
small × with and without the hint = 144 transcripts). The dictionary is text processing after Whisper, so this is
exactly what the service returns for those recordings. Output: `check-output.txt`.

| | Transcripts |
|---|---|
| Changed | 8 |
| 瘻管 fixed (揉管, 螺管, 樓管, 卵管, 儒管 → 瘻管) | 8 |
| Changed although the sentence has no 瘻管 | **0** |
| 瘻管 still wrong | 0 |

- Run also on the older local A1 benchmark (tiny, base, small, medium; not committed): 6 more fixed, 0 changed
  wrongly; tiny's two clips stay wrong because it also mishears 洗腎 (喜勝, 喜剩), so the rule has no context.
- The 2026-12-13 demo recordings (攏管, 瀧管) and sentences that must not change (輸卵管, 樓管 the building manager,
  洗腎 followed by 樓下的管理員) are in `services/stt/tests/test_stub.py`.
- Limit: one fictional sentence (P05) and one speaker; the rule only fires right after 洗腎 or 透析, so "左手有樓管"
  on its own is not corrected.
