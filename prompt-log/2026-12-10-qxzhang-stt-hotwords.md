# Whisper medical vocabulary hint (#89)
- Date: 2026-12-10
- Author: 張棨翔
- Tool / model: Claude Code / Opus 5.5
- PR: —

## Prompt
In the demo 胸悶 came out as 熊悶/兇悶, so the TTAS lookup failed. Do #89: a medical vocabulary hint for Whisper,
measured with and without, checking that it does not insert terms that were not said.

## Output summary
- `services/stt/app/hotwords.txt` (27 terms, 待確認), passed as faster-whisper `hotwords`; `WHISPER_HOTWORDS`
  in compose and `.env.example`; 2 STT tests (7 → 9).
- `eval/stt_benchmark.py`: `--hotwords` and `--no-hint`, and an `inserted_terms` count per clip.
- Benchmark (GPU, medium and small, 36 clips) in `docs/cp3/evidence/stt-hotwords-2026-12-10/`; `DECISIONS.md` entry.

## Outcome
- Kept: on by default, since medical-term CER fell (medium 0.087 → 0.049) and no terms were inserted.
- Changed: 瘻管 did not improve, so the post-correction dictionary from #89 stays open.
- Rejected (and why): adding misheard forms such as 熊悶 to the TTAS synonyms; fixing the transcript is the cause.
