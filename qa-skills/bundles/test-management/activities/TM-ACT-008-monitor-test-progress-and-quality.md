---
type: activity
id: TM-ACT-008
title: Monitor test progress and product quality
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-002
  reference: 4.3.7 Test metrics
- id: TM-SRC-003
  reference: 7.3 Test monitoring and control process
- id: TM-SRC-008
  reference: 5.3.1 Metrics used in testing
- id: TM-SRC-012
  reference: Flow Metrics
- id: TM-SRC-007
  reference: 2.1.1 Metrics for Test Management Activities
related:
- TM-PROC-003
- TM-ACT-009
- TM-PRAC-004
---

# Monitor test progress and product quality

**Who.** The test lead; testers keep the data current.

**When.** Continuously, from the work board, the test management tool and the pipeline.

**What.** Compare actual progress and results with the strategy and release plan. Watch for:

- work items waiting for testing, and how long they've waited;
- tests blocked by environments, data or defects;
- tests not yet run against the release scope;
- failing tests, and new or ageing defects by severity;
- top-band risks without passing evidence;
- defects found late or by users, which suggest gaps in earlier testing.

Useful measures include residual risk (risks identified compared with risks treated), cumulative defects (opened compared with closed), coverage of requirements by executed tests, and defect detection percentage (defects found in testing compared with all defects found). Collect only measures that someone will use to make a decision.

**Output.** An up-to-date view of progress and quality, and a list of deviations that need a decision ([TM-ACT-009](TM-ACT-009-act-on-deviations.md)).

**Don't.** Count tests or defects without context. A rising defect count can mean better testing, not worse software; read measures together and with the people involved.

**See also.** [TM-PRAC-004](../practices/TM-PRAC-004-flow-measures-for-testing.md)
