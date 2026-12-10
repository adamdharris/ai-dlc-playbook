---
type: activity
id: DS-ACT-006
title: Write and review acceptance criteria
bundle: test-design
layer: baseline
status: draft
obligation: mandatory
confidence: high
sources:
- id: DS-SRC-006
  reference: 4.5.1 Collaborative User Story Writing; 4.5.2 Acceptance Criteria
- id: DS-SRC-007
  reference: 4.1 Functional Testing
related:
- DS-PROC-002
- DS-CHK-002
- DS-AC-006
- DS-GLOSS-006
---

# Write and review acceptance criteria

**Who.** The whole team: the product owner or business representative, a developer and a tester, with the tester making sure the criteria are testable.

**What.**

- Write acceptance criteria in plain language, either as scenarios (`Given`, `When`, `Then`) or as rules, as the team prefers.
- Cover, where relevant: the functional behaviour; the quality characteristics (how fast, how usable, how secure); the scenarios or workflows; the business rules; and what must not happen.
- Check the work item itself is ready: independent, negotiable, valuable, estimable, small and testable (the INVEST criteria).
- Review them with the checklist ([DS-CHK-002](../templates/DS-CHK-002-acceptance-criteria-checklist.md)): each criterion can be answered pass or fail, has no ambiguous words, and is consistent with the others.

**Output.** Agreed, testable acceptance criteria: the main test basis for the work item ([DS-GLOSS-006](../glossary/DS-GLOSS-006-acceptance-criteria.md)).
