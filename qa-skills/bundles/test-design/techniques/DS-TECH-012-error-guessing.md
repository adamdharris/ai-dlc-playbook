---
type: technique
id: DS-TECH-012
title: Error guessing
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: high
sources:
- id: DS-SRC-006
  reference: 4.4.1 Error Guessing
- id: DS-SRC-005
  reference: 5.4.1 Error guessing
- id: DS-SRC-002
  reference: 4.4.5.3 Attacks
related:
- DS-TECH-013
- DS-HEUR-002
---

# Error guessing

**Category.** Experience-based.

**Method.** Use knowledge of how software typically fails to anticipate defects, list them, and design tests to expose them. A **fault attack** is the methodical form: build a list of possible defects and failures, then attack each one.

**Draw on** the product's defect history, similar products, common developer mistakes (wrong boundaries, unhandled empty input, poor error handling, concurrency problems) and general knowledge of why software fails.

**Value.** Finds defects that systematic techniques miss, especially when applied after them ([DS-HEUR-002](../practices/DS-HEUR-002-experience-complements-systematic.md)). Effectiveness depends heavily on the tester's experience, so it needs skill and training, not less.
