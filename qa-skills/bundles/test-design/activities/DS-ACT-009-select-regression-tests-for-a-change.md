---
type: activity
id: DS-ACT-009
title: Select regression tests for a change
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: high
sources:
- id: DS-SRC-007
  reference: 2.2 Risk Control
- id: DS-SRC-002
  reference: 4.4.6 Retesting and regression testing
related:
- DS-HEUR-001
- DS-RULE-002
---

# Select regression tests for a change

**Who.** The tester.

**When.** For each change, where running every existing test isn't practical.

**What.** Choose regression tests using one or more of:

| Approach | Selects |
|---|---|
| Impact analysis | Tests that exercise the parts the change touched, ideally from tool data on what each test executes |
| Risk-based | Tests traced to the highest-rated risks in the affected areas |
| Traceability | Tests linked to requirements or acceptance criteria the change affects, directly or indirectly |
| History-based | Tests that have found defects before, or were sensitive to similar changes; plus some not run for a long time |
| Coverage-based | A small set of tests that together give the most coverage |
| Operational profile | Tests of the most common and most critical ways the product is used |

Combine approaches, and after each cycle check which selections found defects; keep what works.

**Retesting** (confirming a fix) is separate: rerun the test that failed, plus any new tests that better cover the fix.
