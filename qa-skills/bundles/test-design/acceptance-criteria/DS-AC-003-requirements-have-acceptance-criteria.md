---
type: acceptance-criterion
id: DS-AC-003
title: Referenced requirements have acceptance criteria
bundle: test-design
layer: baseline
status: draft
obligation: mandatory
confidence: high
sources:
- id: DS-SRC-006
  reference: 4.5.2 Acceptance Criteria
related:
- DS-RULE-003
- DS-AT-004
---

# Referenced requirements have acceptance criteria

**Criterion.** Every requirement used as a test condition has an identifiable acceptance criterion, or a test-basis issue has been raised and the affected tests are marked blocked.

**Applies to.** Test design and its test basis.

**Evaluation.** Mixed: detection is deterministic ([DS-AT-004](../agent-tasks/DS-AT-004-requirement-testability-checker.md)); resolving is a business decision.

**Evidence.** For each referenced requirement, its criterion or the issue raised.

**Fails when.** A requirement without a criterion and with no issue raised.
