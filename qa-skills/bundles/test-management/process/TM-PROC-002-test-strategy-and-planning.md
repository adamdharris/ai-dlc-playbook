---
type: process
id: TM-PROC-002
title: Test strategy and planning
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-002
  reference: 4.2.1 General; 4.2.7 Test strategy contents; 4.3.1.4 Test management processes; 4.3.1.6.3 Test management level instantiation
- id: TM-SRC-003
  reference: 7.2 Test strategy and planning process
- id: TM-SRC-004
  reference: 7.2 Test plan; 6.3 Organizational test practices
- id: TM-SRC-008
  reference: 5.1 Test planning
- id: TM-SRC-009
  reference: PA 2.1 Test Policy and Strategy; PA 2.2 Test Planning
- id: TM-SRC-007
  reference: 1.1.1 Test Planning Activities; 1.4 The Project Test Strategy
related:
- TM-PROC-001
- TM-ACT-005
- TM-ACT-006
- TM-ACT-007
- TM-ACT-012
- TM-TMPL-001
- TM-DEC-001
- TM-GLOSS-002
- TM-TMPL-006
- TM-TMPL-003
- TM-RULE-004
- TM-RULE-005
- TM-CTRL-001
---

# Test strategy and planning

**Purpose.** Decide how a product will be tested, at a level of detail that suits each audience, and agree it with the people who depend on the testing.

**Three levels.** The test documentation standard calls all of these test plans ([TM-GLOSS-002](../glossary/TM-GLOSS-002-test-strategy-and-test-plan.md)); the bundle uses the names below.

| Level | What it decides | How often | Where it's held |
|---|---|---|---|
| Organisation test strategy | Practices every product follows: test levels and types, entry and exit criteria, tools, evidence, tailoring rules | Standing; reviewed when practice changes | One controlled document |
| Product test strategy | How one product is tested: risks addressed, approach, environments, criteria, tailoring ([TM-TMPL-001](../templates/TM-TMPL-001-product-test-strategy.md)) | Agreed before build starts; updated for each release | A short page per product |
| Release test plan | What is tested for one release: scope, environments, exit criteria, schedule | Each release | The test management tool |

Each level must agree with the one above it. Departures are recorded as tailoring.

**Activities.**

1. Understand the context: the product's purpose, users, architecture, constraints and the risk assessment ([TM-PROC-001](TM-PROC-001-product-risk-assessment-for-testing.md)).
2. Decide the approach for each top-band risk and for the product as a whole: test levels, test types, techniques, automation, independence and regression ([TM-ACT-005](../activities/TM-ACT-005-write-product-test-strategy.md)).
3. Estimate the effort and identify the people, environments and data needed ([TM-ACT-012](../activities/TM-ACT-012-estimate-testing-effort.md)).
4. Record the strategy, walk through it with the people who rely on it, and get it approved ([TM-ACT-006](../activities/TM-ACT-006-agree-product-test-strategy.md)).
5. For each release, plan the release testing ([TM-ACT-007](../activities/TM-ACT-007-plan-release-testing.md)).
6. Revise the strategy or plan when monitoring shows it no longer fits ([TM-PROC-003](TM-PROC-003-test-monitoring-and-control-in-flow.md)).

**Separately managed testing.** Where a test level or test type has its own manager and plan, for example performance or security testing, the same processes are applied to it separately, under the product strategy.

**In continuous flow.** Strategy and planning aren't a phase. The product test strategy is agreed once and kept current; much of the detailed planning happens as each work item is refined, through its acceptance criteria and the tests agreed for it ([TM-DEC-001](../decisions/TM-DEC-001-one-process-light-documentation.md)).

**Organisation values.** The decision point at which the product test strategy is agreed; who approves it; risk tiers and their tailoring.

**See also.** [TM-TMPL-006](../templates/TM-TMPL-006-organisation-test-strategy.md), [TM-TMPL-003](../templates/TM-TMPL-003-release-test-plan.md), [TM-RULE-004](../rules/TM-RULE-004-test-strategy-levels-agree.md), [TM-RULE-005](../rules/TM-RULE-005-tailoring-recorded-and-approved.md), [TM-CTRL-001](../controls/TM-CTRL-001-approval-of-product-test-strategy.md)
