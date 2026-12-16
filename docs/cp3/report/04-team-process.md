# 4. Team process and retrospective

Draft for team review. The three proposed changes below require agreement from all four members.

## How we worked

We used a shared main branch, review through pull requests, a rotating code steward, and a shared decision log. The walking-skeleton session brought the workflow together early. Merge day provided a separate integration checkpoint. The steward rotation distributed responsibility for reviewing code and protecting main. The decision log records the Week 9 assignment retrospectively and leaves its formal handover and review activity unverified. The Week 14 to 15 handover lists open PRs, the incoming reviewer, and the remaining work before the demo freeze.

For an example of review changing the work, PR #166 records review feedback on the Design section and the author's revisions. The stacked-PR incident in #123 is a case to discuss during the retrospective, especially the need to verify the final diff on main.

In [PR #181](https://github.com/hwupu/115A-535527-AIDLC-Final/pull/181), Jun Lin requested changes after comparing the audit analyzer with the API event writers. The review identified that starting the measurement at session creation could include patient intake and waiting in the nurse's work time. The proposed revision uses the nurse's claim event where available, reports the chosen start event, and adds separate regression cases for direct and patient-first intake. Verify the final revision, approval and merge links before treating this PR as completed collaboration evidence.

## Contributions and report ownership

| Member | CP3 responsibility recorded in the project | Report contribution |
|---|---|---|
| 吳普軒 | Design write-up and Week 14 stewardship | Design section (#149, PR #166) |
| 張棨翔 | Product Owner, tool-test evidence, Week 15 stewardship | Technical section (#148), subject to final author confirmation |
| 林均澔 | Evaluation synthesis and documentation | Evaluation section (#51) |
| 劉順松 | Audit metrics and input for Evaluation (#41, #51) | Team process and retrospective (#150) |

Before submission, each member should confirm the final section byline and evidence for their contributions. Insert the contributor graph captured on submission day from #50. Link the actual merged code PRs, review cycles, and steward entries in the final report.

## Retrospective

The team used separate evidence for implementation, design, and evaluation. Review of the final-record comparison led us to score what the nurse ultimately confirmed. The records also expose process gaps. Some steward handovers were recorded late, and the two tool runs and the paper baseline used different scenarios in a fixed order.

Three proposals for team discussion:

1. Close each steward handover in a short written checklist covering open PRs, CI status, and the next reviewer. Keep the handover link beside the rotation entry.
2. After merging a stacked PR, inspect the effective diff against main and rerun the affected workflow at the resulting commit. Save the commit and check in the PR.
3. Define the evaluation event timestamps and edit-count rules before the first pilot. Export the simulated audit data after each session and alternate workflow order across comparable scenarios when practical.

Evidence: [Decision log](https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/DECISIONS.md), [review and revisions](https://github.com/hwupu/115A-535527-AIDLC-Final/pull/166), [stacked-PR incident](https://github.com/hwupu/115A-535527-AIDLC-Final/pull/123), [final tool records](https://github.com/hwupu/115A-535527-AIDLC-Final/blob/main/docs/cp3/TOOL_RUNS_FINAL_RECORD.md), [Team process issue](https://github.com/hwupu/115A-535527-AIDLC-Final/issues/150).
