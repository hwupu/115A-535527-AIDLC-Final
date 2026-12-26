# Decisions Log

**Project complete (2026-12-26). Last code steward: 吳普軒 (Week 16, Dec 21 – 27); there is no next handover.** Rotation schedule: `README.md`.
Update this line via PR at every handover. Week 9 (劉順松) now has a retrospective evidence record below; a completed handover or formal review during that week is not verified. Week 10 (林均澔) was also recorded late. Week 13 (林均澔, Nov 30 – Dec 6) was also recorded late (entry below); neither the Week 12 → 13 nor the Week 13 → 14 handover was recorded. The Week 14 → 15 and Week 15 → 16 handovers are recorded below (2026-12-13, 2026-12-20). Retrospective documentation must distinguish evidenced implementation from steward actions.

Entry format: Status, Context, Decision, Consequences, Decided by. New entries go at the top of the 2026-11 block.

## 2026-12-26 — Week 16 steward (吳普軒): record of the week and project completion
- Status: proposed by 吳普軒; accepted when a teammate approves this PR
- Context: 吳普軒 is the code steward for Week 16 (Dec 21 – 27), the presentation week and the last week in the
  rotation. `main` was frozen from 12/20; only the report, its evidence and the packaging script were merged.
- What happened (Taiwan time):
  - 12/21: the Final Presentation. 張棨翔 restarted the demo at 9:30 on `556b8c9`, checked the GPU, HTTPS and phone
    recording, and turned the Cloudflare route off after the booth (#153).
  - 12/21: four PRs by 張棨翔, each approved by 吳普軒 and then merged:
    - #191 (prompt suite re-run on the demo commit; `dbae670`), after recomputing the results from the jsonl files.
    - #192 (`scripts/package-cp3.sh`; `5375f0b`), after a change request: missing prompt-log entry, outdated test
      counts, the contributor graph and the merged PR counts.
    - #193 (screenshots and demo video link; `5667332`), after a change request on the merged PR count.
    - #194 (wrong fields named, two limitations, per-student minimums; `87a7b1a`).
  - 12/21: 張棨翔 uploaded CP3 to E3, packaged from `main` at `87a7b1a`. #50, the last open issue, was closed on 12/25.
- Decision: the project is complete. No more features or fixes are planned, and there is no next steward.
- State at completion: no open issues or PRs, every card on the board is Done, and CI on `main` is green. The
  application code has not changed since the demo commit `556b8c9`.
- Not done, and staying that way: the known limits in `README.md` and in the CP3 report (Evaluation 3.5 and 3.6). The
  tool is a course prototype tested with simulated data only. It is not validated for clinical use.
- Consequences: the repository stays public and unchanged for grading. Anyone who continues the work starts from
  `README.md` and `docs/ARCHITECTURE.md`. Peer evaluations are individual E3 uploads, due 12/27, and are not kept here.
- Decided by: 吳普軒, pending a teammate's approval; drafted with Claude Code

## 2026-12-20 — Week 15 → 16 handover: 張棨翔 to 吳普軒
- Status: proposed by 張棨翔; 吳普軒 confirms by approving this PR. The 15-minute checklist walkthrough (PR template,
  CI green, `DECISIONS.md`, no real data or keys) is to be done at the handover.
- Context: Week 16 (Dec 21 – 27) is the presentation week: Final Presentation on 12/21 (10:10–12:00, booth set up
  by 10:20; location still to be announced on 12/20) and the CP3 submission on 12/24, 23:59, no late submissions.
  `main` is frozen from 12/20; only report text and the TODO items below are merged.
- Open PRs at handover: #184 (#150, Team process, 劉順松), waiting for 林均澔's second review. It closes #150.
- Risks and dates for Week 16:
  - 12/21, 9:30: restart the demo and check the GPU in three steps (#153); the containers have run since 12/15 and
    can lose the GPU. Then turn the Cloudflare route on, and off again after the booth.
  - 12/21 or after: the `TODO(12/21)` items listed in #50: the commit demoed, and a prompt-suite re-run on it for
    `01-technical.md` and `03-evaluation.md`. The demo runs `556b8c9` (12/20). Check the GPU for other users' jobs
    before the re-run.
  - 12/24: recount merged PRs and take the contributor-graph screenshot that day (#184, #50); build
    `Group01_CP3_report.pdf` with `scripts/build-report.sh`; `grep -n TODO docs/cp3/report/*.md` must be empty;
    submit the report, the video and the repo link on E3; each member submits the peer evaluation.
  - Nothing is known to be broken on `main`; CI was green before each merge this week.
- Next: Week 16 is the last week in the rotation (`README.md`).
- Decided by: the rotation in `README.md`; recorded by 張棨翔, with Claude Code drafting

## 2026-12-16 — Week 15 steward (張棨翔): record of the week
- Status: completed 2026-12-20 (handover entry above)
- Context: 張棨翔 is the code steward for Week 15 (Dec 14 – 20), the Buffer sprint: feature freeze, `main` frozen
  Dec 20. 張棨翔 also wrote most of the open work, so another member approves 張棨翔's PRs (handover entry below).
- Handover from Week 14: 張棨翔 approved #170 on 12/14. The 15-minute checklist walkthrough with 吳普軒 was done.
- What happened (Taiwan time):
  - 12/14: the PRs open at handover were approved and merged: #166 (#149, Design section; the seven points of the
    12/13 change request were all addressed; `5c676f6`) and #169 (#167, consent hint on the record button;
    `6339cf0`). Also #170 (`f97ba5a`) and 林均澔's #172 (Week 13 record; `f6eb1d2`), after resolving its
    `DECISIONS.md` conflict by keeping both entries.
  - 12/14: "Request changes" on 林均澔's #171 (#24, C5), for a real problem: 「找不到這句來源」 was shown for quotes
    the api accepts (with a speaker label, or across two lines), because the panel checked each line alone. The PR
    description also lacked the AI-assistance section, the "I read every line" box and a prompt-log. 林均澔 fixed
    both the same day, with tests. 吳普軒 approved on 12/14; 張棨翔 approved on 12/16 after checking each point
    against the api's `transcript_of`. Merged 12/16 (`7994b9d`).
  - 張棨翔's own PRs, each approved by 吳普軒 before the merge: #173 (#152, demo video script; `f23a423`), #178 (#177,
    the checklist asks for the BP site, a safety fix from the clinician check; `088473f`) and #179 (#102, speaker
    roles stay on in the demo; `2147f8b`). 張棨翔 approved 吳普軒's #180 (Design 2.4 follows #179; `de107d5`), merged
    after #179 because it cites that entry.
  - 12/15: #176 (#143) conflicted with #179 in `DECISIONS.md`; resolved by keeping both entries.
  - Board: after the clinician check, #42 and #43 were closed as completed and #45 and #46 as not planned (12/14).
    By PO decision on 12/16, #27 (physician sees the full transcript and the first AI draft) was closed as not
    planned (feature freeze; it needs a new API), and #41 was narrowed (the error-injection tool is dropped).
  - Demo (#153): on 12/14 the ollama container had lost the GPU (NVML error) and was restarted once another user's
    job had finished. 張棨翔 then tested the HTTPS address with a phone and a second laptop (microphone, transcript
    and draft all worked) and turned the route off. On 12/15 the workstation rebooted; the demo containers have no
    restart policy, so the demo stayed down until it was started again on `main` (`de107d5`), with Whisper and
    gemma4 back on the GPU.
  - 12/16: 劉順松 opened #181 (#41, audit analyzer). 林均澔 requested changes the same evening for three points:
    the confirmation time started at `session_created`, so a visit where the patient answers on the tablet first
    also counted the patient's answering and waiting time (start at `session_claimed` when present); the synthetic
    SQLite tests were not in the repo; the PR description lacked parts of the template. 劉順松 updated all three the
    same day (`session_claimed` start, `eval/test_audit_metrics.py` with both flows) and asked for a second review.
  - 12/16: 林均澔 opened #182 (#51, Evaluation section draft, with `TODO(#41)` for 劉順松's numbers) and #183 (#53,
    Final Presentation talk, visitor script and Q&A). 林均澔 approved 張棨翔's #175 and #176. 劉順松 reviewed #175
    (T15–T18 cases and expected answers are sound; one non-blocking suggestion on wording).
  - 12/16: the PO asked by LINE that 劉順松 and 林均澔 review each other's work (劉順松: #182, #183, #175; 林均澔: a
    second review of #181, #176, then #150) and offered 林均澔 two parts of #50: the appendix (`05-appendix.md`) and
    the steps to join the sections into `Group01_CP3_report.pdf`. So that 劉順松 can run #181 without the
    workstation, the PO gives him a copy of the demo database (simulated visits only; not committed).
  - 12/16: demo video (#152) done. The 5-minute version is on YouTube, unlisted (https://youtu.be/3dpFVylpZUc, 4:19);
    the 1–3 minute backup for the booth is an mp4 that is played offline. All three other members watched it (LINE).
    Both acceptance boxes were ticked and #152 was closed as completed.
  - The poster for the Final Presentation is printed (due 12/17).
  - The CP3 page lists three outcomes per student: one more merged PR with substantive code since CP2, one PR with a
    full revision cycle, and code steward at least twice, recorded in this file. On 12/16: 吳普軒 and 林均澔 meet
    all three (steward W8 and W14; W10 and W13). 張棨翔 meets the first two; the second steward week (W15) counts
    once this entry is merged (W11 is already recorded). 劉順松 was steward in W9 and W12; the code PR and the
    revision cycle both depend on #181.
  - Reviews, issue comments and board changes were posted by Claude Code under 張棨翔's account on 張棨翔's explicit
    instruction (`AI_USAGE_GUIDELINES.md` v0.3). 張棨翔 pressed every merge and is accountable for them.
  - 12/16, evening: #175 (#174) and #176 (#143, #34), approved by 林均澔, were merged (`ce46752`, `5063e0a`);
    #174, #143 and #34 closed.
  - 12/17: 林均澔's second review approved #181 after the three fixes; #181 merged (`d109c0f`) and #41 closed. 張棨翔 re-ran its tests (2 passed) before the merge. 張棨翔 reviewed
    and approved 林均澔's #185 (report appendix: all 34 links exist on `main`; `424387e`) and #186 (PDF build: run on
    the workstation with sections 01, 02 and 05, 11 pages, 156 links; `1a1bc7d`), and 吳普軒's #187 (README shows a
    GIF linked to the demo video; `ed7961a`). For #187 the members in the video agreed to an unlisted link in the
    public repository, the same link the appendix and the submission use.
  - 12/17: 劉順松 approved #183 after his change request (visitor roles, when the physician sees the report) was
    addressed. 張棨翔 approved #182 after re-running #181 on a copy of the demo database: 劉順松's numbers for
    `TODO(#41)` were reproduced exactly; one sentence on the BP-site checklist was corrected before the merge.
  - 12/17: #188 opened for 林均澔: the Design section still said #27 was open and the BP site was a known gap.
    On 12/18 #189 fixed both, added the #169 and #178 changes to 2.4 and the clinician check to two rows; 張棨翔
    checked the screen text against the code and approved.
  - 12/18: #182 (`75c65f0`), #183 (`ac15f24`) and #189 (`556b8c9`) merged; #51, #53 and #188 closed. #148 was
    closed with its two `TODO(12/21)` moved to #50.
  - 12/18: 劉順松 revised #184 (#150) after 林均澔's five review points: collaboration structure, repository
    numbers, what went well, proposals that match the demo video, and a Phase 3 collaboration list of review-led
    changes. All four members confirmed the three proposals.
  - 12/20: the demo was moved to `main` (`556b8c9`, frontend only, so it now has #171's source hints). Booth roles:
    張棨翔 restarts the demo at 9:30 and brings the laptop, tablet, power strip, phone hotspot and the offline video;
    吳普軒 brings the poster; 林均澔 guides visitors. The built-in laptop microphone is used.
- Per-student CP3 outcomes on 12/20: all four have a merged PR with substantive code since CP2 and a full revision
  cycle (張棨翔 #136, #137, #140; 吳普軒 #138; 林均澔 #171 and #183; 劉順松 #181). Steward twice: 吳普軒 W8 and W14,
  劉順松 W9 and W12, 林均澔 W10 and W13, 張棨翔 W11 and W15 (this entry).
- Open at handover: #184 (#150), waiting for 林均澔's second review.
- Consequences: every report section except Team process is on `main`. Changes were requested only for real
  problems, and each one was fixed before approval.
- Recorded by: 張棨翔, with Claude Code drafting

## 2026-12-14 — Clinician check: a nurse confirmed the TTAS rules, the hint words and the answer keys (#143, #34, #89)
- Status: proposed; the PO confirms in the PR
- Context: the 2026-11-24 TTAS decision required a clinician to check the rules. The #89 word list and the
  scenarios were marked 待確認 or DRAFT. The three sheets were given to one nurse together (#143).
- Result (one nurse, 2026-12-14, role only; `docs/cp3/evidence/clinician-check-2026-12-14/`):
  - TTAS: all 61 criteria and the 4 synonym lists ✓. The thresholds match the official table. "Reference only, never
    selected, hidden while inputs are drafts" was judged clinically acceptable.
  - STT: all 27 hint words ✓, none to remove. Not correcting automatically was judged safe. 瘻管 is the standard
    spelling.
  - Scenarios: every answer-key row for S01, S03 and S04 ✓.
- What it settles:
  - The scoring of the user tests and the paper baseline stands. In S03 the onset is 今天, so the AI's 昨天 was
    wrong.
  - The BP site is always recorded when one arm has a fistula ("病人安全與醫院評鑑稽核重點"). This confirms the
    missing BP site as the most important open finding (`docs/cp3/USER_TESTS_U01-U04.md` §4).
- Suggestions already in place: a denied complaint does not match (#141, PR #157); with several complaints the most
  severe level wins (`ttas.py`, `reference()`); 「會喘」 already matches 喘.
- Suggestions not done before the 12/20 freeze (Week 15 merges only bug fixes and demo needs); listed as next
  steps in the report:
  - more complaint words, e.g. 呼吸費力, 有痰, 心口痛, 胸口緊緊的, 壓迫感, 寒顫, 燒不退;
  - more hint words: 心悸, 血便／黑便, 意識不清, 嗜睡, 畏寒. These need the 36-clip benchmark re-run, to check that
    they insert no terms;
  - allergy history and pain score (NRS 0–10) fields, shown as warnings;
  - a 「瘻管？」 suggestion next to the heard word, never a replacement (judged very helpful);
  - marking what a family member reported (家屬代訴).
- Done in Week 15 (PO decision, 2026-12-14): the checklist question 「兩隻手都可以量血壓嗎？」 now needs the BP site as
  well (#177, PR #178), as a safety bug fix. The AI prompt is unchanged, so the nurse still enters the site.
- Consequences: the "not checked by a clinician" limit no longer applies to the TTAS rules, the hint words, or the
  answer keys of S01, S03 and S04. It still applies to the other eight scenarios and to the assistant's question
  and answer split of the transcripts. This is one nurse's view.
- Decided by: 張棨翔 (PO), drafted with Claude Code

## 2026-12-14 — Speaker roles on for the demo and the 12/21 booth (#102)
- Status: accepted (PO 張棨翔, 2026-12-14)
- Context: the 2026-12-13 entry built speaker roles behind `SPEAKER_ROLES`, off by default, and turned them on for
  the demo "only if it works on the workstation by 12/18". The demo has run with them on since 12/13, including
  after the 12/13 redeploy from `main`. A 1-device smoke test there had no failures.
- Decision: keep `SPEAKER_ROLES=on` in the demo environment for the 12/21 booth and the demo video (#152). The code
  default stays off, so a fresh clone behaves as before.
- Consequences:
  - About 1.3 s more per clip (#100). The booth still limits recording to 3 devices at once.
  - The report says speaker roles are on in the demo. The Design section's "we keep the switch off" sentence (2.4)
    needs updating by its owner.
  - If labels go wrong at the booth, the nurse corrects them from the list. Turning the switch off needs only an
    env change and an api restart.
- Decided by: 張棨翔 (PO), drafted with Claude Code

## 2026-12-13 — Week 14 → 15 handover: 吳普軒 to 張棨翔
- Status: accepted. 張棨翔 approved #170 on 2026-12-14. The 15-minute checklist walkthrough (PR template, CI
  green, `DECISIONS.md`, no real data or keys) was done with 吳普軒 in Week 15 (Week 15 record above).
- Context: Week 15 (Dec 14 – 20) is the Buffer sprint (`docs/ROADMAP.md`): feature freeze, poster printed Dec 17,
  `main` frozen Dec 20. From Week 15 only bug fixes and changes the demo needs are merged (`README.md`).
- Open PRs at handover, both by 吳普軒, each waiting for 張棨翔's review:
  - #166 (#149, CP3 Design section): 張棨翔 requested changes on 12/13; all seven points were addressed the same
    day.
  - #169 (#167, the record button says why it cannot start before consent): a user-test fix, so it fits the
    Week 15 rule.
- Risks and dates for Week 15:
  - The PO decides on 12/18 whether speaker roles (#102) are on for the demo; the switch is off by default.
  - The poster (#147) is done; the team confirms names and numbers on 12/16 and it is printed on 12/17. Its QR code
    holds the demo URL, so the PDF is kept out of the repo.
  - 張棨翔 is the author of most open work. The steward cannot be the only approver of an own PR, so 吳普軒,
    劉順松 or 林均澔 reviews 張棨翔's PRs this week.
  - Nothing is known to be broken on `main`; CI was green before each merge on 12/13.
- Next: Week 16 (Dec 21 – 27, the presentation week) is 吳普軒 again; 張棨翔 hands over by PR on 12/20 or 12/21.
- Decided by: the rotation in `README.md`; recorded by 吳普軒, with Claude Code drafting

## 2026-12-06 — Week 13 steward (林均澔): no pull requests that week
- Status: recorded late (2026-12-14)
- Context: 林均澔 was the code steward for Week 13 (Nov 30 – Dec 6) under the confirmed rotation, the week after
  CP2 was resubmitted.
- What happened: no pull requests were opened or merged and no commits were pushed to any branch that week
  (checked on GitHub; #132 was the last merge before it, on Nov 29). There was nothing to review or approve.
- Handover: neither the Week 12 → 13 nor the Week 13 → 14 handover was recorded at the time.
- Consequences: no steward approvals in Week 13. 林均澔's CP3 code work is #171 (C5, #24).
- Recorded by: 林均澔

## 2026-12-13 — No automatic STT correction; 瘻管 stays a known limitation the nurse corrects (#89)
- Status: accepted (PO 張棨翔, 2026-12-13, PR #156)
- Context: the 2026-12-10 vocabulary hint fixed 盤尼西林 and 胸悶 but not 瘻管 (still 卵管, 螺管, 樓管); the 12/13 demo
  heard 攏管 and 瀧管. PR #156 first added a post-correction dictionary: after Whisper, a misheard word was replaced
  with 瘻管 when 洗腎 or 透析 came just before it. On the 144 saved transcripts of the 12/10 benchmark it fixed 8 and
  changed 0 wrongly (`docs/cp3/evidence/stt-corrections-2026-12-13/`).
- Review (吳普軒): the rule inserted a medical word nobody said, which #89 forbids:
  「病史有洗腎、卵管結紮」 → 「洗腎、瘻管結紮」; 「我爸在洗腎，樓管理員發現他昏倒」 → 「瘻管理員」; 「洗腎的樓管說他沒來」 →
  「瘻管說」. Beyond the rule: a list of corrections can never be complete; an obvious misspelling (樓管) is easy for
  the nurse to spot, while a wrong correction (瘻管結紮) looks like a real term and is harder to catch; and rewriting
  the transcript changes the source sentence the nurse checks drafts against.
- Decision: no automatic correction. The code was removed from PR #156 before merging (it is in commit `dd511ad`
  for reference). The vocabulary hint (#144) stays: it only changes what Whisper hears, and inserted no term in the
  tests.
- Rejected: narrowing the rule (no 「、」「，」 in the gap, exclude 樓管理, keep the original text), because the next
  counter-example would need another patch; keeping it as it was.
- Consequences: 瘻管 is still misheard (樓管, 毆管) and is a known limitation; the nurse corrects it against the
  source sentence, as both user tests did. A later option, not planned: keep the heard word and show 「瘻管？」 next to
  it for the nurse to accept, without replacing it.
- Decided by: 張棨翔 (PO), after review by 吳普軒; drafted with Claude Code

## 2026-12-13 — Second devices reach the demo over HTTPS through a Cloudflare Tunnel (#4)
- Status: accepted (PO 張棨翔)
- Context: browsers allow the microphone only on HTTPS or localhost. On 2026-11-24 #4 was deferred and the demo
  used `localhost` through VS Code port forwarding, so every device needed SSH access to the workstation. At the
  12/21 booth, two people use the system together, and visitors try it (#153). The PO set up a Cloudflare Tunnel
  from the workstation to the dev server, on a domain the PO controls.
- Decision: the web dev server accepts extra host names from `ALLOWED_HOSTS` (comma-separated; empty means
  localhost only, as before). The tunnel's host name goes only in the demo's env file, not in the repository.
  Vite's host check stays on for every other name.
- Consequences: any device with a browser can use the microphone at the HTTPS address, without SSH. Anyone with
  the address can also open the demo, and there is no login. The data is simulated only. Turn the route off
  outside the 12/18 test and the 12/21 booth. Recording on at most 3 devices at once still holds (#100).
  Supersedes the 2026-11-24 "localhost only" deferral of #4.

## 2026-12-13 — Speaker roles behind a switch, off by default; only measured models label (#102)
- Status: accepted (PO 張棨翔)
- Context: U02 asked to tell the speakers apart (2026-11-23 decision: the AI labels lines from content, the nurse
  corrects). Labels also let the model tell a patient's home reading from the nurse's measurement. Built on
  2026-12-13, a week before the Final Presentation, so it must not put the demo at risk.
- Decision: `SPEAKER_ROLES` (api), **off by default**: off keeps one transcript line per recording, speaker from the
  device. On: one line per Whisper segment; the llm service labels each line nurse, patient, family or unknown with
  its own prompt (`speakers-v2`, v5 untouched); a reply of three characters or fewer is unknown in code; the nurse
  picks a line's speaker from a list (audited, never relabelled by the AI; one re-draft once the nurse pauses
  3 s); the model reads a labelled transcript. Only models in `SPEAKER_MODELS` (default `gemma4:e4b`) may label; others are refused and lines stay
  unknown.
- Evidence (`docs/cp3/evidence/speakers-2026-12-13/`, 47 scripted lines): v1 on gemma4:e4b 43 correct, 4 wrong;
  v2 41 correct, 1 wrong, 5 unknown. gemma3:1b: 7 wrong, one a home temperature labelled as the nurse's.
  Live test on the demo (12/13, SIM-000039, 6 recorded lines): 4 right; a nurse's question and a short patient
  reply were wrong. The first UI cycled the label one tap at a time and each tap waited for the session lock and
  its own re-draft, so taps queued and late replies flipped labels back. Changed to a list and a delayed shared
  re-draft. New lines show 「AI 判斷中…」 until labelled, so the nurse waits for the AI and only fixes its errors.
- Consequences: turned on for the demo only if it works on the workstation by 12/18; otherwise the report says
  "built and measured, off in the demo". Voice-based separation (#9, pyannote) is not pursued in this course:
  #9 closed as not planned on 2026-12-13, as content-based labels answer the U02 request.

## 2026-12-13 — Several devices at once: keep the STT lock and one Ollama request at a time (#100)
- Status: accepted (PO 張棨翔, 2026-12-13)
- Context: a tester outside the team asked whether several devices at once would overload the system (#101), and
  the booth will have visitors on more than one device. `eval/multi_device_load.py` sent recordings from 1 to 4 devices at
  the same moment to the workstation demo (`docs/cp3/evidence/load-test-2026-12-13/`, 300 recordings, none
  failed).
- Decision: no code change. Keep Whisper's `INFERENCE_LOCK` and Ollama's default of one request at a time. On the
  GPU a clip takes about 0.3 s in STT, so with 4 devices the last transcript arrives within 2 s. The draft p95 is
  7.6 s with 3 devices and about 10 s with 4 (10.2, 15.0 and 10.2 s in three runs). Four parallel Ollama requests made the p95 worse (18 s with 4
  devices), not better. At the booth, the GPU check in #153 must pass before opening: if Whisper has fallen back to
  the CPU, the transcript p95 with 4 devices is 24 s.
- Consequences: let at most 3 devices record at once at the booth. Speaker roles add about 1.3 s per clip (draft
  p95 with 4 devices: 8.3 s off, about 10 s on), which informs the 12/18 decision on `SPEAKER_ROLES`. Whisper stays
  on the CPU until the stt container restarts. Retrying the GPU, or showing the device in `/health`, would be a
  separate ticket.

## 2026-12-13 — TTAS reference: denied complaints do not match; the audit keeps what the level rested on (#141, #142)
- Status: proposed; the PO confirms in the PR
- Context: follow-ups from the #140 review of the 2026-11-24 decision. Substring matching let 「發燒，沒有喘」 match
  呼吸短促 as well; the decision also asks the audit to keep the table version, the input sources and the rule code.
- Decision: a complaint word does not count when a denial (沒有, 沒, 無, 不, 否認, 未) comes just before it in the
  same clause, with only other complaint words, list joiners (、或和及) or fillers (有, 再, 會…) between, so
  「否認胸痛、發燒」 denies both and 「沒有發燒很喘」 still matches 喘. One plain mention is enough to match.
  `level_entered` now also stores the reference status, table version (108.6.11), complaint and rule codes, and the
  value and status (AI 草稿 or 護理師已確認) of the three inputs. The reference response carries the table version.
- Consequences: a fixed word list, not language understanding: a denial phrased another way (「喘的情形已經改善」)
  still matches, and the nurse decides. The rule is added to `docs/cp3/TTAS_RULE_CHECK.md` for the clinician's check
  (#143).
- Decided by: 張棨翔 (PO), drafted with Claude Code

## 2026-12-13 — Danger-sign flags not built; #18 closed with its safety tests done
- Status: accepted (PO 張棨翔)
- Context: #18 asked for danger-sign flags shown as suggestions, with thresholds from a nurse, plus tests that the
  AI never outputs a triage level. The tests and the suggestion styling were done (2026-11-24), but no nurse gave
  thresholds, so the backend never sends a flag; only the mock data has them.
- Decision: close #18 without flags rather than invent thresholds a week before the Final Presentation. The TTAS
  reference level (#115) already shows what SpO₂ and temperature mean, from the official table.
- Consequences: the report lists flags as not built (`docs/cp3/report/01-technical.md` §1.1). The flag display stays
  in the UI, unused.
- Decided by: 張棨翔 (PO)

## 2026-12-10 — Long recordings go to STT in parts, cut at pauses (#112)
- Status: accepted (PO 張棨翔); implemented in the #112 PR
- Context: the design so far transcribed the whole clip after the nurse pressed stop, for a thin, reliable path
  (`docs/cp2/DESIGN_RATIONALE.md`). In the U01–U04 runs participants hesitated while waiting for the draft. On the
  GPU the wait after stop is now a few seconds, so the gain is drafts that appear while the nurse is still talking.
- Decision: while recording, the web app cuts the clip at the first pause (volume low for 0.4 s) after 12 s, and at
  25 s at the latest, then starts the next clip on the same microphone. Each part is a complete MediaRecorder file;
  during an open recording a part is sent without its own start/stop, so other screens' recording light does not
  blink. The api already transcribes each clip, places it after the earlier audio, re-drafts, and never overwrites a
  field the nurse edited or confirmed.
- Consequences: a word can still be split if someone talks for 25 s without a pause; more STT and LLM calls per
  session (fine on the GPU, slower on a laptop CPU). Without Web Audio there is no pause detection, so only the 25 s
  limit cuts. Supersedes "whole clip after stop" for long recordings; a short recording is still one clip.
- Decided by: 張棨翔 (PO)

## 2026-12-10 — Week 14 steward (吳普軒): record of the week
- Status: completed 2026-12-13 (handover entry above)
- Context: 吳普軒 is the code steward for Week 14 (Dec 7 – 13). The course page shows CP3 due 2026-12-14. 吳普軒
  heard in class that it moves to 12/20; the class date is not recorded and 張棨翔 did not hear it, so the plan
  keeps 12/14 until E3 or the course page changes (agreed in the #139 review). The CP3 rubric and submission template
  are still to be announced.
- What happened:
  - #133 (#19, implausible vital signs dropped from AI drafts, 張棨翔) approved and merged 2026-12-10 (`f0866e5`). The
    review names the checks (42 llm tests passed on the PR branch, `PLAUSIBLE` keys match `VITAL_LABELS`, spot checks
    of `vital_number`) and raised one concern: spoken shorthand such as 一百五 is read as 105. Opened as #135 before
    the merge.
  - #134 (CP3 before-test form, 張棨翔) approved and merged 2026-12-10 (`929bb4d`). The review checked the 16-field
    answer key against the S01 reference answer and asked how the completeness comparison will match the tool runs
    (draft fields vs final record).
  - All reviews and merges this week were run by Claude Code under 吳普軒's account on 吳普軒's explicit instruction
    (`AI_USAGE_GUIDELINES.md` v0.3); 吳普軒 is accountable for them.
  - 吳普軒's own PR #138 (#113) is open; the steward cannot be the only approver of an own PR, so another member reviews it.
  - "Request changes" reviews on three 張棨翔 PRs, each for a real problem:
    - #136: 「血氧百分之九十七」 was read as 100.
    - #137: the before and after field lists differed, and the blood-pressure arm is a safety field.
    - #140: a TTAS level was shown from unconfirmed AI drafts, and level 1–2 criteria were hidden.
    Follow-ups #141 (negation), #142 (audit details) and #143 (table version, clinical check) were opened before the
    review. All three PRs were fixed with tests, then approved and merged on 2026-12-10: #136 (`1d51d01`), #137
    (`cc156fd`) and #140 (`c4a7653`). Each approval names what was checked and asks one question.
  - #144 (#89, Whisper vocabulary hint, 張棨翔) approved and merged 2026-12-10 (`00b5cc3`). Checked: 9 stt tests and
    ruff passed; the hint can be turned off. Asked who confirms the 待確認 term list with a clinician.
- Dec 11 – 13:
  - 吳普軒's #138 (#113) and #139 (this record) were approved by 張棨翔 after changes requested, and merged on 12/10.
  - #145 (#112, recording in parts) approved; 張棨翔 merged it on 12/13.
  - #146 (#143, TTAS version and clinician sheet) approved and merged 12/10.
  - #154 (#148, Technical section) approved; 張棨翔 merged it on 12/13.
  - #156 (#89, 瘻管): the review found the post-correction inserting 瘻管 where nobody said it; the code was removed
    and the PR merged as "not adopted" (entry above, 2026-12-13).
  - Approved and merged on 12/13 after merging `main` into each branch and a green CI: #155, #157, #158, #159,
    #160, #161, #164, then #162, #165, #168. Only `DECISIONS.md` conflicted, except #155 (`.env.example` and
    `services/llm/app/main.py`, both sides kept, llm and api tests passed before the push).
  - #163 (#24) was closed by PO decision; 林均澔 opens their own PR, with the branch kept for reference.
  - 吳普軒 finished the poster (#147) and opened #166 (#149) and #169 (#167).
- Open at handover: #166, #169 (handover entry above).
- Consequences: 張棨翔 has completed a CP3 revision cycle (changes requested → updated → approved), on #136, #137 and
  #140. Reviewers still request changes only for real problems, never to meet the count.
- Recorded by: 吳普軒, with Claude Code drafting

## 2026-12-10 — Section confirm for AI drafts; safety fields stay one by one (#113)
- Status: accepted (PO 張棨翔 in the #138 review, with TOCC 有／無 added as safety fields)
- Context: U04 (physician, 2026-11-24) asked to confirm AI drafts a block at a time instead of field by field; the
  11/24 run took about 55 s to confirm 19 fields one by one. In the 11/23 run the nurse confirmed a wrong systolic BP
  (2) before correcting it (#19), so a faster confirm must not make a wrong number easier to pass.
- Decision: each report section gets 「確認本區 AI 草稿（N 項）」. It confirms that section's AI drafts with one
  request per field, so the audit log keeps one record per field. Safety fields are never included: the vital signs,
  血壓量測部位, 量測禁忌, the 禁止治療 wristband and the four TOCC 有／無 answers (發燒咳嗽感冒, 旅遊, 接觸, 群聚). The
  nurse confirms them one by one, and the section shows that reminder. TOCC 職業 and the detail fields can still be
  confirmed with the section button. That covers every field in 量測禁忌與生命徵象, so that section has no section button.
- Why 血壓量測部位 is a safety field: it goes with 量測禁忌 (BP must not be taken on a fistula arm). It was missing
  from the final record in both S03 tool runs (`docs/cp3/TOOL_RUNS_FINAL_RECORD.md`, #137).
- Why TOCC 有／無 are safety fields: a wrong TOCC value is a safety finding (`docs/cp2/USER_TEST_PROTOCOL.md`), and a
  missing travel history must not become 「無」 (`docs/cp2/DESIGN_RATIONALE.md`). Added by the PO in the #138 review.
- Rejected: including every field (repeats the #19 risk); treating 血壓量測部位 as an ordinary field (first version
  of #138); confirming TOCC 有／無 with the section button (second version of #138).
- Consequences: the per-field 確認 button stays. Saving is still blocked while any AI draft remains, safety fields
  included.
- Decided by: 吳普軒 (frontend lead), confirmed by 張棨翔 (PO) in the #138 review

## 2026-12-10 — Whisper medical vocabulary hint on by default (#89)
- Status: accepted
- Context: STT misheard rare medical words in tests and user runs: 胸悶 as 熊悶/兇悶/兄們, 瘻管 as 樓管/毆管,
  盤尼西林 as 潘尼西林. A misheard chief complaint also stops the TTAS reference lookup (#115). #89 allows the hint
  only if medical words improve and no medical term is inserted where it was not said.
- Decision: pass `services/stt/app/hotwords.txt` (27 terms, all marked 待確認 until a nurse or doctor checks them)
  to faster-whisper as `hotwords`, on by default (`WHISPER_HOTWORDS=on`; `off` disables it).
- Evidence (`docs/cp3/evidence/stt-hotwords-2026-12-10/`, 36 clips, workstation GPU): medical-term CER medium 0.087 →
  0.049 (5 clips better, none worse), small 0.165 → 0.068; inserted terms 0 with and without the hint. 盤尼西林 and
  胸悶 fixed; 瘻管 not fixed.
- Consequences: 瘻管 needs the post-correction dictionary also listed in #89 (still open). The term list needs
  林均澔's review and a clinician's check; one speaker and 18 sentences are a small test.
- Decided by: 張棨翔 (PO)

## 2026-11-29 — CP2 final record: the walking skeleton's slice was documents; correct and resubmit
- Status: accepted (PO 張棨翔; reviewed in the `docs/cp2-final-corrections` PR)
- Context: CP2 was uploaded to E3 on 2026-11-28 by 吳普軒 (#49) from `849944c`. That version disagreed with itself.
  The report §9 and the worksheet checklist said every walking-skeleton item was done, but Part 2 still said the
  slice "needs to be selected", the Part 3b "Explained by" column was empty, and the status files said the package
  was not ready.
- Decision: record what happened instead of either claim. The session was held with all four on 2026-11-26
  (21:30–23:12); Parts 1, 2 and 5 were done; in Part 3 each member built and connected one piece, but the slice was
  the CP2 record (#120, #125), not a new product feature. The non-author explainers given at the meeting are added to
  Part 3b; in the Part 2 trace 張棨翔 explained the frontend box and its author, 吳普軒, corrected parts of it.
  Earlier notes and ticks are kept, with dated
  corrections next to them. The corrected package is uploaded again before the deadline.
- Rejected: building a code slice on 2026-11-29 and recording it as the 11/26 session (that would misstate the
  date); leaving the 11/28 upload unchanged (the report contradicted the worksheet).
- Consequences: #131 stays open for the product-feature slice, which belongs in Phase 3. The "Future merge-day plan"
  heading below still says "not executed"; it was written before the 11/26 meeting, and the outcome under it records
  what happened.
- Decided by: 張棨翔 (PO), with Claude Code drafting; 吳普軒 informed of the resubmission.

## 2026-11-28 — CP2 team requirements recorded as completed at the 2026-11-26 meeting
- Status: participant report confirmed by 吳普軒; repository review does not independently verify every session event
- Context: `_package.py` still listed the walking skeleton, merge day and the fresh-clone test as unfinished, because
  `SUBMISSION_STATUS.json` had not been updated after the meeting.
- Decision: record all three as completed at the four-person meeting on 2026-11-26, 21:30–23:12 (+08:00), and tick
  the worksheet checklists. This supersedes the "remains required" note in the #120 entry below. GitHub agrees on
  the merge-day cutoff: no PR was left open at 23:12 (#125 merged 23:06).
- Consequences: retain the meeting report with its source. PR130 still asks for the actual new technical slice, merged code PR and Part 3b explanation mapping; those artifact details remain unverified. Keep `ready_for_final_submission` false while this evidence gap or the final ZIP/team-review/upload actions remain pending. Do not pre-certify E3 upload to make `--strict` pass.
- Decided by: the team at the meeting; recorded by 吳普軒

## 2026-11-26 - CP2 file organization confirmed by 劉順松
- Status: confirmed by 劉順松 in the current Codex conversation (2026-11-26).
- Context: the 2026-11-24 One README proposal still needed another member's confirmation after #103.
- Decision: root README.md is the single startup guide; course deliverables stay under docs/cp2/.
- Consequences: repository code is reviewed on GitHub; the submission index points to the actual deliverables. This confirmation does not certify unfinished joint activities or clinical correctness.
- Decided by: 劉順松; recorded with Codex assistance at his explicit request.

## 2026-11-26 - Week 9 steward (劉順松): retrospective record for Nov 2-8
- Status: historical record completed from available evidence on 2026-11-26; execution of the Week 9 steward duties remains unverified. This is a late entry, not an activity backdated to Week 9.
- Context: 劉順松 was the scheduled Week 9 steward (2026-11-02 through 2026-11-08, Asia/Taipei), per the rotation in README.md. #106 asks for what actually happened, including any missed or undocumented duties.
- What happened (verified implementation):
  - On Nov 4 at 14:16:47 +08:00, commit `4ce7382a71d0393e3a70d5358a701fdccd77d454` implemented the persistent CP2 candidate and reproducible local evaluation. The same-day prompt log records work on persistence/shared handoff, local STT/LLM adapters, tests, evaluation and documentation, assisted by Codex.
  - [PR #73](https://github.com/hwupu/115A-535527-AIDLC-Final/pull/73) was opened on Nov 4 at 14:18:07 +08:00. It merged on Nov 19 at 15:21:57 +08:00, outside Week 9. Opening one's implementation PR is not a steward approval of another member's work.
- Steward review and handover evidence:
  - The Nov 26 audit of 40 repository PRs through baseline `924d688` found no formal review submitted by `414551016` during Week 9 (UTC interval Nov 1 16:00 inclusive to Nov 8 16:00 exclusive).
  - The original Nov 4 prompt log explicitly says "No code-steward approval performed." No dated Week 9 handover or contemporaneous steward execution record is supplied by the evidence used here.
  - This does not prove that no undocumented activity occurred. We do not record an undocumented review, approval, handover or complete steward term as if verified.
- Decision: record the actual implementation contribution separately; claim no verified Week 9 steward approvals or completed handover. Later Week 12 steward reviews and merges retain their actual dates and do not retrospectively complete Week 9.
- Consequences: the missing historical entry is supplied, while individual course-credit eligibility remains for the instructor to assess. Any alternative arrangement requires the team/instructor's decision; #106 is not closed by this entry.
- Evidence: [Nov 4 AI work log](prompt-log/2026-11-04-414551016-cp2.md); [repository review audit](docs/cp2/evidence/closeout-2026-11-26/repository-review-audit.json); commit and PR links above. These are existing records, not a new execution of the old week's work.
- Recorded for: 劉順松 / 414551016 / Group1, with Codex assistance at his explicit request on 2026-11-26. No independent student authorship is implied.

## 2026-11-26 — CP2 interim record #120; walking-skeleton technical slice remains required
- Status: approved as an interim record by the Week 12 steward, 劉順松, in the #120 review (merged 2026-11-26,
  `924d688`); confirmation by the rest of the team and instructor acceptance not recorded
- Context: the prototype already runs end to end (Route 2), and the slices the worksheet offers are already merged:
  nothing on the path is faked, the second user (physician) works, and the AI failure state is #80.
- Decision: #120 records documentary contributions only. 張棨翔 clarified in the #126 comment that #120 is not the walking-skeleton technical slice; a thin code slice must still be built together. The original documentary-substitution proposal is not recorded as accepted. Worksheet: `docs/cp2/WALKING_SKELETON.md`.
- Consequences: the PR is documents only. 劉順松's 2026-11-26 Codex-assisted review accepts merging it as an interim record only; it does not establish a joint technical slice or four-person attendance. Instructor acceptance of a documentary substitute is not recorded. Remaining requirements are tracked in #106.
- Decided by: proposed by 吳普軒; approved in review by 劉順松 (Week 12 steward); team confirmation pending

## 2026-11-01 — Week 8 steward (吳普軒): two approvals, handover not recorded
- Status: recorded late (2026-11-26); facts checked on GitHub, to be confirmed by 吳普軒
- Context: 吳普軒 was the code steward for Week 8 (Oct 26 – Nov 1), the setup sprint (Sprint 0).
- What happened: approved and merged two PRs by 張棨翔, each with a written review of a local test run: #67 (uv
  projects; `uv sync --locked`, ruff and pytest passed for the three services) and #68 (api healthcheck; `/api/health`
  went from four 502s to none at demo start). 吳普軒's own setup PRs (#54, #55, #56, #66) were reviewed and merged
  by 張棨翔.
- Consequences: no handover to the Week 9 steward (劉順松) was recorded at the time, and the "Current code steward"
  line was not updated.
- Recorded by: 吳普軒

## 2026-11-15 — Week 10 steward (林均澔): no pull requests that week
- Status: recorded late (2026-11-24)
- Context: 林均澔 was the code steward for Week 10 (Nov 9–15) under the confirmed rotation.
- What happened: no pull requests were opened or merged and nothing was committed to main that week (checked
  on GitHub); the team had not started implementation yet, so there was nothing to review or approve.
- Consequences: no steward approvals in Week 10. 林均澔's review work is in later PRs (#74, #75, #90, #91, #94).
- Recorded by: 林均澔

## 2026-11-24 — TTAS reference level filled in by a rule table, never by the LLM; the nurse decides
- Status: accepted (PO direction 2026-11-24; approved in the #116 review by 吳普軒 and 劉順松, 2026-11-25)
- Context: outside-team participant U04 (physician, #101) suggested filling in the triage level from the chief
  complaint by the TTAS criteria (急診五級檢傷分類基準), since in practice choosing the complaint mostly sets the
  level. The project rule so far: the nurse decides 檢傷級數 and the AI never does. TTAS is not one level per
  complaint: the adult non-trauma table has about 127 standard complaints and 1,400 criteria, and the level depends
  on modifiers such as SpO2, blood pressure, heart rate, temperature, consciousness and pain (for example 呼吸短促
  is level 1 at SpO2 < 90 %, 2 at < 92 %, 3 at 92–94 %, 4 without distress).
- Decision: the LLM keeps drafting the chief complaint and vitals only; it never outputs a level (v5 schema
  unchanged). A program looks up a TTAS rule table: chief complaint → standard complaint (synonym table), then
  the vitals already in the report → the matching criterion and level. The screen shows it as 「TTAS 參考級數（程式
  依主訴與生命徵象對照）」 with the matched criterion; the nurse still selects and confirms 檢傷級數. If the complaint
  cannot be matched, or a criterion needs information the report lacks (consciousness, pain, PEFR), it says so
  instead of guessing. The audit log keeps the reference level and the nurse's level.
- Consequences: the rule becomes "the AI never decides 檢傷級數; the system may show a TTAS reference level from a
  rule table, and the nurse decides". `CLAUDE.md`, `PROMPT_CARD.md`, the printout footer, the scenario answer keys
  and the "no triage level from the AI" tests are updated with the implementation, and the LLM tests stay as they
  are. The first version covers the complaints in S01, S03 and S04 and the vitals-based criteria; the rest of the
  table follows. The TTAS PDFs stay out of the repository until their licence is checked; the repository holds only
  the structured rows used. CP3 can report how often the nurse's level matches the reference level.
- Decided by: 張棨翔 (PO); confirmed by 吳普軒 and 劉順松
- Conditional support from 劉順松, explicitly confirmed 2026-11-24: simulation/demo only; source and version traceable; inputs and rules checked by a clinically qualified reviewer; no automatic final-level selection. This is not clinical validation or permission for patient care.
- Implementation acceptance gates for #115: identify the exact official table/revision and rule IDs with provenance/licensing; do not mix outdated and revised rows. Official reference index: https://dep.mohw.gov.tw/doma/lp-5037-106-1-20.html (includes the 108.6.11 adult non-trauma amendment). No clinical thresholds in this proposal are certified by this review.
- Use nurse-verified inputs for a reference calculation, or explicitly withhold a reference when required inputs are missing/unverified; do not silently turn an AI draft error into a level. Missing modifiers, conflicting/multiple matches and out-of-scope complaints must be visible, not treated as normal/default low acuity.
- Keep the reference result separate from the nurse's final selection, with no auto-confirmation. Record the table version, input provenance, matched rule and final human choice in audit; invalidate stale references after input edits. Test absent data, boundary values, conflicting matches and stale inputs using nurse-checked cases before enabling the feature.
- Other members must review these conditions; the proposal stays proposed until team confirmation. Clinical sign-off and #115 implementation are separate from this document review.

## 2026-11-24 — Exports stay copy text, print and JSON; no HIS integration
- Status: accepted
- Context: three of four outside-team participants (U01, U03, U04; #101) said getting the report into the HIS
  matters more than printing. The scope excludes writing to a real HIS, and the project uses simulated data only.
- Decision: keep the three exports (copy text, the ED-style printout from #99, JSON download). No HIS-specific
  export for now.
- Consequences: re-typing into the HIS remains, and the evaluation and final report name it as the main gap for
  real use.
- Decided by: 張棨翔 (PO)

## 2026-11-24 — No RAG for extraction (B5, #15)
- Status: accepted
- Context: spike B5 asked whether extraction needs retrieval-augmented generation. The model only copies and
  normalises what the transcript says; every field must quote the transcript, and anything else is rejected.
- Decision: no RAG. The prompt (v5), the JSON Schema and the code guards stay the only inputs and checks. The TTAS
  reference level (#115) is a rule-table lookup in code, not retrieval for the model.
- Consequences: no vector store or document index to build or evaluate. Revisit only if a later feature needs the
  model to use outside knowledge, which the current safety rules do not allow.
- Decided by: 張棨翔 (PO)

## 2026-11-24 — Patient questions: answers saved with their question in the frontend; questions read aloud (#86, #109)
- Status: accepted (proposed by 吳普軒, frontend area lead, in #109; confirmed by PO 張棨翔 on 2026-11-25 after testing
  it on the workstation demo)
- Context: #86 asked to save each answer together with its question so a short answer like 「沒有」 maps to the right
  field, either through a new `question` field on the input API or by the frontend. The same issue put reading
  questions aloud out of scope (PO, 2026-11-22). We wanted a working demo before changing the API.
- Decision: the frontend writes each answer as `問：<question> 答：<answer>` through the existing input API; for a
  spoken answer it sends `問：<question>` when recording starts and the transcript follows. No API change. The fixed
  questions (v1, 林均澔's draft) are also read aloud from pre-made mp3 files (macOS voice Meijia,
  `scripts/make-question-audio.sh`, Git LFS); only the fixed question text is read, never AI output.
- Rejected: adding `question` to the API now (needs backend work before the demo; can still be added later); speech
  generated in the browser at run time (not chosen: pre-made files sound the same on every device).
- Consequences: reverses the 2026-11-22 "no voice for now" scope; the pre-made voice stays in use. The prompt is
  unchanged but the transcript format is new, so it still needs a real-model check and an `eval/cases.json` case.
  Apple's voice licence should cover only personal, non-commercial use; change the voice before any other use.
- Decided by: 吳普軒 (proposal), 張棨翔 (PO, confirmed 2026-11-25)

## 2026-11-24 — Whisper on the GPU first, CPU fallback (#88)
- Status: accepted
- Context: the 2026-11-22 Whisper decision asked STT to try the GPU first (#88), because medium on the CPU makes a
  30 s turn wait about 22 s. In the outside-team runs (U01–U04) participants hesitated while waiting for the draft.
- Decision: `WHISPER_DEVICE=auto` (default) loads Whisper on CUDA in float16 and checks it by transcribing 1 s of
  silence, since missing cuBLAS/cuDNN only fails at inference; on any failure, or without a GPU, it uses the CPU in
  int8 as before. `cuda` and `cpu` can be forced. The CUDA libraries are installed only when the image is built
  through `docker-compose.gpu.yml` (`STT_GPU=1`), so Mac and Windows images are unchanged. `/transcribe` reports the
  device and compute type used.
- Measured on the workstation RTX 3090 with `eval/stt_benchmark.py` (same 18 sentences, plain and masked, as A1;
  CER with numerals scored as values): small 0.15 / 0.15, median 0.18–0.19 s, RTF 0.03; medium 0.09 / 0.07, median
  0.29–0.32 s, RTF 0.05 (plain / mask). On the CPU (A1) the same clips took 1.7 s (small) and 4.7 s (medium).
  Evidence: `docs/cp2/evidence/stt-2026-11-24-gpu/`.
- Consequences: on the GPU, medium costs about 0.1 s more per clip than small and is more accurate, so the
  workstation `.env` can use medium for every run, not only official ones. The default for laptops stays small.
  On the shared workstation another user's Ollama can fill the GPU memory; Whisper then falls back to the CPU at
  start-up. Operations note: if a long-running Ollama container logs `Failed to initialize NVML`, it has lost the
  GPU and runs on the CPU (the draft took 51 s instead of 1.2 s); restarting the container restores it.
- Decided by: 張棨翔 (PO), 2026-11-22; measured 2026-11-24

## 2026-11-24 — AI usage guidelines v0.3 approved
- Status: accepted
- Context: v0.3 (#98) rewrote three rules so they can be checked from a PR, from the Week 12 lab evidence: PRs of
  about 400 changed lines at most, an approval counts only with a written comment, and every PR fills in the
  template's "AI assistance" section (#96). It was merged as a draft pending team ratification.
- Decision: the team approves v0.3 as written. The "(proposed)" markers become "(v0.3)".
- Consequences: reviewers check these three rules on every PR from now on; the PR template already asks for them.
- Decided by: the team (recorded by 吳普軒)

## 2026-11-24 — One README, and course files kept in `docs/cp2/` (#97, #103)
- Status: confirmed by 劉順松 on 2026-11-26 after the proposal by 吳普軒 (README area lead) in #103. #103 merged on 2026-11-24; the prior author-account approval alone was not teammate confirmation. See the confirmation entry above.
- Context: Group 03 found two conflicting quick starts in the Week 12 lab (`README.md` and `README_CP2.md`, #97). The
  repository root and `docs/` also held course working notes (`CP2_WORK_LOG.md`, personal handoff files, an old
  archive), mixed in with the documentation for the code.
- Decision: `README.md` is the only run guide. Everything handed in for a checkpoint lives in `docs/cp2/` (starting
  at `docs/cp2/README.md`, with the deliverables table); the instructor's blank worksheets go in `docs/references/`.
  Scripts are named for what they do (`scripts/start.*`, `scripts/check.*`); the zip builder is `docs/cp2/_package.py`
  and packs only the deliverables plus the repository link.
- Rejected: keeping the worksheets at `docs/walking_skeleton.md` and `docs/merge_day.md` as the worksheet text says;
  `docs/cp2/README.md` points graders to the actual location. Packing the whole source tree in the zip: the code is
  graded from GitHub.
- Consequences: removed files stay in git history (`56a8b38`). The CP2 report and the zip read from `docs/cp2/`.
- Decided by: 吳普軒 (README area lead); confirmed by 劉順松 on 2026-11-26 (entry above)

## 2026-11-24 - Week 12 steward actions and future merge plan
- Status: observed repository actions plus a proposed future plan; not joint-session minutes.
- Human owner: 劉順松 (current Week 12 steward). On explicit instruction, Codex reviewed, corrected and approved/merged #96 -> #98 -> #95 -> #94, with written review records. #95 fixes cover labelled values, home vitals and invalid dates; #94 fixes clarify participant codes and unverified metadata. Integrated API/eval 26 tests and LLM 29 passed on that revision; latest premerge CI passed.
- Authorship boundary: these were AI-assisted actions under the user's account, not a claim of independent personal line-by-line review or four-member collaboration. Week 9 actions have not been supplied; no retrospective service is invented. Week 10 remains for the actual participant to confirm.
- Proposed next decision: use one reproducible quick start and a non-author fresh-copy check to address #97. Evaluate CP2 with one tool task and honest feedback, retaining formal timing comparison for CP3. Team acceptance remains pending.
- Alternative rejected in preparation: claiming current Qwen/v3 or no merged code for 劉順松/林均澔 from stale November 4/19 documents; inventing missing user metadata.

### Future merge-day plan (prepared before the session; not executed)
- Target: after the 2026-11-26 walking skeleton, before E3. Exact start and attendees unconfirmed.
- At planning baseline 48a41b8, no open PRs remained after the four merges. The closeout branch and the session's new skeleton PR must be enumerated with the live open-PR list at the call.
- Order: complete the genuine skeleton slice and review first; then reviewed independent documentation/startup work; any shared contract change before consumers. Run tests and the primary task after each merge, stop on failure. Do not add new features during merge day.
- Expected overlap: DECISIONS.md, README and CP2 report. Preserve separate dated decisions; do not overwrite teammate notes. Rotate drivers and require explanation of any AI conflict suggestion.
- Done: clean main; every open PR merged or closed with reason; a non-steward clones fresh and completes nurse confirmation -> doctor report from README only; actual outcome and reflection recorded in docs/merge_day.md.
- Outcome (2026-11-26): no single joint session. We record each member's last main feature merged into `main`:
  #80 (劉順松), #82 (林均澔), #117 (張棨翔), #123 (吳普軒); closed none. Drivers: 張棨翔, 林均澔, 吳普軒. Conflicts in
  `DECISIONS.md` (#109, #116, #119), resolved by keeping both sides. #110 (#87) and #111 (#28) were approved but merged
  into stacked branches after #109 had merged `feat/86`, so they missed `main`; #123 restored them. CI passed on every
  merge commit. #124 and #120 (the CP2 record) were then merged by 劉順松 (`0a7abf6`, `924d688`), CI green; #125
  is open. Fresh-clone test: not done yet. Details: `docs/cp2/MERGE_DAY.md`.
- Update (2026-11-26, 張棨翔): the four of us then met together for merge day; each ran the main task (nurse confirms
  → physician reads the report) from the README on our own machine, so the joint session and the fresh-clone test are done.

## 2026-11-23 — Speaker roles in the transcript: labelled by the AI from content, correctable by the nurse
- Status: accepted
- Context: an outside-team participant (U02, #101) asked for the conversation's speaker roles. Today every line
  recorded on the nurse screen is labelled 護理師; only patient-screen input is labelled 病患. Whisper does not tell
  speakers apart.
- Decision: each transcript line gets a speaker (`nurse`, `patient`, `family`, `unknown`) judged by the extraction
  model from its content and context; when unsure it says `unknown` rather than guessing. The nurse can correct it,
  and the correction is audited. Voice-based speaker separation (pyannote) is left for later (#9), after checking
  its licence, GPU needs and results on short, masked, Mandarin speech. Implementation: #102.
- Consequences: one recording becomes several transcript lines (one per Whisper segment). Speaker labels go into
  the transcript prompt v5 sees, which should help tell a patient's own reading from the nurse's measurement.
  Accuracy is measured on S01, S03 and S04 before relying on it.
- Decided by: 張棨翔 (PO)

## 2026-11-22 — The AI drafts every report field it hears (prompt v5)
- Status: accepted
- Context: prompt v3 (#73) lets the AI fill six fields; in a recorded test, vitals, date of birth, accompaniment and
  TOCC answers stayed empty, and a travel answer without the word 旅遊 was dropped by the v3 adapter.
- Decision: prompt v5 drafts every field in `contracts.py` that the transcript states, and is the default
  (`LLM_PROMPT_VERSION`, v3 and v4 stay available). Safeguards: Ollama structured output with a JSON Schema (only
  known fields, each `{value, source_span}`, so no `triage_level`); the quote must appear in the transcript; numbers
  and the date of birth are computed in code from the quote and dropped if it cannot support them; a temperature
  from a sentence about a home reading is dropped; the api's type checks and the nurse's confirmation stay.
- Measured (`docs/cp2/evidence/prompt-v5-2026-11-22/`, 12 dev cases plus S01 and a synthetic STT-style case):
  gemma4:e4b v5 10/12 whole cases on T01–T12 (v3 10/12), 36/43 fields correct, no wrong yes/no, number or date.
  gemma3:1b fills few fields (8/43) but gave no wrong typed value.
- Consequences: more fields means more to review; the extra drafts are still 「AI 草稿」 until the nurse confirms.
  T13 and T14 are development cases written while tuning v5; held-out cases and a nurse review of the answer key are
  still needed. `CLAUDE.md` and `docs/cp2/PROMPT_CARD.md` now name v5.
- Decided by: 張棨翔 (PO and LLM lead)

## 2026-11-22 — Patient screen asks one question at a time and shows the patient's own answers
- Status: accepted
- Context: 2026-10-29 the PO chose fixed guided questions on the patient screen (option B, #86) and deferred the
  read-back, scoped to repeating only the patient's own words ("Frontend choices" entry;
  `docs/frontend/PERSONAS_STORIES.md`).
- Decision: the patient screen becomes a step-by-step questionnaire: one fixed question per screen, answered by voice
  or text, skippable, with simple pre-written follow-ups and no AI choosing the next question (#86). The read-back is
  pulled forward into #86 with the same scope: the screen shows only what the patient said or typed (voice as its
  transcript), never the AI draft, danger-sign flags or a triage level. Questions are not read aloud for now; reading
  the fixed questions with Fish Speech may follow later in its own card, after checking its licence and speed and
  only for fixed text, never AI output.
- Consequences: each answer is stored with its question (e.g. "過去兩個月內，有去過國內或國外旅遊嗎？沒有") so prompt v5 can
  tell what a bare 「沒有」 answers; the frontend shows the patient's own `transcript.segment`, which the api already
  sends to the patient connection. #86 grew from S to M; the frontend lead assigns it.
- Decided by: 張棨翔 (PO)

## 2026-11-22 — Week 11 code steward handover (張棨翔 → 劉順松)
- Status: record
- What the steward did (Nov 16 – 22):
  - Approved four PRs with written reviews: #75 (吳普軒; ran the Python half of `check-cp2.sh` on the Linux
    workstation, found that `start-cp2.sh`'s `lsof` check misses root-owned listeners), #80 (劉順松; reran tests on
    the latest `main`, confirmed the new test fails on the unfixed code, agreed as backend lead), #81 and #82
    (林均澔).
  - While reviewing #81, found that the api dropped the recording because `recording.stop` arrives before the audio
    (#83); fixed in #84 (merged). While reviewing #82, found that recorded lines had no timestamps (#91).
  - PO decisions this week: extraction on Ollama with gemma3:1b by default and gemma4:e4b for official runs (#85),
    Whisper small by default and medium for official runs (A1, #90), prompt v5 for every field (#95), the patient
    screen entry above (#86).
- Open at handover (as of Nov 22): #85 was merged. #90, #91 and #95 await review; #95 replaces #92, which GitHub
  closed when #85's branch was deleted (#92 was stacked on it). #90 and #95 add entries at the top of this file, so
  whoever merges later keeps both sides. The `start-cp2.sh` port check is not fixed. #86 and #87 are assigned to
  吳普軒 but not started. #77's team session needs a slice other than #80, which is merged. Before E3
  (Nov 29): the two outside-team user sessions (0 of 2), walking skeleton and merge day, and regenerating
  `docs/cp2/Group01_CP2_Report.md`.
- Handover to 劉順松: no separate walk-through meeting; handed over through this entry and a LINE message.
- Recorded by: 張棨翔 (outgoing steward)

## 2026-11-22 — Whisper model size (A1, #6)
- Status: accepted
- Context: A1 asks for latency and CER of at least two Whisper sizes, including masked speech and medical terms.
  Measured with `eval/stt_benchmark.py`: one speaker, 18 fictional sentences, plain and masked, browser webm, the
  STT service's own settings (CPU int8). CER without punctuation and with numerals scored as values:
  tiny 0.35 / 0.31, base 0.22 / 0.20, small 0.15 / 0.13, medium 0.10 / 0.07 (plain / mask); median 0.4, 0.6, 1.7 and
  4.7 s per 6 s clip. Only medium handled the Taiwanese-accented sentence (CER 0.31; small 0.75). Every size
  misheard 瘻管 and 盤尼西林. Evidence: `docs/cp2/evidence/stt-2026-11-22/`.
- Decision: `small` stays the default (`WHISPER_MODEL`) for everyone's development and testing. Official runs on
  the workstation use `medium`, set in its own `.env`. STT should try the GPU first and fall back to the CPU when no
  GPU is available (#88). Medical vocabulary hints are tried separately, with a check for invented terms (#89).
- Consequences: on the CPU, medium makes a 30 s turn wait about 22 s, so official runs need #88 first. The lower
  masked CER is likely a practice effect (the mask round came second, one speaker); later speakers record the mask
  round first.
- Decided by: 張棨翔 (STT lead and PO)

## 2026-11-21 — Ollama as the extraction runtime (spike B2)
- Status: accepted
- Context: the CP2 model decision (entry below) needs Gemma models. On Transformers they need a Hugging Face licence
  and token on every machine and a CPU torch install; the 2026-10-27 stack entry left the runtime open (B2).
- Decision: the llm service calls Ollama (`/api/chat`, `temperature 0`, `format: json`) at `OLLAMA_URL`; the model is
  `LLM_MODEL`. torch and transformers are removed. `docker compose` runs `ollama/ollama:0.33.2` with the models in a
  volume, CPU by default, NVIDIA GPU with `docker-compose.gpu.yml`. The script path (`start-cp2.*`) needs a local
  Ollama. The llm service sends one warm-up extraction at start and reports `/ready` after it (even if it fails), and
  the web waits for that, because the first chat after Ollama loads a model took 38–89 s on the workstation.
  Thinking models (gemma4) get `think: false`, detected from Ollama's model capabilities: with thinking on, gemma4
  used the whole output budget reasoning and returned no answer, while `think: false` emptied gemma3's answers.
- Consequences: switching models is an `.env` change. The workstation's system Ollama (0.20.5) is too old for
  `gemma3:1b`, so the demo there uses the compose Ollama. Measured results: `docs/cp2/evidence/ollama-2026-11-21/`.
- Decided by: 張棨翔 (LLM lead)
## 2026-11-19 — CP2 dates from the published rubric
- Status: proposed (drafted by the AI Scrum Master; confirm in PR review)
- Context: the 2026-10-27 schedule entry records CP2 as "due Mon Nov 23 (team-confirmed)". The CP2 page published
  2026-11-19 says the Week 12 lab on Mon Nov 23 is peer review, where the prototype must be demonstrable, and the E3
  deadline is Sun Nov 29. The TA's CP2 guidance (2026-11-19) orders the team sessions: walking skeleton, then merge
  day, both before submission (worksheets in `docs/cp2/WALKING_SKELETON.md` and `docs/cp2/MERGE_DAY.md`; instructor originals in `docs/references/`).
- Decision: be demo-ready on Nov 23 and submit `Group01_CP2.zip` to E3 by Nov 29. This supersedes the CP2 date in
  "Two-week sprints and schedule". Deliverable checklist: `docs/cp2/Group01_CP2_Report.md`.
- Consequences: six extra days for the two outside-team user sessions and the per-member PR minimums.
- Decided by: (team to confirm)

## 2026-11-19 — #73 merged as the CP2 prototype base
- Status: accepted
- Decision: #73 (author 劉順松: persistent api, audit, local Whisper/Qwen adapters, prompt suite, CP2 docs) is merged
  into `main`. 吳普軒 approved it with a written review listing follow-ups (fixed in the follow-up PR).
- Context: #73 had no review before this, but its checklist marked "reviewed by another member" and "area lead
  reviewed". Checklist boxes are ticked only after the event happens.
- Process note: Claude Code ran the approve and merge commands on 吳普軒's explicit instruction, under their
  account. This departs from "AI agent as Scrum Master" (2026-10-08: the agent does not merge to `main`). The team
  should ratify or reject the amendment proposed in `AI_USAGE_GUIDELINES.md` §1.
- Consequences: the Qwen adapter is now on `main` while the model choice is still open (next entry). #74's conflict
  with #73 in `NurseSession.vue` was resolved on the #74 branch; 劉順松 then approved #74 with a written review
  (submitted by Codex on their instruction) and merged it the same day.
- Decided by: 吳普軒 (approver and merger)

## 2026-11-19 — Extraction model for CP2
- Status: accepted (PO 張棨翔: Gemma 3 1B in the #75 review on 2026-11-21; plan for Gemma-4 the same day)
- Context: CP1 and the 2026-10-27 stack entry chose Gemma-4, runtime TBD (spike B2). #73 ships a local CPU adapter for
  Qwen/Qwen2.5-0.5B-Instruct, chosen for a 4 GB-VRAM laptop. On 12 synthetic dev cases, v3 passes 8/12 whole cases.
  No Gemma-4 run exists.
- Options: (A) present Qwen 0.5B as the CP2 feasibility adapter, keep Gemma-4 as the CP3 target and rerun the same
  12 cases on it; (B) deploy Gemma-4 before Nov 23 and rerun the cases; (C) other.
- Decision: (C) `gemma3:1b` is the default (`.env.example`) for everyone's development and testing. Official runs
  (demos, evaluation sessions) use `gemma4:e4b`, set by 張棨翔 in the workstation's own `.env`. Qwen 0.5B is no
  longer used. Both run on Ollama (entry above). Prompt v3 stays the default; v4 is kept for comparison.
- Measured on the workstation, same 12 dev cases (v3 / v4): gemma3:1b 4/12 / 4/12, gemma3:4b 8/12 / 9/12,
  gemma4:e4b 10/12 / 9/12 (thinking off, about 0.2 s per case). gemma3:1b returns no fields for almost every case,
  so its AI draft is mostly empty; `gemma4:e4b` is one `.env` change away. v3's examples repeat three of the cases,
  which inflates v3 scores.
- Consequences: update `AI_USAGE_GUIDELINES.md` §1, `docs/cp2/PROMPT_CARD.md` and `docs/cp2/EVALUATION_REPORT.md`
  to match (before Nov 29).
- Decided by: 張棨翔 (PO and LLM lead)

## 2026-11-04 — CP2 local candidate (proposal, not team ratification)
- User-confirmed facts: 劉順松 (414551016) confirmed instructor topic approval and authorized local CP2 implementation. Team review precedes E3 upload, which remains the user's action.
- Implemented candidate: integrate existing frontend stack locally; persistent SQLAlchemy/Alembic API, audit and evaluation, whole-clip Whisper small CPU int8, Qwen/Qwen2.5-0.5B-Instruct CPU adapter and source-quote prompt v3. This is a reviewable implementation, not an assertion that other team members approved a new model or scope.
- Proposal for team: use the small CPU adapter for CP2 feasibility, retain manual fields and record its observed failures; alternatively deploy the planned model and rerun the same cases. Whole clips avoid invalid independent WebM fragments. Existing database decision is retained.
- Consequences: limited six-field extraction and unvalidated semantic accuracy; real external-user tests and individual PR/steward/session evidence remain outstanding. No hidden model substitution in evaluation.
- Human owner: 劉順松; led-by/team ratification: pending. See docs/cp2/Group01_CP2_Report.md and prompt-log/2026-11-04-414551016-cp2.md.
- Steward handover: README schedules Week 9 for 劉順松, but this run did not conduct a real handover. The old Current code steward line below is retained as stale pending actual human confirmation.

## 2026-09-21 — Initial code steward
- Status: superseded by the 2026-10-27 rotation entry
- Decision: 吳普軒 is the initial code steward.
- Context: volunteered.
- Decided by: team

## 2026-09-21 — Local Ollama for the discharge-summary prototype
- Status: superseded (topic changed, see 2026-10-27)
- Decision: run an open-weight model locally through Ollama to draft
  discharge summaries; a physician reviews and approves. Synthetic or
  authorized de-identified data only.
- Context: controlled environment; avoids sending test inputs to a public
  AI service.
- Led by: 張棨翔
- Note: the local-inference principle carries over to the new topic; the
  runtime for Gemma-4 is still open (spike B2). Old plan archived in
  `docs/archive/discharge-summary/` (removed 2026-11-24; still in git history).

## 2026-10-08 — AI agent as Scrum Master
- Status: accepted
- Decision: Claude Code acts as Scrum Master (facilitates planning, check-ins,
  review, retro; keeps backlog and notes current; flags drift). It does not own
  the product, assign people, merge to `main`, or settle disagreements. Major
  decisions and changes are recorded here and in `prompt-log/`.
- Consequences: humans keep all approval authority. The Product Owner is
  decided in the 2026-10-27 entry below. Revisit after the first retrospective.
- Decided by: team (led by 吳普軒)

## 2026-10-27 — Project topic: AI voice triage assistant
- Status: accepted
- Context: after CP1 the team chose the ED triage topic over discharge
  summaries, based on two interviews (triage nurse, attending physician).
- Decision: build a web app that transcribes triage conversation and drafts a
  structured report for the nurse to confirm. The nurse alone decides 檢傷級數.
  Simulated scenarios only. Details in `docs/references/HANDOFF_scrum_setup.md`.
- Consequences: discharge-summary docs are archived. Evidence limits (two
  teaching-hospital interviews, nurse's unmeasured 2–3 min estimate) must be
  stated honestly in all documents.
- Decided by: team

## 2026-10-27 — Weekly code-steward rotation
- Status: accepted (order confirmed in the Product Owner entry below)
- Decision: the code steward rotates weekly, Monday to Sunday. Week 8: 吳普軒.
  Schedule is in `README.md`. This replaces the earlier idea of
  designating a rotation "later".
- Consequences: the steward may not be the sole approver of their own PR.
  Disputes about AI output: the current steward decides; if the steward authored
  the change, the team decides by majority vote excluding the author.
- Decided by: team

## 2026-10-27 — Language policy
- Status: accepted
- Decision: course submissions in English; team communication and GitHub
  Projects in 繁體中文（台灣）; commit messages and branch names in English; README in 繁體中文 (team onboarding, decided 2026-10-27).
  Clinical terms stay in Traditional Chinese (glossary in the handoff §6).
- Open (defaults proposed, not yet decided): issue/PR titles and review
  comments in Chinese; templates bilingual; code identifiers English with
  Chinese comments allowed.
- Decided by: team

## 2026-10-27 — Initial tech stack and area leads
- Status: accepted (stack items marked TBD are open)
- Decision: web app only; pnpm workspace on Node.js LTS (`n` optional for local version management); Vue 3 + Tailwind + shadcn-vue
  (to confirm); Whisper for STT; Gemma-4 for extraction; docker-compose; GitHub
  Actions CI. Backend: FastAPI. LLM runtime TBD (spike B2).
  Area leads: see `README.md` (current version).
- Decided by: team

## 2026-10-27 — Two-week sprints and schedule
- Status: accepted
- Context: CP2 is due Mon Nov 23 and CP3 Mon Dec 14 (team-confirmed); DEMO is
  Mon Dec 21. The original plan had nine one-week sprints starting Week 8.
- Decision: 2-week sprints. Week 8 is Sprint 0 (setup). S1 = Weeks 9–10,
  S2 = 11–12, S3 = 13–14. Week 15 is a buffer. Week 16 is the demo. The code
  steward still rotates weekly. Plan: `docs/ROADMAP.md`.
- Consequences: six working weeks replace eight, so scope is cut (B6 dropped;
  A4, P4, C9 deferred by default). S1 is overloaded and CP3 leaves no
  data-collection time in Week 15. Revisit at the S1 retrospective.
- Decided by: team

## 2026-10-27 — Backlog on GitHub; area leads reassign work
- Status: accepted
- Decision: the product backlog lives only in GitHub issues and the GitHub
  Project board (owner, Sprint, Size, Epic). Docs do not copy it. Initial owners
  follow the handoff proposal. Area leads (listed in `README.md`) judge workload
  and reassign tickets later; any member who is stuck or overloaded asks their
  area lead for help instead of silently slipping.
- Decided by: team

## 2026-10-27 — Product Owner and steward rotation order confirmed
- Status: accepted
- Decision: 張棨翔 is the Product Owner. The weekly code-steward rotation order
  (Week 8 吳普軒, 9 劉順松, 10 林均澔, 11 張棨翔, 12 劉順松, 13 林均澔,
  14 吳普軒, 15 張棨翔, 16 吳普軒) is confirmed. The table is in `README.md`.
- Consequences: 張棨翔 now holds the Product Owner role on top of being an
  area lead for LLM, backend, STT and compose (the heaviest load). The Product
  Owner decides backlog order and acceptance; the AI Scrum Master flags this
  load at each Sprint Planning.
- Decided by: team

## 2026-10-28 — uv for Python tooling
- Status: accepted; the `requirements.txt` part is superseded by
  "uv projects instead of requirements.txt" below
- Decision: Python services use `uv` for packages and the Python version (3.12),
  in Dockerfiles, `scripts/dev.sh` and CI. No pip. `requirements.txt` stays the
  single dependency list. `n` for Node remains optional.
- Decided by: 吳普軒

## 2026-10-28 — uv projects instead of requirements.txt
- Status: accepted
- Context: `requirements.txt` uses `>=` ranges, so local, CI and Docker can
  install different versions. uv can lock exact versions.
- Decision: each Python service (`api`, `stt`, `llm`) is its own uv project
  with `pyproject.toml` and `uv.lock`; dev tools go in `[dependency-groups]`.
  `requirements*.txt` files are removed. Add packages with `uv add`. Docker
  uses `uv sync --frozen --no-dev`; CI uses `uv sync --locked`, which fails
  if `uv.lock` was not updated after `pyproject.toml` changed. No uv
  workspace: stt (Whisper) and llm (Gemma runtime) may need different
  versions of shared packages such as PyTorch, and each service must stay
  swappable on its own.
- Consequences: replaces "requirements.txt stays the single dependency list"
  in the entry above. Dockerfiles, CI, `scripts/dev.sh` and README change
  together (#57).
- Decided by: 張棨翔 (backend lead), agreed by 吳普軒 (CI)

## 2026-10-28 — SQLite with SQLAlchemy for the api database
- Status: accepted
- Context: the api needs to store sessions, transcript segments, fields,
  audit events and evaluation runs. At most two sessions run at once. A
  separate database container would add setup for every member and CI.
- Decision: a SQLite file inside the api, accessed only through SQLAlchemy;
  schema changes through Alembic migrations. Connection string in `.env` as
  `DATABASE_URL`. No raw SQL or SQLite-only features, so moving to
  PostgreSQL stays a configuration change. Database files are not committed.
- Consequences: no `db` service in docker-compose; Docker-free dev and CI
  need no changes. D2 (audit log, 劉順松) adds its tables through the same
  Alembic setup. If SQLite is not enough, switch to PostgreSQL by the end
  of S2 (Nov 29), before evaluation data collection (E10) starts.
- Decided by: 張棨翔 (backend lead), agreed by 吳普軒

## 2026-10-28 — Frontend choices: shadcn-vue, Pinia, readable UI, roles
- Status: accepted. Items marked (PO) were confirmed by 張棨翔 on 2026-10-29
- Decision: adopt shadcn-vue and Pinia. Default text is large (18 px base, 20 px on tablets) with a high-contrast light
  theme. The first screen has four demo roles: 病患, 檢傷護理師, 醫師, 管理者 (admin, evaluation mode). Patient screen:
  voice input, text input, then an ending screen with the 就診號 (PO; amended below). Physician picks the patient from a list (PO). Admin persona owns
  evaluation mode, separate from the nurse screen (PO).
- Consequences: the patient adds a new input source (`patient_input`) and the api gains list and evaluation endpoints;
  proposed in `docs/frontend/API_INTERFACE.md`; direction approved by the PO and backend lead (details in D1/D5).
  Patient read-back is deferred and, when built, only repeats the patient's own words (no draft, flags or level).
- Decided by: 吳普軒 (frontend lead); confirmed by PO 張棨翔 (2026-10-29)

## 2026-10-28 — No personal information; visits identified by a simulated 就診號
- Status: accepted; confirmed by the PO 張棨翔 (2026-10-29)
- Context: school project, so no personal information is collected. The patient does not know an ID before anything is written to
  the database.
- Decision: the patient screen no longer asks for a code. The patient speaks or types, taps 完成, and the ending screen shows
  the **就診號** assigned by the system (simulated, format `SIM-######`, never a real hospital number). Nurses and physicians
  identify patients by 就診號. This supersedes the "simulated patient code" part of the entry above.
- Terminology (PO, 2026-10-29): what the patient receives is the **就診號** (visit number, generated per visit), not the 病歷號
  (the patient's permanent record number). The prototype does not handle 病歷號 because there is no HIS integration.
  The api field is `visit_no`.
- Consequences: backend allocates the number at `finish-intake` (or at nurse-created sessions) and purges unfinished intakes;
  see `docs/frontend/API_INTERFACE.md`. No name, 身分證字號 or phone is stored anywhere. The app has no login, so
  access control is needed before exposing it on an HTTPS domain.
- Decided by: 吳普軒 (frontend lead); PO 張棨翔 confirmed

## 2026-10-30 — Nurse workflow built as one PR behind contracts
- Status: accepted by the frontend lead; backend items proposed to 張棨翔 (see tickets D1, D5, B4, B8)
- Context: the nurse path touches tickets owned by several people. Reviewing it in one PR keeps the context together, and
  placeholders behind fixed contracts let the other owners replace their parts without blocking the workflow.
- Decision: implement the whole nurse workflow against the mock api (open by 就診號 or list, consent, recorder, transcript,
  editable draft, 量測禁忌 and flags, nurse-entered 檢傷級數, confirm gate, copy/print). Report fields are a flat path map
  (`apps/web/src/report/schema.ts`). No "confirm all" button: drafts are confirmed one by one. The server (not only the UI) must
  refuse to save while any AI 草稿 remains and must never overwrite a nurse-edited field with an AI update. Vitest and happy-dom are
  adopted and run in CI.
- Consequences: new api surface proposed in `docs/frontend/API_INTERFACE.md` (`claim`, `PATCH` with `confirm`, `flags.update`,
  409 `drafts_unconfirmed`). Whether nurses accept confirming one by one is a pilot question (E9).
- Decided by: 吳普軒 (frontend lead)

## 2026-10-30 — Physician workflow: confirmed reports only, nurse's level shown
- Status: accepted by the frontend lead; api items proposed to 張棨翔 (D1, D4)
- Decision: the physician list and report are read-only and mock-backed. The report is available only after the nurse saves it
  (409 `not_confirmed` before that, shown as 「尚未確認」). The physician sees the nurse's 檢傷級數 and which fields the nurse edited;
  the list previews the main complaint only for confirmed sessions, so no unconfirmed AI draft reaches the physician. Vitals are
  displayed as values only; flags come from the backend (B8). The list refreshes by polling with ETag.
- Decided by: 吳普軒 (frontend lead)

## 2026-10-30 — Admin evaluation screen and patient wiring, mock-backed
- Status: accepted by the frontend lead; evaluation api (D6) proposed in `docs/frontend/API_INTERFACE.md` §4
- Decision: the admin screen runs scenarios as timed runs with anonymous participant codes (`N-##`), logs the nurse's edits and
  level entry automatically while a run is running, takes manual error and note events, and exports JSON and CSV. The patient
  screen now uses the api client (lazy session, typed text, shared recorder contract, `finish-intake` for the 就診號).
- Consequences: the mock is the executable reference for D6; whether to keep `EVAL_MODE` as a build or runtime flag is left to
  the backend. Run data contains no names.
- Decided by: 吳普軒 (frontend lead)

## 2026-11-05 — Compact layout for staff screens (nurse, physician, admin)
- Status: accepted by the frontend lead
- Context: the nurse, physician and admin screens showed little information per screen. Heavy padding, 2 px borders, a box
  around every field and large buttons made them hard to scan; the nurse report was about 7,000 px tall on a tablet.
- Decision: staff routes are marked `compact` and use an 18 px base at every width (no 20 px tablet step), tighter line
  height and spacing, 1 px borders, and no box per field, list item or vital: report fields are rows (label and value on the
  left, status and actions on the right). The nurse's 就診號 and 返回清單 move into the role header. Entry and patient screens keep
  the 18/20 px sizes of the entry above. The full-width 「示範用途・僅使用模擬資料」 banner is removed on every screen to save
  space; the data stays simulated (`SIM-######` visit numbers, no personal information). Unchanged: nothing smaller than
  16 px, buttons at least 48 px tall, status shown with text and icon, high contrast.
- Consequences: amends the "Default text is large" part of the 2026-10-28 frontend entry for staff screens only, and the
  "demo / simulated data banner is always visible" rule in `docs/frontend/ARCHITECTURE.md`. Shared
  components tighten with the `compact:` Tailwind variant (`apps/web/src/style.css`). Whether 18 px reads well on the ward
  tablet is a pilot question (E9).
- Decided by: 吳普軒 (frontend lead)


## 2026-11-19 - AI failure handling, prepared as a candidate slice for the walking skeleton (#77, merged in #80)
- Status: proposed by the user-authorized Codex preparation; not a ratified team decision or attendance record.
- Context: malformed model JSON can crash extraction or be reported as success. #77 is the whole walking-skeleton
  session, not only this slice. Its Route 2 picks the next slice in order: something still faked or hard-coded, then
  the second user, and only then one AI failure state with fake-model tests. This entry covers only that third option,
  prepared in advance; it was merged in #80, so the session needs a different slice.
- Proposed decision: validate the response envelope before applying fields and reuse the existing recoverable nurse notification. Preserve transcript and manual workflow.
- Alternative rejected in this candidate: swallowing all exceptions or treating malformed envelopes as successful empty extraction.
- Human owner: 劉順松 (414551016); team acceptance and session lead remain pending.
- Evidence: services/api/tests/test_ai_failure.py (merged in #80). The four-person session, actual steward review and merged session PR remain outstanding.
