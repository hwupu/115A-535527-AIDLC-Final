# Record button says why it cannot start before consent (#167)
- Date: 2026-12-13
- Author: 吳普軒
- Tool / model: Claude Code / Claude Opus 5.5
- PR: —

## Prompt
"take over #167"

## Output summary
- `RecorderPanel.vue`: new optional prop `disabledReason`. While the button is disabled, the text is shown under it
  and linked with `aria-describedby`. The C2 contract (props, emits) is unchanged.
- `NurseSession.vue`: passes 「請先在上方選擇病患是否同意錄音。」 only while consent is not chosen. A refusal keeps
  the existing 「病患不同意錄音：請手動填寫報告」.
- Tests: panel (text, `aria-describedby`, gone when enabled, nothing without a reason) and nurse screen (before
  consent, after consent, after refusal).
- `docs/cp3/USER_TESTS_U01-U04.md` §4: the finding moved from "Not fixed" to "Fixed", noting it was not re-tested
  with users.

## Outcome
- Kept: the hint text only; checked on the mock nurse screen.
- Changed: shortened the first wording, which wrapped to two lines.
- Rejected (and why): scrolling or focusing the consent question on click. The question sits right above the
  panel, so the text is enough.
