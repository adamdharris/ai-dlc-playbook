---
type: agent-task
id: DS-AT-001
title: Test design reviewer
bundle: test-design
layer: baseline
status: draft
obligation: n/a
confidence: medium
sources:
- id: DS-SRC-001
  reference: —
- id: DS-SRC-007
  reference: 1.3.2 Quality Criteria for Test Cases
related:
- DS-CHK-001
- DS-AC-007
---

# Test design reviewer

**Purpose.** Check a set of test conditions and test cases against the test design review checklist.

**Inputs.**

- the test conditions and cases (tool export or feature files)
- the review checklist ([DS-CHK-001](../templates/DS-CHK-001-test-design-review-checklist.md))
- the product test strategy
- the identification scheme and tag vocabulary

**Output.** The checklist with a result per row (met, partly met, not met, not applicable), the evidence found, and a list of rows not met.

**Acceptance criteria.** [DS-AC-007](../acceptance-criteria/DS-AC-007-test-cases-meet-quality-criteria.md).

**The assistant may:**

- treat information as present when it is held in a different place that clearly serves the purpose, such as tags instead of a field

**The assistant must not:**

- mark a judgement row met because something is present
- fail a row because a design specification document is missing; test design lives in the tools ([DS-DEC-001](../decisions/DS-DEC-001-test-design-lives-in-tools.md))
- set or change a priority, choose techniques beyond those in the strategy, judge a requirement testable, or declare coverage sufficient

**Stop and ask a person when:**

- the material isn't test design, for example it's an execution log
- most rows have no evidence, suggesting missing inputs

**Human approval.** A person reviews every row not met and every judgement row before findings are shared.

**Likely failure modes.**

- passing placeholder text
- sampling rows instead of checking them all
