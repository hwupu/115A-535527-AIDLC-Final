# Appendix: links

All links point to the public repository. Every number in the report links to its source in the section where it
appears; this appendix lists the main documents in one place.

## A.1 Repository and the version we demoed

| What | Link |
|---|---|
| Repository | <https://github.com/hwupu/115A-535527-AIDLC-Final> |
| Commit demoed at the Final Presentation (2026-12-21) | [`556b8c9`](https://github.com/hwupu/115A-535527-AIDLC-Final/commit/556b8c94e0103c3610b9bf68758c3ddd00006b8f) on `main` |
| Fixes after 2026-12-21 | None |
| Demo video (4 min 19 sec) | <https://youtu.be/3dpFVylpZUc> |
| Contributor graph, taken 2026-12-21 | Below; live page: <https://github.com/hwupu/115A-535527-AIDLC-Final/graphs/contributors> |

![GitHub contributor graph on 2026-12-21: claude 180 commits (co-author trailer), XiangLibra 105, hwupu 76, 414551016 22, junlinwk 17, LSS-580812 10](img/contributor-graph-2026-12-21.png)

## A.2 Handoff and decisions

| Document | What it is | Link |
|---|---|---|
| `README.md` | How to clone, run and test the project; team and steward rotation | [README][readme] |
| `DECISIONS.md` | Every significant decision, including Phase 3 and the steward records | [DECISIONS.md][decisions] |
| `docs/ARCHITECTURE.md` | System architecture, how to run and debug each service | [ARCHITECTURE.md][arch] |
| `docs/ROADMAP.md` | Schedule and checkpoints | [ROADMAP.md][roadmap] |
| `AI_USAGE_GUIDELINES.md`, `CLAUDE.md` | Rules for using AI in the project | [guidelines][aiuse], [CLAUDE.md][claude] |
| `prompt-log/` | One entry per logged AI-assisted change | [prompt-log][plog] |
| Project board | Issues and sprints | [GitHub project][board] |

## A.3 AI: prompt, tests and safeguards

| Document | Link |
|---|---|
| Extraction prompt v5 | [`services/llm/prompts/v5.txt`][v5] |
| Prompt card (scope, validation, known failures) | [`docs/cp2/PROMPT_CARD.md`][pcard] |
| Prompt test suite | [`eval/cases.json`][cases], runner [`eval/run_prompt_suite.py`][suite] |
| Speaker-label test suite | [`eval/speaker_cases.json`][spcases] |
| Test scenarios and scenario cards | [`docs/SCENARIOS.md`][scen], [`docs/cp2/SCENARIO_CARDS.md`][cards] |

## A.4 Evaluation evidence

| Evidence | Link |
|---|---|
| User tests with the tool (U01–U04): questionnaire, interview, timeline | [`USER_TESTS_U01-U04.md`][ut] |
| Paper + re-entry baseline with the same four people | [`BASELINE_TEST_FORM_FILLED.md`][base] |
| Final records scored against the answer key | [`TOOL_RUNS_FINAL_RECORD.md`][final] |
| Clinician check of the TTAS rules, hint words and answer keys | [`clinician-check-2026-12-14/`][clin] |
| Prompt suite runs | [2026-11-22][ps1122], [2026-12-10][ps1210], [2026-12-14][ps1214] |
| Speech recognition: model sizes; GPU; vocabulary hint; post-correction (not adopted) | [2026-11-22][stt1122], [2026-11-24][stt1124], [2026-12-10][stt1210], [2026-12-13][corr] |
| Speaker labels | [`speakers-2026-12-13/`][spk] |
| Several devices at once | [`load-test-2026-12-13/`][load] |
| Fresh clone following only the README | [`fresh-clone-2026-12-13/`][clone] |
| All CP3 evidence folders | [`docs/cp3/evidence/`][cp3ev] |

## A.5 Earlier checkpoints

| Document | Link |
|---|---|
| CP2 report | [`docs/cp2/Group01_CP2_Report.md`][cp2] |
| CP2 evidence | [`docs/cp2/evidence/`][cp2ev] |
| Walking skeleton | [`docs/cp2/WALKING_SKELETON.md`][ws] |
| CP1 interview notes | [`docs/interviews/`][interviews] |

[readme]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/README.md
[decisions]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/DECISIONS.md
[arch]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/docs/ARCHITECTURE.md
[roadmap]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/docs/ROADMAP.md
[aiuse]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/AI_USAGE_GUIDELINES.md
[claude]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/CLAUDE.md
[plog]: https://github.com/hwupu/115A-535527-AIDLC-Final/tree/main/prompt-log
[board]: https://github.com/users/hwupu/projects/3
[v5]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/services/llm/prompts/v5.txt
[pcard]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/docs/cp2/PROMPT_CARD.md
[cases]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/eval/cases.json
[suite]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/eval/run_prompt_suite.py
[spcases]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/eval/speaker_cases.json
[scen]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/docs/SCENARIOS.md
[cards]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/docs/cp2/SCENARIO_CARDS.md
[ut]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/docs/cp3/USER_TESTS_U01-U04.md
[base]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/docs/cp3/BASELINE_TEST_FORM_FILLED.md
[final]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/docs/cp3/TOOL_RUNS_FINAL_RECORD.md
[clin]: https://github.com/hwupu/115A-535527-AIDLC-Final/tree/main/docs/cp3/evidence/clinician-check-2026-12-14
[ps1122]: https://github.com/hwupu/115A-535527-AIDLC-Final/tree/main/docs/cp2/evidence/prompt-v5-2026-11-22
[ps1210]: https://github.com/hwupu/115A-535527-AIDLC-Final/tree/main/docs/cp3/evidence/prompt-v5-2026-12-10
[ps1214]: https://github.com/hwupu/115A-535527-AIDLC-Final/tree/main/docs/cp3/evidence/prompt-v5-2026-12-14
[stt1122]: https://github.com/hwupu/115A-535527-AIDLC-Final/tree/main/docs/cp2/evidence/stt-2026-11-22
[stt1124]: https://github.com/hwupu/115A-535527-AIDLC-Final/tree/main/docs/cp2/evidence/stt-2026-11-24-gpu
[stt1210]: https://github.com/hwupu/115A-535527-AIDLC-Final/tree/main/docs/cp3/evidence/stt-hotwords-2026-12-10
[corr]: https://github.com/hwupu/115A-535527-AIDLC-Final/tree/main/docs/cp3/evidence/stt-corrections-2026-12-13
[spk]: https://github.com/hwupu/115A-535527-AIDLC-Final/tree/main/docs/cp3/evidence/speakers-2026-12-13
[load]: https://github.com/hwupu/115A-535527-AIDLC-Final/tree/main/docs/cp3/evidence/load-test-2026-12-13
[clone]: https://github.com/hwupu/115A-535527-AIDLC-Final/tree/main/docs/cp3/evidence/fresh-clone-2026-12-13
[cp3ev]: https://github.com/hwupu/115A-535527-AIDLC-Final/tree/main/docs/cp3/evidence
[cp2]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/docs/cp2/Group01_CP2_Report.md
[cp2ev]: https://github.com/hwupu/115A-535527-AIDLC-Final/tree/main/docs/cp2/evidence
[ws]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/docs/cp2/WALKING_SKELETON.md
[interviews]: https://github.com/hwupu/115A-535527-AIDLC-Final/tree/main/docs/interviews
