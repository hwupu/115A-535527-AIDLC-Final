# Long recordings sent in parts so drafts appear while talking (#112)
- Date: 2026-12-10
- Author: 張棨翔
- Tool / model: Claude Code / Opus 5.5
- PR: —

## Prompt
Do #112: split a long recording automatically and show partial AI drafts as each part is transcribed.

## Output summary
- `apps/web/src/composables/useRecorder.ts`: cut at the first pause after 12 s (volume low for 0.4 s) or at 25 s,
  then start the next part on the same microphone; each part is a complete MediaRecorder file. `shouldCut` is pure.
- `apps/web/src/api/http.ts`: parts of an open recording are sent without their own start/stop (no blinking
  recording light); audio after the stop is still wrapped (#83).
- Tests: 2 recorder, 2 socket (web 102 → 106). `DECISIONS.md` entry.

## Outcome
- Kept: the api is unchanged; it already transcribes each clip, offsets its time and never overwrites nurse fields.
- Changed: cut at pauses instead of a fixed 15–20 s, so words are less likely to be split.
- Rejected (and why): streaming MediaRecorder fragments (not independently decodable); a fixed-interval cut.
