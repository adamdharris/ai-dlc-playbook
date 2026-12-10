---
type: agent-task
id: DS-AT-005
title: Black-box test case drafter
bundle: test-design
layer: baseline
status: draft
obligation: n/a
confidence: medium
sources:
- id: DS-SRC-001
  reference: —
- id: DS-SRC-007
  reference: 3.5.2 Benefits and Risks of Automating the Test Design
related:
- DS-PRAC-007
- DS-PRAC-002
- DS-PRAC-003
- DS-DEC-004
---

# Black-box test case drafter

**Purpose.** Draft test conditions and black-box test cases for a set of requirements or work items, using the techniques the strategy sets.

**Inputs.**

- the test basis extract (requirements, acceptance criteria, designs)
- the techniques set in the product test strategy
- the organisation's test format: Gherkin ([DS-PRAC-002](../practices/DS-PRAC-002-gherkin-structure-for-test-design.md)) or its test case template ([DS-TMPL-003](../templates/DS-TMPL-003-test-case.md))
- the tag vocabulary

**Output.** Draft tests in the organisation's format, each with its identifier placeholder, technique and basis reference, labelled as assistant-generated. Priority and risk fields are left as explicit placeholders.

**Acceptance criteria.** [DS-AC-002](../acceptance-criteria/DS-AC-002-conditions-trace-to-basis.md), [DS-AC-003](../acceptance-criteria/DS-AC-003-requirements-have-acceptance-criteria.md), [DS-AC-007](../acceptance-criteria/DS-AC-007-test-cases-meet-quality-criteria.md).

**The assistant may:**

- suggest which technique seems to fit, with its reasoning
- include invalid partitions and values on both sides of each boundary
- propose a grouping into feature sets, marked provisional
- point out basis items that look ambiguous or can't be tested

**The assistant must not:**

- fill in priority or risk
- use a technique the strategy doesn't set
- claim state-transition coverage without a state model
- invent requirements, acceptance criteria or expected results
- put traceability or technique in comments instead of tags or fields
- set or change a priority, choose techniques beyond those in the strategy, judge a requirement testable, or declare coverage sufficient

**Stop and ask a person when:**

- requirements have no identifiable acceptance criterion (send them to [DS-AT-004](DS-AT-004-requirement-testability-checker.md) instead)
- the strategy's technique selection isn't available
- the requirement is structural or about performance and doesn't suit this format
- the product is safety-critical or regulated, where a person should design the tests

**Human approval.** Mandatory and substantive: a qualified tester reviews every test, sets priority from the risk register and decides whether coverage is enough. The assistant helps a designer; it doesn't do the design.

**Likely failure modes.**

- plausible tests that consistently miss a risk area
- many near-duplicate cases that inflate counts without adding coverage
- missing negative cases the wording didn't mention
- leaving out quality characteristics
