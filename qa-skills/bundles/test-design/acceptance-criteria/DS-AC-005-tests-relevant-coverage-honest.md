---
type: acceptance-criterion
id: DS-AC-005
title: Tests are relevant and coverage is reported honestly
bundle: test-design
layer: baseline
status: draft
obligation: mandatory
confidence: high
sources:
- id: DS-SRC-006
  reference: 4.1 Test Techniques Overview
related:
- DS-RULE-007
- DS-AT-007
---

# Tests are relevant and coverage is reported honestly

**Criterion.** Every test case serves an identifiable test objective, and every technique coverage figure states its criterion and is shown next to requirements coverage.

**Applies to.** Test design and any coverage report.

**Evaluation.** Mixed ([DS-AT-007](../agent-tasks/DS-AT-007-technique-and-coverage-reviewer.md)).

**Evidence.** Objective-to-test traceability; the coverage report.

**Fails when.** A test with no objective, or a technique coverage figure presented without its criterion or without requirements coverage.
