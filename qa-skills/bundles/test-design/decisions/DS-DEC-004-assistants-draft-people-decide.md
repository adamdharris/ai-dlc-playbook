---
type: decision
id: DS-DEC-004
title: Assistants draft and check; people decide priority, technique, testability and coverage
bundle: test-design
layer: baseline
status: draft
obligation: mandatory
confidence: high
sources:
- id: DS-SRC-007
  reference: 3.5.2 Benefits and Risks of Automating the Test Design
- id: DS-SRC-001
  reference: —
related:
- DS-DEC-003
---

# Assistants draft and check; people decide priority, technique, testability and coverage

**Decision.** Tools and AI assistants may draft test conditions, test cases and charters, and may check traceability, identifiers and technique coverage. A person qualified in test design decides:

- the priority of each test condition;
- which techniques are used and how thoroughly;
- whether a requirement is testable;
- whether coverage is enough.

Everything an assistant drafts is reviewed by a person before it is used, and is labelled as assistant-generated.

**Why.** Automated test design can be faster and more consistent, but it misses whatever isn't in the model or prompt it works from, and its output can look complete when it isn't.

**Organisation values.** Which tools are approved, and any stricter rules by risk tier.
