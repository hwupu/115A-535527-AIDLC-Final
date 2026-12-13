# Speaker roles behind a switch (#102)
- Date: 2026-12-13
- Author: 張棨翔
- Tool / model: Claude Code / Opus 5.5
- PR: —

## Prompt
Do #102 in full (AI labels each transcript line's speaker from content, the nurse corrects it), but behind a
switch that is off by default so the 12/21 demo is not at risk.

## Output summary
- api: `SPEAKER_ROLES` (off): on = one line per Whisper segment, `/speakers` labelling, labelled transcript for
  drafting, `PATCH /sessions/{id}/segments/{segment}` for the nurse's correction (audited, re-drafts, never
  relabelled by the AI). 4 tests (36 → 40); with the switch off the old timestamp test still passes unchanged.
- llm: `/speakers` with its own prompt (`speakers-v1`, then `speakers-v2`); short replies unknown in code; refused
  for models not in `SPEAKER_MODELS`. 6 tests (57 → 63). v5 untouched.
- web: speaker on every line, picked from a list, `transcript.speaker` messages. 3 tests (106 → 109).
- eval: `speaker_cases.json` (47 scripted lines from S01, S03, S04) and `run_speaker_suite.py`; evidence and
  `DECISIONS.md` entry.

## Outcome
- Kept: off by default; with it off, behaviour is unchanged.
- Changed: after the first measurement (v1: 4 wrong on gemma4:e4b) a new prompt version and a code rule for short
  replies (v2: 1 wrong); gemma3:1b mislabelled a home temperature as the nurse's, so unmeasured models are refused.
- Changed after the live test (12/13): the first UI cycled the label one tap at a time, and each tap waited for the
  session lock and its own re-draft, so taps queued and late replies flipped labels back. Now a list, the
  correction returns at once, and one re-draft runs 3 s after the last fix; it is skipped when a
  recording's draft already read the fix. New lines show 「AI 判斷中…」 until labelled (the PO had started
  setting every line by hand while they showed 未判斷). 2 api tests (40 → 42), 1 web test (109 → 110).
- Rejected (and why): enabling it by default; trusting the prompt alone for one-word replies.
