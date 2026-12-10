---
type: practice
id: DS-PRAC-003
title: Gherkin patterns by technique
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: medium
sources:
- id: DS-SRC-001
  reference: —
- id: DS-SRC-009
  reference: Scenario Outline; Examples
related:
- DS-PRAC-002
- DS-TECH-006
- DS-TECH-011
---

# Gherkin patterns by technique

How each technique fits Gherkin, and where it doesn't:

| Technique | Fit | Pattern |
|---|---|---|
| Equivalence partitioning, boundary value analysis, domain testing | Good | A `Scenario Outline` with one `Examples` row per partition, boundary value or domain point |
| Decision table testing | Good | One `Examples` row per decision table column |
| Combinatorial testing | Good | One `Examples` row per generated combination; keep the generator's model with the tests |
| Scenario-based testing | Good | One `Scenario` per path: main, extensions, exceptions |
| CRUD testing | Fair | Scenarios per entity lifecycle; the CRUD matrix stays a separate model |
| State transition testing | Partial | Transitions as scenarios, but the state model must be kept separately; coverage comes from the model, not the scenarios ([DS-TECH-006](../techniques/DS-TECH-006-state-transition-testing.md)) |
| Metamorphic testing | Partial | Source and follow-up inputs in `Examples`, with the relation as the `Then` |
| Error guessing, checklist-based | Usable | Scenarios tagged with the technique; the fault hypothesis or checklist item noted |
| Statement and branch testing | Not applicable | Unit tests in code ([DS-TECH-011](../techniques/DS-TECH-011-statement-and-branch-testing.md)) |
| Exploratory testing | Not applicable | Charters and session sheets |

**Watch for** scenarios that look like coverage without being it: many near-identical `Examples` rows, or a set of transition scenarios presented as state coverage.
