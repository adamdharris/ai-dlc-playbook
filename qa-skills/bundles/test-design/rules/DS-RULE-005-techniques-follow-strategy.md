---
type: rule
id: DS-RULE-005
title: Techniques follow the test strategy
bundle: test-design
layer: baseline
status: draft
obligation: mandatory
confidence: high
sources:
- id: DS-SRC-002
  reference: 4.2.7 Test strategy contents
- id: DS-SRC-007
  reference: 3.5.1 Selecting Test Techniques to Mitigate Product Risks
related:
- DS-ACT-004
- DS-AC-004
---

# Techniques follow the test strategy

The product test strategy sets which test design techniques are used, and to what coverage, for each kind of risk or feature. Test design applies that selection. Where design work shows a planned technique doesn't suit, the strategy is updated; a different technique isn't substituted silently.

**Evaluation.** Mixed: whether the techniques used match the strategy is deterministic; whether they were applied faithfully is a judgement ([DS-AC-004](../acceptance-criteria/DS-AC-004-priority-from-risk-techniques-per-strategy.md)).
