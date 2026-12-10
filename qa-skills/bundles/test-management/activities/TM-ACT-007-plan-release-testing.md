---
type: activity
id: TM-ACT-007
title: Plan release testing
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-002
  reference: 4.3.2.3.2 Test plan
- id: TM-SRC-004
  reference: 7.2 Test plan
- id: TM-SRC-003
  reference: 7.2 Test strategy and planning process
- id: TM-SRC-008
  reference: 5.1.2 Tester's contribution to iteration and release planning
related:
- TM-PROC-002
- TM-ACT-005
- TM-ACT-011
- TM-TMPL-003
- TM-RULE-006
---

# Plan release testing

**Who.** The test lead, with the testers.

**When.** When the scope of a release is known, and whenever it changes.

**What.** Create the release test plan in the test management tool:

- **Scope:** the work items, features and fixes in the release, and the risks they touch.
- **Release-level testing:** the testing that needs the integrated release and can't be done item by item, such as end-to-end regression, system and acceptance testing, and the non-functional testing the strategy requires.
- **Environments and versions:** where each kind of testing runs, and the product, data and configuration versions to be used.
- **Exit criteria:** what the release needs before the release decision, taken from the product test strategy.
- **Schedule and people:** when release-level testing happens and who does it.

Link the plan to the work items and to the tests and runs it includes, so coverage and progress can be reported from the tool.

**Output.** A release test plan that monitoring ([TM-ACT-008](TM-ACT-008-monitor-test-progress-and-quality.md)) and completion ([TM-ACT-011](TM-ACT-011-prepare-completion-evidence.md)) can report against.

**See also.** [TM-TMPL-003](../templates/TM-TMPL-003-release-test-plan.md), [TM-RULE-006](../rules/TM-RULE-006-test-work-traceable.md)
