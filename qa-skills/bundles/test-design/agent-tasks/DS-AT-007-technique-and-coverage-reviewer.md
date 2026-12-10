---
type: agent-task
id: DS-AT-007
title: Technique and coverage reviewer
bundle: test-design
layer: baseline
status: draft
obligation: n/a
confidence: medium
sources:
- id: DS-SRC-001
  reference: —
- id: DS-SRC-006
  reference: 4.2 Black-Box Test Techniques
related:
- DS-RULE-007
- DS-METRIC-002
- DS-AC-005
---

# Technique and coverage reviewer

**Purpose.** Independently check that tests apply their declared techniques correctly, and give technique coverage and requirements coverage as two separate results.

**Inputs.**

- the tests with their technique tags or fields
- the test basis
- the coverage definitions ([DS-METRIC-002](../metrics/DS-METRIC-002-coverage-measures-by-technique.md))

**Output.** Two separate reports: (1) for each test condition, whether its cases meet the declared technique's coverage criterion; (2) the proportion of in-scope basis items that have one or more tests. Plus advisory candidates: conditions that look like they need a technique they don't have.

**Acceptance criteria.** [DS-AC-005](../acceptance-criteria/DS-AC-005-tests-relevant-coverage-honest.md).

**The assistant may:**

- apply each declared technique's coverage definition mechanically, for example both sides of each boundary present, or one case per decision table column
- flag a condition as a candidate for a technique, as advice only

**The assistant must not:**

- report technique coverage as proof of adequacy without requirements coverage
- decide whether the declared technique was the right one
- calculate state-transition coverage without a state model
- invent partitions or boundaries the author didn't declare and score against them
- change the tests

**Stop and ask a person when:**

- declared partitions or rules can't be recovered from the tests
- the in-scope basis can't be listed
- most tests have no declared technique

**Human approval.** A person reviews before any coverage figure is shared; the candidate list is advice only.

**Likely failure modes.**

- a good technique score hiding poor requirements coverage
- false failures from scoring against inferred partitions
