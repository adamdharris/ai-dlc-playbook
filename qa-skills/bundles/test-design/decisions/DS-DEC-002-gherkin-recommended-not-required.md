---
type: decision
id: DS-DEC-002
title: Gherkin is recommended, not required, for black-box test cases
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: high
sources:
- id: DS-SRC-009
  reference: Keywords; Step Arguments
- id: DS-SRC-006
  reference: 4.5.2 Acceptance Criteria; 4.5.3 Acceptance Test-driven Development (ATDD)
related:
- DS-GLOSS-011
- DS-PRAC-002
- DS-PRAC-003
---

# Gherkin is recommended, not required, for black-box test cases

**Decision.** For black-box test cases, the Gherkin format (`Given`, `When`, `Then`) is recommended. Each organisation decides whether to use it, and for which tests, and records the decision in its organisation layer.

**Why recommend it.** One well-structured form can serve as the acceptance criteria a team agrees, as a manual test, as the specification an automated test runs against, and as an import into test management tools that understand it.

**Where it doesn't fit.** White-box tests are written as code. State models, decision tables and other test models are kept as models, with scenarios derived from them. Exploratory testing uses charters and session sheets. See [DS-PRAC-003](../practices/DS-PRAC-003-gherkin-patterns-by-technique.md).

**Organisation values.** Whether Gherkin is used, for which tests, and how it is stored and imported.
