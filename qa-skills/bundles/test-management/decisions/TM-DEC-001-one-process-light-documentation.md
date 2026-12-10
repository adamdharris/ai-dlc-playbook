---
type: decision
id: TM-DEC-001
title: One test management process for every delivery style, documented where the information already lives
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: high
sources:
- id: TM-SRC-002
  reference: 4.2.5 Testing in development and maintenance life cycles; 4.3.3 Documentation requirements
- id: TM-SRC-003
  reference: 4.1.3 Tailored conformance
- id: TM-SRC-004
  reference: Annexes B to R (example documents)
- id: TM-SRC-010
  reference: 2.2 Process Area 2.2 Test Planning
- id: TM-SRC-007
  reference: 1.2.3 Test Management in a Hybrid Software Development Model; 1.2.4 Test Management Activities for Various Software Development Lifecycle Models
related:
- TM-PROC-002
- TM-TMPL-001
- TM-PRAC-005
---

# One test management process for every delivery style, documented where the information already lives

**Decision.** The bundle describes one set of test management processes: product risk assessment, strategy and planning, monitoring and control, and completion. It applies them whether an organisation delivers in phases, in iterations or in continuous flow. What changes with the delivery style is how often each activity happens and where its output is recorded, not whether it happens.

**Documentation.** Each information item the test documentation standard describes (test plan, status report, completion report) is recorded where the organisation already keeps that information, rather than in a separate document produced only for testing. For example:

- the product test strategy is a short page, updated for each release;
- the release test plan is held in the test management tool;
- test status comes from live dashboards;
- completion evidence is the summary assembled for the release decision.

The standard allows this: its information items can be combined, split or held in tools, provided the content is there and any tailoring is recorded.

**Why.** Continuous delivery needs the same risk-based thinking as phased delivery, but separate documents produced at phase ends go stale and duplicate what the tools already show.

**Organisation values.** Where each item is held is recorded in the organisation layer.

**See also.** [TM-PRAC-005](../practices/TM-PRAC-005-light-current-test-documentation.md)
