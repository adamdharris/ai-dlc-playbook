---
type: process
id: TM-PROC-003
title: Test monitoring and control in flow
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-002
  reference: 3.113 test monitoring and control process; 4.3.7 Test metrics; 4.6 Communication and reporting
- id: TM-SRC-003
  reference: 7.3 Test monitoring and control process
- id: TM-SRC-008
  reference: 5.3 Test monitoring, test control and test completion
- id: TM-SRC-009
  reference: PA 2.3 Test Monitoring and Control
- id: TM-SRC-011
  reference: 2.3 Test Monitoring and Control
- id: TM-SRC-012
  reference: Actively Managing Items in a Workflow; Flow Metrics
- id: TM-SRC-007
  reference: 1.1.2 Test Monitoring and Control Activities; 2.1.2 Monitoring, Control and Completion
related:
- TM-ACT-008
- TM-ACT-009
- TM-ACT-010
- TM-PROC-002
- TM-PROC-004
- TM-PRAC-004
- TM-TMPL-004
- TM-RULE-008
---

# Test monitoring and control in flow

**Purpose.** Know at any time how testing is progressing and what it shows about product quality, and act early when either drifts from what was planned.

**Activities.**

1. **Monitor** progress and quality against the strategy and the release plan ([TM-ACT-008](../activities/TM-ACT-008-monitor-test-progress-and-quality.md)).
2. **Control:** decide and act on deviations, by replanning, escalating or recording an accepted risk ([TM-ACT-009](../activities/TM-ACT-009-act-on-deviations.md)).
3. **Report** status to the people who need it, in the form they use ([TM-ACT-010](../activities/TM-ACT-010-report-test-status.md)).

**What is monitored.** Monitoring covers two kinds of measure:

- **Progress and flow:** tests designed and run against plan, work items waiting for testing, blocked tests, the age of work in progress, and how long items take to pass through testing.
- **Quality:** pass and fail results, open defects by severity and age, risk coverage, and how many defects escape to later stages or to users.

**In continuous flow.** Monitoring is continuous, not a weekly event. The main sources are the work board, the test management tool and the pipeline results. Control usually happens at the board, for example by swarming on blocked testing or limiting new work until testing catches up. It also happens at the organisation's decision points, where a release can be held until its criteria are met.

**Outputs.** Current test status for every audience; control actions and their reasons; inputs to completion ([TM-PROC-004](TM-PROC-004-test-completion-and-release-evidence.md)).

**Organisation values.** Reporting audiences and cadence; the tools that provide the measures; the decision points.

**See also.** [TM-PRAC-004](../practices/TM-PRAC-004-flow-measures-for-testing.md), [TM-TMPL-004](../templates/TM-TMPL-004-test-status-summary.md), [TM-RULE-008](../rules/TM-RULE-008-status-visible-completion-evidence.md)
