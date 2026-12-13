# CP3 report: Design section draft (#149)
- Date: 2026-12-13
- Author: 吳普軒 (hwupu)
- Tool / model: Claude Code / Claude Opus 5.5
- PR: #166

## Prompt
"Let's do #149": draft the CP3 Design section in `docs/cp3/report/02-design.md` from the repo's sources. Follow-ups: add the
accessibility baseline (my WCAG experience; legible, mainstream UI from the start; compact staff layout after the first
internal review; later revisions were about the flow and accuracy of 檢傷問診); self-grade against the rubric and
improve; make the file ready to copy into the report; leave the pre-PDF checks where an agent can find them.

## Output summary
- `docs/cp3/report/02-design.md`: sections 2.1–2.5 (user experience and principles, accessibility baseline, review and user
  testing, Phase-3 changes with their sources, lessons). Sources: `docs/cp2/DESIGN_RATIONALE.md`,
  `docs/cp2/USER_TEST_PROTOCOL.md`, `docs/cp3/TOOL_RUNS_FINAL_RECORD.md`, `DECISIONS.md`, `docs/frontend/`, and
  PRs #99, #109, #110, #111, #117, #133, #138, #140, #144, #145.
- An HTML comment at the top of the file lists what to update before the PDF (open PRs #155, #156, #159; #27; #143;
  retest; screenshot). The same list is a comment on #50.

## Outcome
- Kept: the decision tables, the accessibility section (content from me), facts checked against the PRs and
  `DECISIONS.md`. Course page checked: no page limit for the report.
- Changed: removed a "not a formal WCAG audit" sentence (the WCAG rules are my experience-based heuristics, not a
  conformance target); moved task time and accuracy to the Evaluation section to avoid two sources for one number;
  dropped the README row (not a UX decision).
- Corrected during the AI's self-check: UI strings are in one folder, not one file; the 8.7 % → 4.9 % figure is a
  character error rate; the missing BP arm (found 12/10) did not shape the checklist (#87); "participants focused on
  the work" was replaced by what the records show.
- Update (same day): moved to `docs/cp3/report/02-design.md` with `# 2. Design` headings, following the
  one-file-per-section layout in #154. Removed "danger flags are shown as suggestions": flags were never built (#18
  closed without them, `DECISIONS.md` 2026-12-13 in #154).
- Update (same day): after PRs #155 and #159 merged, 2.4 now says speaker roles are built but off by default
  (with the measured models), and states the load-test design result (300 recordings from 1–4 devices, none
  failed; at most 3 devices record at once). Latency numbers are left to the Evaluation section.
