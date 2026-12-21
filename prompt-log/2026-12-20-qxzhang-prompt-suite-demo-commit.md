# Prompt suite re-run on the demo commit (#50)

- Date: 2026-12-20
- Tool / model: Claude Code / Claude Opus 5.5
- Who: 張棨翔 (PO, LLM lead)

## Asked
Re-run the prompt test suite on the commit deployed for the Final Presentation and update the Technical (1.5) and
Evaluation (3.4) sections, removing their `TODO(12/21)` for the suite. The course asks for prompt test suite results
on the final version.

## Produced
- `docs/cp3/evidence/prompt-v5-2026-12-20/`: raw results of `eval/run_prompt_suite.py --version v5` on `556b8c9`
  (one full run and four repeats of T15–T18) and a README comparing them with 2026-12-10 and 2026-12-14.
- The suite lines in `01-technical.md` §1.5 and `03-evaluation.md` §3.4 now report the 2026-12-20 run and link it.

## Checked by the human
- Before running: no other job on the GPU (`nvidia-smi`). 張棨翔 approved restarting the demo's Ollama and Whisper
  containers after the first attempt ran on the CPU (the containers had lost GPU access).
- The README and the two report lines are reviewed in the PR.

## Not done
- The "version demoed" lines in `01-technical.md` and `05-appendix.md` stay `TODO(12/21)` until after the
  presentation; the 12/24 items stay in #50.

## Update, 2026-12-21 (after the Final Presentation)
- Asked: fill in what can be filled now instead of waiting for 12/24.
- Produced: the demoed commit `556b8c9` in `01-technical.md` §1.5 and `05-appendix.md` A.1 (the booth ran this
  commit all day; the demo worktree was not changed); "Fixes after 2026-12-21: None"; and in `04-team-process.md`
  the sentence that 劉順松 commits under two GitHub accounts (414551016 and LSS-580812), so the contributor graph
  matches the table.
- Left for submission day: the contributor graph screenshot and the merged-PR recount, which the course and the
  report tie to that day. If a fix merges after 12/21, the "Fixes after" line must list it.

## Update, 2026-12-21: packaging script (PR #192)
- Asked: a script that packages the CP3 submission as one zip.
- Produced: `scripts/package-cp3.sh`. It stops if a `TODO` is left in `docs/cp3/report/0*.md` or no contributor
  graph image is in the report, builds the PDF with `scripts/build-report.sh`, and writes
  `submission/Group01_CP3.zip` (report PDF, demo video link, repository and demoed-commit link), following the
  submission list in #50. `--draft` builds a test package named `_DRAFT` despite TODOs.
- Checked: run on `main`; it stopped on the remaining contributor-graph TODO, and the draft package was built
  (18-page PDF).
- After 吳普軒's review: the test counts in `01-technical.md` §1.5 were the 12-10 numbers. Re-counted on `main`
  2026-12-21: api 48, llm 66, stt 10, eval 7 (run locally, all passed) and web 126 (CI run on `dbae670`).
