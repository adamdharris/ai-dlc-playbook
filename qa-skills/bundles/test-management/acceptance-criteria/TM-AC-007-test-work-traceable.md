---
type: acceptance-criterion
id: TM-AC-007
title: Test work is traceable
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-008
  reference: 1.4.4 Traceability between the Test Basis and Testware
related:
- TM-RULE-006
---

# Test work is traceable

**Criterion.** In the organisation's tools, each in-scope work item links to its tests, each top-band risk links to tests that address it, each test result is linked to the release it was run for, and each failed result links to a defect where one was raised ([TM-RULE-006](../rules/TM-RULE-006-test-work-traceable.md)).

**Applies to.** A release, before its release decision.

**Evaluation.** Deterministic for link presence, using a report from the tools.

**Evidence.** A traceability report for the release.

**Fails when.** An in-scope work item or a top-band risk has no linked test, or a failed result has neither a defect nor a recorded reason.
