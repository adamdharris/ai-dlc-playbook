---
type: activity
id: TM-ACT-012
title: Estimate testing effort
bundle: test-management
layer: baseline
status: draft
obligation: recommended
confidence: medium
sources:
- id: TM-SRC-002
  reference: 4.5 Project management and testing
- id: TM-SRC-008
  reference: 5.1.4 Estimation techniques
- id: TM-SRC-007
  reference: 2.2 Test Estimation
- id: TM-SRC-012
  reference: Defining and Visualizing the Workflow (service level expectation); Flow Metrics
related:
- TM-PROC-002
- TM-ACT-005
- TM-ROLE-003
---

# Estimate testing effort

**Who.** The test lead, with the testers who will do the work.

**When.** When the product test strategy is written, and when a release is planned.

**What.**

- Estimate from more than one angle and compare: history from similar work, expert judgement from the people doing it, and a breakdown of the work.
- In continuous flow, prefer forecasting from history: throughput (how many work items the team finishes in a period) and cycle time (how long each takes). These give a range with a probability, not a single number; a service level expectation such as "85% of items finish within eight days" is one form.
- Include the work that is easy to forget: test data, environment set-up, automation maintenance, regression, defect retesting, and reporting.
- State the assumptions and the uncertainty. Revisit the estimate as actuals come in.

Consolidate the test estimate with the delivery plan, so testing effort, risk analysis and schedule are planned with the rest of the work rather than separately.

**Output.** An estimate, with its assumptions and range, in the strategy or release plan.

**See also.** [TM-ROLE-003](../roles/TM-ROLE-003-project-manager-or-delivery-lead.md)
