---
type: activity
id: TM-ACT-005
title: Write or update the product test strategy
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-002
  reference: 4.2.4 Test approaches; 4.2.7 Test strategy contents
- id: TM-SRC-003
  reference: 7.2.4 Activities and tasks (test strategy and planning)
- id: TM-SRC-004
  reference: 7.2 Test plan
- id: TM-SRC-008
  reference: 5.1.1 Purpose and Content of a Test Plan; 5.1.3 Entry Criteria and Exit Criteria
- id: TM-SRC-007
  reference: 1.4.1 Choosing a Test Approach; 1.4.3 Definition of Test Objectives
related:
- TM-PROC-002
- TM-TMPL-001
- TM-ACT-003
- TM-ACT-006
- TM-RULE-003
- TM-RULE-005
- TM-RULE-009
- TM-HEUR-003
- TM-AT-005
---

# Write or update the product test strategy

**Who.** The test lead, with the testers and the product team.

**When.** Before build starts for a new product or significant capability; then for each release, and whenever monitoring shows the strategy no longer fits.

**What.** Complete the product test strategy template ([TM-TMPL-001](../templates/TM-TMPL-001-product-test-strategy.md)). In particular:

- Address every top-band risk with a named test response ([TM-ACT-003](TM-ACT-003-analyse-risks-owners-treatment.md)).
- Choose test levels, test types and techniques in proportion to risk, and say who owns each level.
- Say what is automated, where it runs, and what blocks a release.
- Include static testing (reviews and static analysis) as well as dynamic testing; it finds defects before there is anything to run.
- Set test completion criteria that match the chosen techniques, such as a coverage measure, so the team knows when enough testing has been done.
- Decide the degree of independence: who tests whose work, and where independent review is needed.
- Set entry and exit criteria, written as policies the team can check: what a work item needs before testing starts, what "done" includes, and what a release needs before it goes ahead.
- Identify the environments, data and tools needed, and how they differ from production.
- Record any tailoring of the organisation test strategy, with the reason and the approver.

**Decision prompts.** Which special tools or skills are needed? What will be measured, and at which level? How are versions of the product and test assets controlled? How many configurations need testing? How is regression scoped: by change impact, by defect severity, or by both? What happens to requirements that can't be tested? What constraints (people, environments, deadlines) limit the approach? Are reliability measures such as mean time between failures meaningful here ([TM-GLOSS-005](../glossary/TM-GLOSS-005-mtbf-and-software-reliability-engineering.md))?

**Output.** A draft product test strategy, ready to walk through ([TM-ACT-006](TM-ACT-006-agree-product-test-strategy.md)).

**See also.** [TM-RULE-003](../rules/TM-RULE-003-top-band-residual-risks-drive-approach.md), [TM-RULE-005](../rules/TM-RULE-005-tailoring-recorded-and-approved.md), [TM-RULE-009](../rules/TM-RULE-009-entry-exit-criteria-explicit-policies.md), [TM-HEUR-003](../practices/TM-HEUR-003-scope-regression-by-impact-and-severity.md), [TM-AT-005](../agent-tasks/TM-AT-005-risk-to-approach-traceability-checker.md)
