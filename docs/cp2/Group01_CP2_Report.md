# Group01 - Checkpoint 2

**AI voice triage assistant** | CSIC30216 AI-in-the-Loop in Software Project Cycle, NYCU, Fall 2026

吳普軒 314553047 · 張棨翔 414551004 · 劉順松 414551016 · 林均澔 112550026

Repository: https://github.com/hwupu/115A-535527-AIDLC-Final

> Updated 2026-11-29 (final). All four of us held the walking skeleton and merge day at one meeting on 2026-11-26
> (21:30–23:12, +08:00). The walking skeleton's slice was the CP2 record, not a new product feature (§9). What is
> not done or not tested is listed under "Known gaps".

## What the tool does

> Our tool helps emergency triage nurses to finish the intake record once and hand the physician a complete report by
> turning the nurse–patient conversation into a draft with quotes from it that the nurse checks and confirms, while
> the nurse still decides 檢傷級數. (Agreed by all four, walking skeleton Part 1.)

At the emergency-department triage desk, the tool listens to the nurse and patient, transcribes the conversation and
drafts a structured triage record (chief complaint, history, TOCC, vitals, measurement restrictions), with the
transcript quote behind every drafted field. The nurse checks, corrects and confirms each field and alone decides
the triage level (檢傷級數); the physician then reads the confirmed record. The AI never assigns a triage level,
gives medical advice or writes to a hospital system. Simulated data only.

**Does the tool use AI?** Yes: Whisper (speech to text) and a local Gemma model on Ollama (field extraction).

## Deliverables

The deliverables table, with the file for each item, is in [`README.md`](README.md) in this folder. The sections
below follow its numbering (1–10).

## 1. Working prototype

Four screens share one FastAPI backend and SQLite database, so different people on different browsers work on the
same visit:

- **Nurse:** starts a visit, records (or types) the conversation, reviews the AI draft field by field against its
  quote, edits, chooses the triage level and confirms. Can print the record in an ED-style layout (#99) or export it.
- **Physician:** sees only confirmed records, read-only, including the nurse's triage level.
- **Patient:** answers on their own screen by voice or text and never sees the AI draft (step-by-step questions, #109; checklist and keyboard shortcuts restored to main by #123).
- **Admin:** evaluation runs and JSON/CSV export.

Pipeline: browser recording → Whisper small (GPU if startup succeeds, otherwise CPU int8; whole clip after stop) → OpenCC to Traditional Chinese →
prompt v5 on Ollama (`gemma3:1b` by default, `gemma4:e4b` on the workstation) → quote and type checks → nurse review
→ confirmed record. Every nurse edit is stored with before/after values. If the model times out or returns broken
output, the nurse is told and finishes the record by hand (#80).

Run: `README.md` → 快速開始 (one script on macOS/Linux and Windows; Docker as an alternative). CI runs lint, type
checks, unit and integration tests and a Docker build on every PR.

**Week 12 lab (2026-11-23):** our status card was Track A, "our main task runs end to end". Group 03 used the prototype
and set it up from our README on a fresh Mac. Their four findings became issues (#86, #28, #97, #27); see §2.

## 2. Design rationale and user testing

Full text: `DESIGN_RATIONALE.md`. Key decisions and what shaped them (CP1 interviews, the Group 03 review in the Week 12
lab, and four outside-team participants):

- **The nurse confirms every field and decides the triage level** (CP1 interviews; course safety boundary). AI text
  is labelled 「AI 草稿」 until confirmed; an unmentioned field stays empty rather than becoming "no".
- **Every drafted field carries its transcript quote**, so the nurse can check it in place. Quote containment does
  not prove the quote supports the field, so review stays mandatory.
- **Local models only** (Ollama, Whisper): no patient speech leaves the machine; the model is a setting.
- **Whole-clip transcription after stop** instead of streaming: a thinner path that works reliably end to end.

Outside-team sessions (protocol, form and scenario cards: `USER_TEST_PROTOCOL.md`, `USER_TEST_FORM.md`,
`SCENARIO_CARDS.md`):

Four people outside the team (U03 a nurse, U04 a physician, U01 and U02 neither), in two runs of scenario S03:
each pair had one at the nurse screen and one playing the patient, facilitated by the PO (U01/U02 on 2026-11-23,
U03/U04 on 2026-11-24). Ratings, 1 = strongly disagree, 5 = strongly agree: (1) the AI draft
made the triage record faster, (2) it was easy to tell AI drafts from confirmed fields, (3) I would use it at work.

| Participant / role | Ratings 1/2/3 | Feedback and follow-up |
|---|---|---|
| U01: other profession, nurse screen | 5 / 5 / 5 | Formal printout (#99); HIS excluded; multi-device load remains #100. |
| U02: other profession, patient role | 5 / 5 / 5 | Correctable speaker labels (#102); summary accuracy needs held-out evaluation (#45). |
| U03: nurse, nurse screen | 4 / 5 / 5 | STT waiting time led to GPU fallback (#117); HIS excluded. |
| U04: physician, patient role | 5 / 5 / 5 | Fewer confirmation steps (#113); TTAS reference proposal accepted only with the safeguards in DECISIONS.md; implementation and clinical checks remain separate (#115). |

Original anonymized answers are retained in USER_TEST_PROTOCOL.md and DESIGN_RATIONALE.md. Four participants took part in two paired runs, not four independent task runs.

Measured in the two runs (demo database): start to confirm 5 min 02 s and 3 min 28 s; AI drafts against the S03
answer key 14/17 and 18/19 correct, none filled although not said. One safety finding: STT heard 血壓 as 「斜壓兩」
and systolic BP became 2; the nurse confirmed it and corrected it eleven seconds later. The facilitator saw hesitation
while waiting for the AI draft (partial drafts, #112) and at the misspelled 瘻管 (#89). Without a paper baseline these
are observations, not time saved. Details: `USER_TEST_PROTOCOL.md`, `EVALUATION_REPORT.md`.

## 3. Evaluation (interim)

Full text: `EVALUATION_REPORT.md`. Summary:

- **Extraction:** prompt v5 on gemma4:e4b drafts 36 of 43 expected fields correctly across 14 development cases,
  10/12 whole cases on T01–T12, and no wrong yes/no, number or date. The laptop default gemma3:1b drafts only 8/43.
- **Speech:** Whisper small, character error 0.146 (plain) / 0.131 (masked) at 1.7 s per clip; medium is more
  accurate but about 3× slower on CPU.
- **Not tested yet:** time saved, nurse-reviewed accuracy on held-out cases, more than one speaker, load, and
  time saved for outside users (two runs, no paper baseline). All prompt cases are development cases.

## 4. System prompt and prompt documentation card

- `services/llm/prompts/v5.txt` is the prompt the app sends to the extraction model (v1–v4 kept for the test
  history).
- `CLAUDE.md` is the system prompt for our coding agent (Claude Code); `AGENTS.md` links to it for other tools.
- `PROMPT_CARD.md`: what the AI does, the model and settings, the validation steps, boundaries (no triage level,
  diagnosis or identifiers) and known failure modes (wrong field for a correct quote, corrections, small-model
  omissions).

## 5. AI usage guidelines

`AI_USAGE_GUIDELINES.md` v0.3, approved by the team on 2026-11-24 (`DECISIONS.md`). v0.1 was the Week 3 plan; v0.2 (Weeks 8–11) described how we actually worked, e.g.
AI agents may approve or merge only on a named human's explicit instruction (#73, #74). v0.3 (Week 12 lab) rewrites
three rules so a reviewer can check them from a PR: PRs of about 400 changed lines at most, an approval counts only
with a written comment, and every PR fills in the template's "AI assistance" section (#96, #98).

## 6. Prompt test suite

`eval/cases.json`: 14 synthetic cases — typical visits, missing information, measured vs self-reported
temperature, corrections, prompt injection, a request for a triage level, mobility, empty input, a full S01 dialogue
(T13) and a Whisper-style run-on transcript (T14). Runner: `eval/run_prompt_suite.py`; raw outputs per run in
`docs/cp2/evidence/`.

Fail → fix → re-run: T01 failed under v2 (flat values rejected, 0/3 fields), passed under v3 after switching to
copied quotes (3/3; suite 4/12 → 8/12). The first v5 run truncated T13, turned 民國87 into 1997 and took a home
temperature as measured; after the JSON Schema, code-computed numbers/dates and the home-reading rule, the re-run
reached 36/43 fields with no wrong typed value.

## 7. DECISIONS.md

Entries from the project start (2026-09-21) through Week 12, each with context, decision, consequences and who
decided: topic, stack, steward rotation, model and runtime choices (Ollama, Whisper size, prompt v5), the patient
screen, speaker labels, Whisper on the GPU, the TTAS reference level by rule table, keeping the current exports,
no RAG, and the Week 8-12 steward records (Week 10 had no pull requests, #119). The Week 12 entry holds the
merge-day plan and outcome.

Steward weeks: 吳普軒 Week 8, 劉順松 Week 9 and Week 12, 林均澔 Week 10, 張棨翔 Week 11; each has an entry. Three
of them were written late, and they say so: Week 8 (no handover recorded), Week 9 (劉順松 worked on #73 that week
but made no steward reviews, so the week is recorded as not carried out) and Week 10 (no pull requests that week;
林均澔's reviews are in #74, #75, #90, #91 and #94). 劉順松's steward term is Week 12, in which he reviewed and
merged #94–#96, #98, #120 and #124. The single README/course-folder organization was confirmed by 劉順松 on Nov 26.

## 8. Contributions

Counted from GitHub on 2026-11-29, through main `849944c`. "Merged PRs" are PRs each member authored that merged
into `main` (documentation included); "with code" counts those that change `.py`, `.ts`, `.vue`, `.js` or shell
files. Reverted and restored PRs (#122/#123) stay in the counts.

| Member | Area lead (README) | Merged PRs | With code | Main code PRs | Approvals with a written comment (examples) | Steward week |
|---|---|---|---|---|---|---|
| 吳普軒 | Frontend, CI | 18 | 12 | #56, #70–#72, #74, #109 | #67, #68, #85, #117 | Week 8 |
| 張棨翔 | LLM, API, STT | 15 | 8 | #85, #95, #99, #117 | #80, #81, #82, #109 | Week 11 |
| 劉順松 | Audit log, metrics | 4 | 4 | #73, #80 | #74, #94–#96, #98, #120, #124 | Week 12 (Week 9 not carried out) |
| 林均澔 | Scenarios, test data, English docs | 3 | 2 | #81, #82 | #74, #75, #90, #91, #94 | Week 10 (no PRs that week) |

All four have at least two merged PRs with substantive code and at least two approvals with a written comment. The
amount of code is uneven, and that follows the area split: 吳普軒 built the frontend shell and screens, 張棨翔 the
model and speech services, 劉順松 the persistent workflow and evaluation (#73), and 林均澔 the recording UI and live
transcript. Some of 劉順松's approvals in Week 12 were carried out by Codex on his explicit instruction; the
`DECISIONS.md` Week 12 entry says which. Audit data: `evidence/closeout-2026-11-26/repository-review-audit.json`.

The GitHub contributor graph (`CONTRIBUTOR_GRAPH.png`, captured 2026-11-26) shows six identities for four people:

- `claude` (81 commits) is not a separate contributor. No commit on `main` is authored by Claude; GitHub credits
  it through the `Co-Authored-By` lines on commits that team members wrote with Claude Code, reviewed and merged.
- `414551016` (9 commits) and `LSS-580812` (5 commits) are both 劉順松's accounts, 14 commits in total.
- `hwupu` is 吳普軒 (52), `XiangLibra` is 張棨翔 (30), `junlinwk` is 林均澔 (5).

## 9. Walking skeleton

The course asks for the worksheets at `docs/walking_skeleton.md` and `docs/merge_day.md`; we keep all course files
under `docs/cp2/` (filled worksheets) and `docs/references/` (the instructor's blank originals).

All four of us held the session at the meeting on 2026-11-26, 21:30–23:12 (+08:00), and took Route 2 because the
prototype already ran end to end.

- **Done:** Part 1 (one agreed sentence, which opens this report); Part 2 (the path drawn, and every box explained
  by a non-author: 劉順松 the LLM service, 張棨翔 the API and the frontend, 吳普軒 the STT service); Part 3 (one piece each,
  connected on one branch, each explained by a non-author); Part 4 (#120, reviewed and merged by the steward,
  劉順松, at 21:44; #125 followed at 23:06); Part 5 (team check).
- **Not done as the worksheet intends:** the slice we built was the CP2 record (documents, plus packaging checks in
  `_package.py`), not a new feature on the product path. Nothing on the path was faked, the second user already
  worked and the AI failure state was already merged (#80, not counted again), so we spent the time on the record.
  The #120 review was not on screen with everyone watching, and the author did not reply before the merge.
- **Only the author could explain the frontend in full:** 張棨翔's explanation needed corrections from 吳普軒. Next
  time a teammate pairs with 吳普軒 on a frontend change.
- **What we learned:** the walking skeleton belongs at the start of a phase. Held after the prototype already ran,
  it turned into a records session. Worksheet: `WALKING_SKELETON.md` (final status at the top).

## 10. Merge day

The merges happened as reviewed PRs into `main` (2026-11-21 to 11-26); the four of us then met for merge day on
2026-11-26, 21:30–23:12 (+08:00) (see `MERGE_DAY.md`); no PR was left open at the end of the meeting. The record takes each member's last main feature: #80 (劉順松), #82 (林均澔), #117 (張棨翔) and #123 (吳普軒), with
three drivers and CI green on every merge commit. One finding: #110 (#87) and #111 (#28) were approved but merged
into stacked branches after their base had reached `main`, so they missed `main` until #123.

- Merge plan and outcome: `DECISIONS.md`, "Week 12 steward actions and future merge plan"
- Fresh-clone test (non-steward, README only): done at the meeting. Each member, including the non-stewards, ran nurse confirmation -> physician read from the README on their own machine.
- Worksheet: `docs/cp2/MERGE_DAY.md`

## Known gaps

- Walking skeleton: no new product feature was built in the session; its slice was the CP2 record (§9, #131).
- Merge day and the fresh-clone test are reported by the four of us; tester-by-tester run logs were not kept.
- On the laptop used for the closeout check (Nov 26) Ollama was not running; no new real-model run is claimed.
- Week 9 steward duties were not carried out; 劉順松's steward term is Week 12 (§7).
- User-test timing and provisional AI grading were reported by the facilitator; exact Nov 23 commit and historical N-xx mapping remain unrecorded. Nurse verification of grading, held-out evaluation and paper baseline are not completed.
- TTAS reference implementation (#115), load testing (#100), medical vocabulary and draft-streaming follow-ups are tracked separately. No clinical deployment or safety certification is claimed.
- Several AI-assisted PRs before Week 12 do not say what the AI did, and some `prompt-log/` outcomes were filled in
  late (on 2026-11-29); see `AI_USAGE_GUIDELINES.md`.

## AI use in this checkpoint

Claude Code and Codex helped write code, tests and documents, including this report; each AI-assisted change is
logged in `prompt-log/` and in its PR description. Not every earlier PR disclosed its AI use; the gaps are listed in
`AI_USAGE_GUIDELINES.md`. An AI agent approved or merged a PR only on a named member's explicit instruction, and that
member is responsible for it.
