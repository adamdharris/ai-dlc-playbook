---
type: decision
id: DS-DEC-003
title: Organisation-specific values are read from the organisation layer
bundle: test-design
layer: baseline
status: draft
obligation: mandatory
confidence: high
sources:
- id: DS-SRC-001
  reference: —
related:
- DS-DEC-002
---

# Organisation-specific values are read from the organisation layer

**Decision.** The baseline never fixes a value that differs between organisations. Where a concept needs one, the organisation records it as a decision in its organisation layer. The values this bundle reads are:

| Value | Used by |
|---|---|
| The product risk register and its rating scale, from which test condition priority comes | [DS-ACT-003](../activities/DS-ACT-003-set-priority-from-product-risk.md) |
| How tests are represented, including whether Gherkin is used | [DS-DEC-002](DS-DEC-002-gherkin-recommended-not-required.md) |
| The identification scheme and tag values for test conditions and test cases | [DS-ACT-002](../activities/DS-ACT-002-identify-and-group-test-conditions.md) |
| Where test design is held: test management tool, repository, wiki | [DS-DEC-001](DS-DEC-001-test-design-lives-in-tools.md) |
| The route for raising a test-basis issue, such as an untestable requirement | [DS-ACT-001](../activities/DS-ACT-001-establish-test-basis-and-oracle.md) |
| The rules for using AI assistants in test design | [DS-DEC-004](DS-DEC-004-assistants-draft-people-decide.md) |

If the organisation also uses the test management bundle, the values are the same and need only be recorded once.
