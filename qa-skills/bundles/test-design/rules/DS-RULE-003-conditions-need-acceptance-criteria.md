---
type: rule
id: DS-RULE-003
title: Test conditions need an identifiable acceptance criterion; untestable items are raised
bundle: test-design
layer: baseline
status: draft
obligation: mandatory
confidence: high
sources:
- id: DS-SRC-006
  reference: 4.5.2 Acceptance Criteria
- id: DS-SRC-007
  reference: 5.1 Defect Prevention Practices
- id: DS-SRC-001
  reference: —
related:
- DS-ACT-001
- DS-AC-003
- DS-AT-004
---

# Test conditions need an identifiable acceptance criterion; untestable items are raised

A requirement used as a test condition must have an identifiable acceptance criterion: some way to tell whether it has been met. Where it hasn't, the tester raises it through the organisation's route for test-basis issues, and marks the affected tests as blocked, rather than inventing an expected result and designing around the gap.

**Why.** This makes test design an early detector of requirements defects. A requirement no one can test usually can't be built correctly either.

**Evaluation.** Detecting a missing criterion is deterministic; resolving it is a business decision ([DS-AC-003](../acceptance-criteria/DS-AC-003-requirements-have-acceptance-criteria.md)).

**Organisation values.** The route for raising a test-basis issue, and how blocked tests are marked.
