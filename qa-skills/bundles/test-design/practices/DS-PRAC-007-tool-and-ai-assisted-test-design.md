---
type: practice
id: DS-PRAC-007
title: Tool-assisted and AI-assisted test design
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: high
sources:
- id: DS-SRC-007
  reference: 3.5.2 Benefits and Risks of Automating the Test Design
- id: DS-SRC-001
  reference: —
related:
- DS-DEC-004
- DS-AT-005
- DS-AT-006
---

# Tool-assisted and AI-assisted test design

Tools can generate tests from a model (for example round-trip paths from a state model, or pairwise sets from a parameter model), and AI assistants can draft conditions, test cases and charters from a test basis.

**Benefits.** Modelling finds defects in the test basis; more rigorous techniques become practical; less repetitive work; one model to maintain; consistent output; clearer traceability.

**Risks.** Anything not in the model or prompt is missed, while the output looks complete; generated tests can be plausible but wrong; models and prompts need maintaining; reviewers may trust the output too readily.

**Safeguards** ([DS-DEC-004](../decisions/DS-DEC-004-assistants-draft-people-decide.md)):

- a qualified person reviews every generated test before it's used, and is accountable for it;
- the assistant never sets priority, chooses techniques for itself, judges testability or declares coverage sufficient;
- generated tests are labelled as assistant-generated and traced to their test basis;
- only approved tools are used, with the organisation's data rules.
