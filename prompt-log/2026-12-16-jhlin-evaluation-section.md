# CP3 Evaluation section draft (#51)
- Date: 2026-12-16
- Author: 林均澔
- Tool / model: Claude Code / Claude Opus 5.5
- PR: (this PR)

## Prompt
撰寫 #51 Evaluation 節（英文），寫在 docs/cp3/report/03-evaluation.md，每個數字都附來源連結。資料：docs/cp3/USER_TESTS_U01-U04.md、BASELINE_TEST_FORM_FILLED.md、docs/cp2/evidence/，延遲數字由順松提供。

## Output summary
- `docs/cp3/report/03-evaluation.md`: question and method, time outcome (−37.7 %, −49.5 %), completeness outcome (no gain, three causes), tests of the AI parts, what did not work, limitations, what to test next.
- Numbers taken from `BASELINE_TEST_FORM_FILLED.md`, `USER_TESTS_U01-U04.md`, `TOOL_RUNS_FINAL_RECORD.md` and the evidence folders under `docs/cp3/evidence/`; each links to its source.
- `TODO(#41)` left for 劉順松's audit numbers (#181) and `TODO(12/21)` for the prompt-suite re-run on the demo commit.

## Outcome
- Kept: structure following the course's Evaluation criteria (outcome evidence, method, what didn't work, limitations).
- Changed: the GPU latency sentence, after checking it against the load-test table (one device 2.6–3.0 s median, not "about 1 s").
- Rejected (and why): counting the testers' ratings as outcome evidence; the scoring contradicts their completeness answer.

## 2026-12-17 — Audit rerun by 劉順松 (@414551016)

- Tool / model: OpenAI Codex (GPT-6).
- Instruction: Run the #181 analyzer on a demo SQLite copy and fill TODO(#41) using the two official simulated visits.
- Output: Read-only rerun of SIM-000008 and SIM-000010, cross-check of the three individual LLM latencies, and the audit table in §3.2.
- Kept the original paired comparison and linked the exact rerun results, including the three-sample interpolated p95, in [#41](https://github.com/hwupu/115A-535527-AIDLC-Final/issues/41#issuecomment-7809028829).
