---
type: activity
id: DS-ACT-005
title: Design test cases
bundle: test-design
layer: baseline
status: draft
obligation: mandatory
confidence: high
sources:
- id: DS-SRC-007
  reference: 1.3.1 High-Level Test Cases and Low-Level Test Cases; 1.3.2 Quality Criteria for Test Cases
- id: DS-SRC-004
  reference: 8.3 Test case specification
- id: DS-SRC-006
  reference: 4.1 Test Techniques Overview
related:
- DS-ACT-004
- DS-GLOSS-003
- DS-TMPL-003
- DS-AC-007
---

# Design test cases

**Who.** The tester.

**What.**

- Apply the chosen technique to each test condition: build its model, identify the **coverage items** (partitions, boundaries, rules, transitions, scenarios) and design test cases that cover them ([DS-GLOSS-005](../glossary/DS-GLOSS-005-coverage-item-and-coverage.md)).
- Start with **high-level test cases**: what is tested and the kind of input and expected result, without concrete values. Refine them into **low-level test cases** with concrete preconditions, inputs, expected results and postconditions when the data is known, often during implementation ([DS-GLOSS-003](../glossary/DS-GLOSS-003-test-case.md)).
- Keep test cases small and focused on a few coverage items. Separate test data from test steps.
- Check each case against the quality criteria: correct, feasible, necessary, understandable, traceable, consistent, precise, complete and concise ([DS-AC-007](../acceptance-criteria/DS-AC-007-test-cases-meet-quality-criteria.md)).
- Record the case in the organisation's format: in the test management tool ([DS-TMPL-003](../templates/DS-TMPL-003-test-case.md)), or as a Gherkin scenario where the organisation uses one ([DS-DEC-002](../decisions/DS-DEC-002-gherkin-recommended-not-required.md)).

**Output.** Test cases that cover the chosen coverage items, each traceable to its condition.
