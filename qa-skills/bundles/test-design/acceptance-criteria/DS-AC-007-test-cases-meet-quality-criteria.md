---
type: acceptance-criterion
id: DS-AC-007
title: Test cases meet the quality criteria
bundle: test-design
layer: baseline
status: draft
obligation: mandatory
confidence: high
sources:
- id: DS-SRC-007
  reference: 1.3.2 Quality Criteria for Test Cases
related:
- DS-ACT-005
- DS-CHK-001
---

# Test cases meet the quality criteria

**Criterion.** Test cases are correct, feasible, necessary, understandable, traceable, consistent, precise, complete (including test data and a clear expected result) and concise.

**Applies to.** Test cases before they are relied on.

**Evaluation.** Judgement, using [DS-CHK-001](../templates/DS-CHK-001-test-design-review-checklist.md).

**Evidence.** Review record.

**Fails when.** A test case that is ambiguous, duplicates another, has no clear expected result, or can't be run.
