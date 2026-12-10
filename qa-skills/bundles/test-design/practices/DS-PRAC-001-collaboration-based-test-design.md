---
type: practice
id: DS-PRAC-001
title: Collaboration-based test design
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: high
sources:
- id: DS-SRC-006
  reference: 4.5.1 Collaborative User Story Writing; 4.5.2 Acceptance Criteria; 4.5.3 Acceptance Test-driven Development (ATDD); 2.1.3 Testing as a Driver for Software Development
related:
- DS-PROC-002
- DS-ACT-006
- DS-ROLE-002
---

# Collaboration-based test design

Design tests with the people who define and build the product, before it is built:

- **Collaborative story writing:** each work item has a card (what), a conversation (how it should behave) and a confirmation (the acceptance criteria).
- **Acceptance test-driven development (ATDD):** the team turns the acceptance criteria into tests, positive cases first, then negative cases and quality characteristics, before development starts. The tests then guide the development and show when it is done.
- **Behaviour-driven development (BDD):** the same idea with tests written as scenarios in a shared format such as Gherkin, often automated directly.

**Why.** Shared examples expose misunderstandings early, and the agreed tests become the definition of done for the work item.
