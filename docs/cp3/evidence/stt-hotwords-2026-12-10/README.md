# Whisper medical vocabulary hint (#89), 2026-12-10

`eval/stt_benchmark.py --models medium small --device cuda --compute-type float16
--hotwords services/stt/app/hotwords.txt`, once with `--no-hint` (the list is loaded only to count inserted terms)
and once with the hint. Same 36 clips as A1 (18 fictional sentences, plain and masked, one speaker), workstation
RTX 3090.

| Model | Medical-term CER, no hint → hint | Clips better / worse | Inserted terms, no hint / hint |
|---|---|---|---|
| medium | 0.087 → 0.049 | 5 / 0 | 0 / 0 |
| small | 0.165 → 0.068 | 11 / 4 | 0 / 0 |

- Fixed with the hint: 盤尼西林 (潘尼西林, 凡尼希臨) in all four clips; 胸悶 heard as 兄們 in the masked clips.
- Not fixed: 瘻管 is still 卵管, 螺管 or 樓管; it needs the post-correction dictionary listed in #89.
- small's four "worse" clips: P06 only writes digits instead of Chinese numerals (its labels improve, 協壓 → 血壓;
  the digits-normalised CER goes 0.385 → 0.231); P08 and P13 change one ordinary character (了 → 的, 坐 → 做).
- "Inserted terms" counts list words in the transcript that are not in the sentence: the hallucination check #89
  asks for. None in either run.

Files: `stt-benchmark-no-hint.jsonl`, `stt-benchmark-hint.jsonl` (one row per clip, with `inserted_terms`).
