---
type: acceptance-criterion
id: DS-AC-002
title: Every test condition traces to the test basis
bundle: test-design
layer: baseline
status: draft
obligation: mandatory
confidence: high
sources:
- id: DS-SRC-006
  reference: 1.4.4 Traceability between the Test Basis and Testware
related:
- DS-RULE-002
- DS-AT-002
---

# Every test condition traces to the test basis

**Criterion.** Each test condition points to the basis items it covers, and no in-scope basis item is left without a test condition.

**Applies to.** Test design for a work item, feature or release.

**Evaluation.** Deterministic ([DS-AT-002](../agent-tasks/DS-AT-002-traceability-and-coverage-validator.md)).

**Evidence.** Traceability report in both directions.

**Fails when.** A condition with no basis reference, or an in-scope basis item with no condition.
