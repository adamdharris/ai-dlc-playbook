---
type: technique
id: DS-TECH-007
title: Scenario-based testing
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: high
sources:
- id: DS-SRC-007
  reference: 3.2.3 Scenario-Based Testing
- id: DS-SRC-005
  reference: 5.2.9 Scenario testing
related:
- DS-TECH-006
- DS-TECH-005
---

# Scenario-based testing

**Category.** Behaviour-based (black-box). Includes use case testing.

**Model.** Realistic sequences of actions through the product: an **activity diagram** of a workflow, or **use cases** with a main scenario (the "happy path"), extensions (other routes to the same goal) and exceptions (where the goal isn't reached). User stories, personas and user journey maps help find the scenarios worth testing.

**Coverage items.** The scenarios. Coverage = scenarios executed ÷ scenarios identified. Where the model has loops, test each loop zero times, once, a typical number of times and the maximum (simple loop coverage).

**Combine** with other techniques for the variables within a scenario, for example boundary values for an amount entered along the way.

**Applies** mainly in system and acceptance testing, as end-to-end tests from the user's point of view; also for integration protocols and for building operational profiles in non-functional testing.
