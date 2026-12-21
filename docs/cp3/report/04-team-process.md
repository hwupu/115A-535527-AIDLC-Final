# 4. Team process and retrospective

All four team members confirmed the three retrospective proposals in the demo script.

## How we worked

We used two-week sprints, GitHub issues and milestones, and the [GitHub Project board][board] to track work. Each member owned an area. 張棨翔, the Product Owner, prioritized the backlog and accepted work. Claude Code acted as Scrum Master and helped plan sprints, draft code and documentation, and prepare check-ins. Team members reviewed and corrected AI output and took responsibility for what they merged. The [README][readme] describes the daily three-line LINE update (done, next, blocked) and the weekly code-steward rotation. The walking-skeleton session exercised the workflow early, and merge day gave us a separate integration checkpoint.

The steward checked PRs and CI and handed open work to the next steward. The [Week 14 → 15 handover][handover] identifies the incoming steward and open reviews.

### Phase 3 collaboration

These reviews led to changes in code, tests, and the report:

- In [#136][136-review], review caught spoken oxygen saturation such as 「百分之九十七」 being parsed as 100. The revision corrected the parser and added regression cases before [approval][136-approved].
- In [#137][137-review], review found that the two scenarios used different field lists and that both tool runs omitted the blood-pressure measurement site. The report clarified the comparison and documented both missing sites before [approval][137-approved].
- In [#140][140-review], review found that unconfirmed AI drafts could produce a triage reference and that higher-acuity conditions were hidden. The revision withheld the reference until inputs were confirmed and showed the higher-acuity conditions before [approval][140-approved].

- In [#171][171-review], 張棨翔 found that quotes spanning transcript segments or including speaker labels could be flagged as missing. 林均澔 aligned the lookup with the API and added regression cases. 張棨翔 [approved the revision][171-approved], and [the PR merged][171].
- In [#181][181-review], 林均澔 found that starting at session creation could include patient intake and waiting in the nurse's measured work time. 劉順松 changed the analyzer to use the first nurse claim when available, record the chosen start event, and test both workflows. 林均澔 [approved the revision][181-approved], and [the PR merged on December 17][181-merge].
- In [#182][182-review], review narrowed the time-saving claim to two paired runs and called for per-visit audit evidence. The evaluation added the visit-level results. A later [review][182-followup] also caught an inaccurate description of the blood-pressure-site checklist, which was [corrected before merge][182-revision].

## Contributions and report ownership

The merged PR counts below were recounted on December 21 with GitHub's merged-PR search by author; they include [#192][192], [#193][193] and [#194][194], the last three report PRs. The [contributor graph](#a1-repository-and-the-version-we-demoed) was captured the same day, before [#194][194] was merged (appendix A.1, [#50][50]). The steward weeks come from the [scheduled rotation][rotation]. 劉順松 commits under two GitHub accounts, 414551016 and LSS-580812; the contributor graph lists them separately, and the PR count for 劉順松 is the sum (LSS-580812 has no merged PR). The graph also lists `claude`: 180 commits carry a `Co-Authored-By: Claude` trailer because they were written with Claude Code. GitHub credits each of them to the human author as well; every commit on `main` has a team member as its author, who reviewed and merged it.

| Member | Project ownership and representative work | Scheduled steward weeks | Merged PRs | CP3 report contribution |
|---|---|---|---:|---|
| 吳普軒 | Frontend, CI, environment setup, and quick start. Built the [nurse-screen flow][70] and documented the [Week 14 handover][170]. | 8, 14, 16 | [28][hwupu-prs] | Design ([#166][166]) |
| 張棨翔 | Product Owner, LLM, API, STT, and Docker Compose. Delivered [prompt v5][95] and the [GPU/CPU STT setup][117]. | 11, 15 | [46][xiang-prs] | Technical ([#154][154]) and demo script ([#173][173]) |
| 林均澔 | Scenarios, test data, and English documentation. Built [live transcription][82] and improved [source-quote feedback][171]. | 10, 13 | [11][jun-prs] | Evaluation ([#182][182]) |
| 劉順松 | Audit logs and evaluation metrics. Implemented the [persistent CP2 workflow and audit trail][73] and the [audit analyzer][181]. | 9, 12 | [6][lss-prs] | Audit numbers for Evaluation ([#41][41]) and Team process ([#150][150]) |

### Minimum collaboration per student

Each member against the three CP3 minimums, with the record a reader can open.

| Member | Merged code PR since CP2 | Full cycle: changes requested → updated → approved | Code steward twice, in `DECISIONS.md` |
|---|---|---|---|
| 吳普軒 | [#138][138] (confirm a section's drafts at once), [#169][169] (record button says why it cannot start) | [#138][138-review]: 張棨翔 requested changes, then [approved][138-approved] | [Week 8][w8], [Week 14][w14] |
| 張棨翔 | [#136][136] (spoken numbers), [#140][140] (TTAS reference level) | [#136][136-review]: 吳普軒 requested changes, then [approved][136-approved]; also [#140][140-review] | [Week 11][w11], [Week 15][w15] |
| 林均澔 | [#171][171] (say when a field has no transcript source) | [#171][171-review]: 張棨翔 requested changes, then [approved][171-approved] | [Week 10][week10-steward], [Week 13][week13-steward] |
| 劉順松 | [#181][181] (audit analyzer) | [#181][181-review]: 林均澔 requested changes, then [approved][181-approved] | [Week 9][week9-steward], [Week 12][w12] |

The steward records are not equally strong. No pull request was opened in either of 林均澔's weeks, so those
entries record the week, not reviews. Week 9 and Weeks 10 and 13 were written after the week, and Week 9 does not
verify a handover or formal review; the entries say so.

## Retrospective

### What went well

- The source sentence beside an AI-drafted field gave nurses something concrete to check. The [#171 review][171-review] tested where the source lookup could mislead and produced regression cases.
- The [PR template][template], [AI usage rules][guidelines], and [prompt log in #181][181-log] documented what AI drafted and what a teammate checked. The examples above show specific changes made in response to review.
- The [paper comparison][baseline] and [scored final tool records][final] gave the team two measures of success. The tool runs were shorter, and the confirmed tool records still had at least as many wrong or missing fields as the paired paper runs.

### What did not go well

- The decision log records [Week 9][week9-steward], [Week 10][week10-steward], and [Week 13][week13-steward] retrospectively. Week 9 has no verified handover or formal steward review. 林均澔 had no PRs to review in Weeks 10 and 13. The Week 12 → 13 and Week 13 → 14 handovers were also unrecorded at the time.
- The [stacked PR incident][123] required a corrective PR to restore checklist and keyboard-shortcut changes to main. The paper comparison was added late, and the tool and paper runs used different scenarios in a fixed order. Medical terms such as 「瘻管」 and blood-pressure phrases exposed errors in [user testing][user-tests] and the [STT experiments][stt].

### Three changes we would make next time

These proposals match the [demo script at 3:30–4:30][demo].

1. **Recruit triage nurses earlier and run the paper comparison in the first pilot.** Give each pair the same case in both workflows and alternate the order. Collect timing and the final confirmed record from the start, following the [baseline limitations][baseline] and the [audit-timing review][181-review].
2. **Measure speech recognition on medical vocabulary in Week 1.** Record a small labeled set with phrases such as 「瘻管」 and 「血壓」. Track medical-term errors against the reference transcript. The [hotword experiment][stt] and [final tool records][final] show where this check was needed.
3. **Record steward handovers as they happen and make PRs smaller.** During handover, record open PRs, CI status, and the next reviewer. Prefer small, independent changes and check the effective diff on main after a stacked merge. This addresses the [late stewardship records][week13-steward] and the [repair after stacked merges][123].

[board]: https://github.com/users/hwupu/projects/3
[readme]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/README.md
[rotation]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/README.md#L70-L85
[handover]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/DECISIONS.md#2026-12-13--week-14--15-handover-吳普軒-to-張棨翔
[week13-steward]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/DECISIONS.md#2026-12-06--week-13-steward-林均澔-no-pull-requests-that-week
[week9-steward]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/DECISIONS.md#2026-11-26---week-9-steward-劉順松-retrospective-record-for-nov-2-8
[week10-steward]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/DECISIONS.md#2026-11-15--week-10-steward-林均澔-no-pull-requests-that-week
[template]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/.github/PULL_REQUEST_TEMPLATE.md
[guidelines]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/AI_USAGE_GUIDELINES.md
[demo]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/docs/cp3/DEMO_SCRIPT.md#L158-L167
[baseline]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/docs/cp3/BASELINE_TEST_FORM_FILLED.md#4-summary-comparison-before-vs-after--limits
[final]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/docs/cp3/TOOL_RUNS_FINAL_RECORD.md
[user-tests]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/docs/cp3/USER_TESTS_U01-U04.md
[stt]: https://github.com/hwupu/115A-535527-AIDLC-Final/tree/main/docs/cp3/evidence/stt-hotwords-2026-12-10
[70]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/70
[73]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/73
[82]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/82
[95]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/95
[117]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/117
[123]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/123
[154]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/154
[166]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/166
[170]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/170
[171]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/171
[173]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/173
[181]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/181
[182]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/182
[136-review]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/136#pullrequestreview-6281462399
[136-approved]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/136#pullrequestreview-6282284178
[137-review]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/137#pullrequestreview-6281525709
[137-approved]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/137#pullrequestreview-6282286578
[140-review]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/140#pullrequestreview-6281571557
[140-approved]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/140#pullrequestreview-6282288913
[182-review]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/182#pullrequestreview-6374351434
[182-followup]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/182#pullrequestreview-6393451275
[182-revision]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/182#issuecomment-7812308338
[171-review]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/171#pullrequestreview-6323163927
[171-approved]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/171#pullrequestreview-6366824205
[181-review]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/181#pullrequestreview-6373034066
[181-approved]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/181#pullrequestreview-6375228971
[181-merge]: https://github.com/hwupu/115A-535527-AIDLC-Final/commit/d109c0fc5535f11694d87d9b5a914f248af33537
[181-log]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/181/files
[41]: https://github.com/hwupu/115A-535527-AIDLC-Final/issues/41
[50]: https://github.com/hwupu/115A-535527-AIDLC-Final/issues/50
[150]: https://github.com/hwupu/115A-535527-AIDLC-Final/issues/150
[hwupu-prs]: https://github.com/hwupu/115A-535527-AIDLC-Final/pulls?q=is%3Apr+is%3Amerged+author%3Ahwupu
[xiang-prs]: https://github.com/hwupu/115A-535527-AIDLC-Final/pulls?q=is%3Apr+is%3Amerged+author%3AXiangLibra
[jun-prs]: https://github.com/hwupu/115A-535527-AIDLC-Final/pulls?q=is%3Apr+is%3Amerged+author%3Ajunlinwk
[lss-prs]: https://github.com/hwupu/115A-535527-AIDLC-Final/pulls?q=is%3Apr+is%3Amerged+author%3A414551016
[192]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/192
[193]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/193
[136]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/136
[138]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/138
[140]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/140
[169]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/169
[138-review]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/138#pullrequestreview-6282322815
[138-approved]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/138#pullrequestreview-6282453170
[w8]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/DECISIONS.md#2026-11-01--week-8-steward-吳普軒-two-approvals-handover-not-recorded
[w11]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/DECISIONS.md#2026-11-22--week-11-code-steward-handover-張棨翔--劉順松
[w12]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/DECISIONS.md#2026-11-24---week-12-steward-actions-and-future-merge-plan
[w14]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/DECISIONS.md#2026-12-10--week-14-steward-吳普軒-record-of-the-week
[w15]: https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/DECISIONS.md#2026-12-16--week-15-steward-張棨翔-record-of-the-week
[194]: https://github.com/hwupu/115A-535527-AIDLC-Final/pull/194
