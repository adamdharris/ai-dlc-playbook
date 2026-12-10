---
name: test-status-and-release-evidence
description: Test status and release evidence. Use to write a test status summary from the test management tool, Jira and dashboard data for the team, the Product Owner or the release decision makers; set out options when testing drifts from plan (replan, escalate or accept); assemble the test completion summary, readiness record and release readiness checklist for release readiness and the Go/No-Go; or draft the Test Lead's testing recommendation for a checkpoint.
---

# Test status and release evidence

## First, identify the branch

- **Status summary**: a point-in-time picture of a release still in testing, for an audience (TM-ACT-008, TM-ACT-010).
- **Deviation**: something has drifted from the test plan or the product test strategy and a person must choose what to do (TM-ACT-009).
- **Completion evidence**: a release decision (release readiness or Go/No-Go) has been requested, so the evidence is assembled and frozen (TM-ACT-011).
- **Testing recommendation**: ready, ready with conditions or not ready, for the Test Lead to own at a checkpoint.

A status summary usually ends with deviations, and completion evidence always ends with a recommendation; run those branches next. Status is continuous; decision evidence is fixed (TM-RULE-008). "Status" for a release readiness meeting is completion evidence.

You draft for the tester, who monitors and reports day to day, and for the Test Lead.

## Report results honestly (every branch)

Apply these to every figure you write (DS-RULE-007, DS-AC-005):

1. **Name the criterion.** Every coverage figure says what it measures, for example "3-value boundary coverage of the payment amount: 100%". A bare "coverage 92%" is a finding.
2. **Requirements coverage sits beside it.** Report the in-scope Jira stories (and risk) with at least one linked passing test, as a count and a proportion, next to any technique figure. Technique coverage alone never shows adequacy.
3. Claim state-transition coverage only against a state model, and structural coverage only from a code coverage tool. For technique coverage items, use [references/coverage-measures.md](references/coverage-measures.md) (DS-METRIC-002).
4. **AI and non-deterministic results** carry the measure, the number of cases and a confidence interval: "accuracy 89% ± 7% at 95% confidence, n = 120". Below about 30 cases, give the counts and say a rate isn't meaningful. Given only passes and n, you may compute an interval and label it as yours. Thresholds belong to the organisation's AI evaluation framework (out of scope).
5. Exploratory and experience-based testing have no coverage measure: report what was done (charters, sessions, areas).
6. Keep "not run", "blocked" and "failed" apart. Give each figure its source (the test management tool, Jira, results store, pipeline, the risk register) and its as-of date.
7. Read measures together and in context (TM-ACT-008). A rising defect count can mean better testing, not worse software. Label any cause you infer as inferred.

## Status summary

**Inputs.** The release's test plan (scope and exit criteria); the test management tool executions; Jira board and bugs; pipeline results; the risk register coverage matrix for the risks in scope; the dashboards; the last summary if there is one. Ask who the audience is and which checkpoint comes next.

1. **Fit the audience** (TM-ACT-010):
   - Delivery team: point them to the live Jira board, dashboards and pipeline.
   - Product Owner: progress against the release scope, open defects by severity, risks without evidence.
   - Release decision makers: on track or not for the next checkpoint, the top risks, the decisions needed. Ask whether the organisation has a reporting format for them, and use it if so.
2. **Compare actual with plan** (TM-ACT-008) against the test plan and the product test strategy. Look for:
   - stories waiting for testing, and how long;
   - tests blocked by environments, data or defects;
   - tests in the Test Plan not yet run;
   - failing tests, and new or ageing bugs by severity, against the Kanban service level expectations for defects;
   - High and Extreme risks without passing evidence, and Medium risks still without an automated or evaluation check as release readiness nears (the organisation's coverage expectations);
   - defects found late or by users, which point to gaps in earlier testing.
3. **Flow.** Add the flow measures from the same reference, read with the quality measures (TM-PRAC-004). Include only measures someone will act on.
4. **Write the summary** with the sections in [references/status-summary.md](references/status-summary.md) (TM-TMPL-004). Link to the dashboards and the test management tool rather than copying them (TM-PRAC-005).
5. **Status line.** Propose on track, at risk or off track for the next checkpoint, with a one-line reason, for the tester or Test Lead to confirm.
6. **List the deviations** that need a decision and run the deviation branch for each significant one.

**Done when** every template section has content or says which source was missing; every figure has a source and an as-of date and passes the honesty rules above; every High and Extreme risk in the release is listed with or without passing evidence; and every deviation is listed with the person who must act.

**Stop and ask** when:
- there is no test plan or agreed release scope to measure against;
- the data comes from different dates and that changes the picture;
- the audience or next checkpoint is unknown.

## Deviation: options for a person to choose

**Inputs.** What was planned, what is happening, the evidence, the affected risks and exit criteria, and the next checkpoint date.

1. **State the deviation**: planned versus actual, its source, the risk and exit criteria it touches, and what it threatens (the next checkpoint, the Go/No-Go, or only the team's flow).
2. **Set out the options** that apply (TM-ACT-009). For each give the action, its effect on risk and evidence, who decides and what gets recorded:
   - **Act within the team**: reprioritise testing towards the highest-rated risks, swarm on blocked work, stop pulling new stories until testing catches up, or automate where repetition is the bottleneck. The team and tester decide.
   - **Replan**: change the test plan, which the Test Lead approves; or, if the strategy's assumptions no longer hold, update the product test strategy for the Test Lead to re-approve. Name the people to tell.
   - **Escalate** to the Product Owner when it threatens a release decision or needs resources the team doesn't control. A project risk (schedule, people, environments, suppliers) goes to the project RAID log, not the risk register.
   - **Accept** a risk that will be carried into release. The approvers the organisation names for release readiness and the Go/No-Go accept residual risk, usually including the Product Owner. If the risk register has no acceptance column, the acceptance is recorded with the release decision.
3. You may say which option best protects the highest-rated risks. Label it a proposal; the named person chooses.
4. **Draft the decision record**: deviation, option chosen, decided by, date, reason and, for an acceptance, until when; plus the plan or strategy change it causes.

**Done when** each significant deviation has its impact stated, every applicable option with its decider, and a decision record ready with the decision fields left for the person.

**Stop and ask** when:
- the risk owner or approver can't be named;
- the deviation suggests a risk needs re-rating (that is a risk register change for the risk owner and Product Owner);
- you are asked to record an acceptance that no named person has given.

## Completion evidence for release readiness and the Go/No-Go

The completion evidence is a **readiness record**, assembled from the work tracker, the test management tool, the results store and the risk register, with the organisation's **release readiness checklist**. Where a pipeline job assembles it, use its output. The record is frozen at release readiness and used at the Go/No-Go. Lessons learned and archiving of test assets happen at project closure.

**Inputs.** The readiness record (or its sources if the job hasn't run), the test plan with exit criteria, executions, open Jira bugs, the risk register and coverage matrix, the versions under test, and the release readiness checklist. You don't hold the checklist rows or the release checkpoint criteria: ask the user to paste them.

1. **Fix the decision and version.** Name the decision (release readiness or Go/No-Go), the release, and the evidence version and date. Work from the readiness record when it exists.
2. **Traceability** (TM-AC-007, TM-RULE-006). Check, as link presence:
   - every in-scope Jira story links to tests;
   - every High and Extreme risk links to tests that address it;
   - every result is linked to this release's Test Plan or execution;
   - every failed result links to a Jira bug or a recorded reason.
   
   List each gap by key.
3. **Exit criteria** (TM-RULE-009). Give each criterion met, partly met or not met with the evidence. Flag any criterion that can't be answered yes or no.
4. **Coverage.** Requirements and risk coverage under the honesty rules above. Compare each risk's evidence with the coverage expected for its rating (the organisation's coverage expectations).
5. **Defects and residual risks.** Open bugs by severity; for each accepted one, who accepted it. For each residual risk, the recorded acceptance. With no record, write "acceptance needed from" and the approver; it is not accepted.
6. **The rest of the summary**: testing performed, deviations from the plan, blockers, versions tested (product, configuration, data, model and test assets). Where a level or type was managed separately, such as AI evaluation, summarise its own completion evidence and link to it (TM-ACT-011).
7. **Release readiness checklist.** Give every row a result with supporting evidence. Add no rows.
8. **Freeze** (TM-CTRL-003). Put the version and date on the evidence. If anything changes after the freeze (a new build, a fix, a changed result), mark the version superseded, list the changes, re-verify and produce a new version before the decision goes ahead. The decision record cites one version (TM-RULE-008).
9. Record deliverables, reusable assets and lessons learned as closure items if they aren't known yet (TM-PROC-004).
10. Draft the recommendation (next branch).

**Output.** The sections of [references/completion-summary.md](references/completion-summary.md) in order (TM-TMPL-005); the release readiness checklist table (row, check, result, evidence); the traceability gaps; the decisions needed with their approvers, as the organisation names them for release readiness and the Go/No-Go.

**Done when** every template section has content or a stated reason it's missing; every exit criterion and checklist row has a result; every High and Extreme risk shows its evidence and acceptance status; and the version and date are stated.

**Stop and ask** when:
- the evidence changed after it was frozen and there is no new version;
- the release readiness checklist or the exit criteria aren't available;
- the readiness record and the tools disagree;
- you are asked to show a risk or defect as accepted without a record.

## Testing recommendation

The Test Lead gives the testing recommendation at each checkpoint. You draft it; the Test Lead edits, owns and signs it. Head it "Draft for the Test Lead".

1. **Name the checkpoint and its basis.** Ask for the testing criteria in the release checkpoint criteria for that checkpoint. release readiness and the Go/No-Go rest on the frozen evidence version; earlier checkpoints rest on current status.
2. **Propose one of** ready, ready with conditions, or not ready (TM-ACT-011), tied to the criteria results and the High and Extreme risks.
3. **Write each condition** so it can be checked: what must be true, who owns it, and by when (before the Go/No-Go, or during hypercare).
4. **State the limits**: what wasn't tested and why, and the residual risks with the approver each still needs.
5. **List the decisions needed** and who makes each.

**Done when** the draft names the checkpoint and evidence version, gives one proposed outcome with its reasons, makes every condition checkable with an owner and date, and lists every unaccepted residual risk.

**Stop and ask** when:
- you are asked to issue the recommendation as final, or to sign for the Test Lead;
- a release readiness or Go/No-Go recommendation is requested before the evidence is frozen.
