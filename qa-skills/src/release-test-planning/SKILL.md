---
name: release-test-planning
description: Release test planning. Use to plan testing for a release as a test plan in the test management tool; check that every top-band risk traces to tests by requirement key and risk ID; estimate testing effort for a release; or scope testing and regression for a change to a live product, such as a model change or re-certification.
---

# Release test planning

## First, pick the branch

- **Plan release testing**: the release scope is known or has changed; the user wants the release test plan.
- **Check risk-to-test traceability**: does every top-band risk reach tests?
- **Estimate testing effort**: how much testing a release or strategy needs.
- **Scope a live change**: a product in use gets a fix, an upgrade (component, library, platform or model), a configuration or data change, a migration, a retirement or a re-certification.

A live change's scope feeds a release plan, and each plan ends with the traceability check.

The release test plan must agree with the product test strategy (TM-RULE-004); writing or changing the strategy belongs to the test-strategy skill.

Read the **Organisation values** in the agent instructions for the risk bands, the delivery process and its checkpoints, the tools and the roles. Where the organisation layer of a bundle covers a step, follow it.

## Plan release testing

**Inputs.** The release scope (work items or a release version); the agreed product test strategy and its version; the product risk register; environments and versions; the people available. A tester writes the plan (TM-ROLE-002) and the role the organisation names approves it, usually the Test Lead (TM-ROLE-001).

1. **Confirm the strategy.** Find the agreed version of the product test strategy.
2. **Fill every field** of [references/release-test-plan.md](references/release-test-plan.md) (TM-TMPL-003, TM-ACT-007):
   - **Product test strategy:** a link to the strategy version that applies.
   - **Scope:** the work items in the release. List anything excluded, with its reason.
   - **Risks touched:** the risk IDs the scope touches, with each rating and whether it is inherent or residual (TM-RULE-003). Put the top bands first. If the organisation also records these risks in a RAID log, show the RAID ID.
   - **Release-level testing:** only what needs the integrated release: end-to-end regression, system and acceptance testing, release-level exploratory sessions, and the non-functional testing the strategy requires. Story-level testing happens in flow under the Definition of Done (TM-PRAC-003). Group release-level tests into test sets by feature area.
   - **Environments and versions:** where each kind of testing runs, and the product, data, configuration and model versions.
   - **Exit criteria:** copy them from the strategy and write each one so it can be answered yes or no (TM-RULE-009). Map each to a release checkpoint criterion, the Definition of Done or a required pipeline check. Note which ones the pipeline enforces.
   - **Schedule and people:** schedule against the checkpoints of the delivery process. If teams work in flow, not sprints, don't schedule by sprint.
   - **Dependencies:** what outside the team the testing relies on (a platform team, a content owner or subject matter expert, a supplier model).
   - **Estimate:** add the range from the estimating branch below.
3. **Order by risk.** Plan the testing for the higher-rated risks earlier and more thoroughly. Take each priority from the risk rating unchanged (DS-RULE-006, DS-HEUR-001). Say how much more in proportion to the risk; don't set a quota.
4. **Link** the test plan to the work items, tests and test runs, so coverage and progress report from the test management tool (TM-ACT-007, TM-RULE-006).
5. **Agreement check** (TM-RULE-004). Compare risks, test levels and types, environments and exit criteria with the strategy. List each difference as recorded tailoring (cite the record) or as a finding. You may propose a tailoring reason; the user names the approver.
6. **Traceability.** Run the check below on the draft plan.
7. **Revisit** the plan whenever the release scope changes (TM-ACT-007).

**Done when:**

- every template field has content or is marked not applicable with a reason;
- every in-scope work item and every top-band risk it touches is in the plan;
- every exit criterion can be answered yes or no and traces to the strategy;
- every difference from the strategy is recorded tailoring or a listed finding;
- every open decision names the role that owns it.

**Output.** The test plan fields as a table, the links to create, the agreement findings, the traceability result and the decisions for people.

**Stop and ask** when:

- there is no agreed product test strategy;
- the release scope is unknown;
- the plan needs something the strategy doesn't allow, and there's no tailoring record.

## Check risk-to-test traceability

This checks the strategy and the release, risk by risk (TM-AT-005, TM-AC-004, TM-AC-007). For a review of individual test cases or feature files, use the test-design-review skill.

**Inputs.** A risk register extract (risk ID, rating, inherent or residual); the product test strategy (its risks section); the release's test plan with its tests, test runs, requirement links and labels.

1. **Rating basis.** Use the top bands the organisation defines (TM-DEC-003). If the strategy relies on residual ratings and the register has none, stop; inherent ratings can't stand in for them.
2. **Match** each top-band risk by risk ID. Where an ID is missing, a close description match is allowed, marked uncertain.
3. **Strategy** (TM-AC-004). For each risk, record whether it appears in the strategy with a named test response, and whether the strategy lists the risks highest-rated first. Presence only: adequacy is the Test Lead's call.
4. **Tests and results** (TM-AC-007, TM-RULE-006). For each risk, record:
   - the tests that carry its risk ID and a requirement key (DS-TMPL-002);
   - whether those tests are in the release's test plan;
   - whether each result is linked to the release through a test run;
   - whether each failed result links to a defect or records a reason.
5. **Coverage kinds.** Where the organisation sets the coverage it expects for each rating, note which kinds are linked. Report presence only.
6. **Work items.** Confirm that each in-scope work item links to at least one test and carries a risk ID.
7. **Coverage matrix.** Where the register has a coverage matrix, compare it with what the test management tool shows. Report each mismatch.

**Output.**

1. One row per top-band risk: risk ID, rating and basis exactly as the register records them, then a column for each check in steps 2–5, each met, partly met, not met or not applicable.
2. The in-scope work items with no linked test or no risk ID.
3. Coverage matrix mismatches.
4. The decisions for people: the adequacy of each test response (Test Lead), and any risk that looks mis-rated (the risk owner, TM-ROLE-004, with the Product Owner accountable).

**Done when** every top-band risk in the register has a row with every column filled, and every in-scope work item has been checked.

**Stop and ask** when residual ratings are needed but missing (step 1), or the register uses another scale.

## Estimate testing effort

**Inputs.** The scope; board history for similar items; the views of the people doing the work; the strategy or plan (TM-ACT-012).

1. **Use more than one angle** and compare: history, judgement from the people doing the work, and a work breakdown.
2. **Forecast from history first.** In flow (Kanban), use throughput and cycle time, giving a range with a probability, such as "85% of items finish within eight days". In sprints, use velocity with its spread.
3. **Include the work that is easy to forget:** test data, environment set-up, automation maintenance, regression (broad for a model or platform change), defect retesting, re-running evaluation suites, and reporting and readiness evidence.
4. **State** the assumptions, the uncertainty and the data you used. Label any figure you inferred as inferred. Use only history the user supplies.
5. **Consolidate** the estimate with the delivery plan held by the project manager or delivery lead (TM-ROLE-003).
6. **Say when to revisit** the estimate: as actuals come in, and when the scope changes.

**Done when** the estimate gives a range with a probability or confidence, shows at least two angles compared, lists every easy-to-forget item as included or excluded, states its assumptions, and is placed in the test plan or the strategy.

**Stop and ask** when there's no history and no input from the people doing the work. Ask for one of them rather than give a single number.

## Scope testing for a live change or re-certification

**Process first.** Find the path the organisation's change and release process sets for a change to a live product, including re-certification after a model change or model end of life. TM-ACT-013 scopes the testing either way.

**Inputs.** The change description; the product risk register; traceability from risks and work items to tests; defect history; the current strategy; and the people who know the system.

1. **Assess the impact** (TM-ACT-013): the parts, integrations and risks the change touches, and any new risks. Use the register, the risk-ID and requirement-key links on tests, and the product team. List new risks or rating changes as proposals for the risk owner (product-risk-assessment skill).
2. **Scope the testing of the change itself**, plus any retesting of fixed defects. Retesting (the failed test plus any better new tests) is separate from regression (DS-ACT-009).
3. **Scope regression** by weighing these factors (TM-HEUR-003):
   - change impact, direct and through dependencies;
   - the risk ratings in the affected areas;
   - defect history: areas with past severe defects regress more often;
   - automation: the fast automated suite runs in full on every change, so scoping matters most for manual and slow tests.

   When a component the product depends on is replaced, such as a model, library or platform, plan broad regression, because behaviour can change in ways the change description doesn't predict. For a model change, rerun the existing evaluation and red-team regression suites linked to top-band risks. Designing new evaluations is outside this skill.
4. **Select the regression tests** using one or more approaches in [references/regression-selection.md](references/regression-selection.md) (DS-ACT-009). Read it whenever running every existing test isn't practical. Order the selection by risk rating, highest first (DS-RULE-006, DS-HEUR-001).
5. **Set the depth** from the product's risk tier (its highest rating) and the tailoring rules in the organisation test strategy and the product strategy (TM-ACT-013).
6. **Flag a strategy update** if the change alters the product's risks or approach. A changed strategy needs approval again; use the test-strategy skill.
7. **Hand the scope to the plan.** The recorded scope feeds the release test plan (TM-ACT-007).

**Done when:**

- every risk the change touches is listed with its rating;
- every new or changed risk is listed as a proposal;
- the change tests, retests and regression selection are each recorded with the reason they were chosen;
- broad regression is planned for any replaced dependency, or its absence is justified;
- the process path and any strategy update are stated.

**Output.** A recorded test scope covering each Done-when item, with a one-paragraph change summary and the regression approach used.

**Stop and ask** when:

- the change description doesn't say what changed;
- the register or the risk-to-test links are too incomplete to trace the impact; report the gap.
