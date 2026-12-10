---
type: practice
id: DS-PRAC-002
title: Gherkin structure for test design
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: high
sources:
- id: DS-SRC-009
  reference: Keywords (Feature, Rule, Example, Background, Scenario Outline, Examples); Step Arguments
- id: DS-SRC-001
  reference: —
related:
- DS-DEC-002
- DS-GLOSS-011
- DS-TMPL-002
---

# Gherkin structure for test design

Where tests are written in Gherkin ([DS-DEC-002](../decisions/DS-DEC-002-gherkin-recommended-not-required.md)), use its structure to carry the test design:

| Gherkin | Test design |
|---|---|
| `Feature` (one per file) | Feature set, with its objective and scope in the description |
| `Rule` | A business rule within the feature, grouping the scenarios that illustrate it |
| `Scenario` or `Scenario Outline` | Test condition |
| `Examples` row | Test case: one coverage item, such as a boundary value or a decision table column |
| `Background` | Shared preconditions; keep it short |
| Tags (`@...`) | Identifiers, traceability, risk, priority and technique ([DS-TMPL-002](../templates/DS-TMPL-002-test-design-tag-vocabulary.md)) |
| Comments (`#`) | The tester's reasoning only; never identifiers or traceability, which tools can't read from comments |

**Counting.** Test condition coverage counts scenarios; technique coverage counts `Examples` rows within a scenario. A scenario without `Examples` is one condition with one test case.

**Style.** `Given` sets the context, `When` the event, `Then` an observable outcome. Keep scenarios to a few steps, in the language the business uses.
