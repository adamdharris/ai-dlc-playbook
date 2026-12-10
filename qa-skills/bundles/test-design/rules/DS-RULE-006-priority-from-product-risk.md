---
type: rule
id: DS-RULE-006
title: Test condition priority comes from product risk
bundle: test-design
layer: baseline
status: draft
obligation: mandatory
confidence: high
sources:
- id: DS-SRC-007
  reference: 2.1 Risk Analysis
- id: DS-SRC-006
  reference: 5.1.5 Test Case Prioritization
related:
- DS-ACT-003
- DS-AC-004
---

# Test condition priority comes from product risk

A test condition's priority is taken from the rating of the product risks it addresses, as recorded in the product risk register, using the register's own rating values unchanged. This applies to exploratory charters too, whose priority comes from the related work item or risk.

**Why.** It ties testing effort to the risks the organisation has already agreed, instead of each tester's sense of importance.

**Evaluation.** Mixed: a risk reference exists and the priority matches its rating (deterministic); where several risks apply, the choice is a judgement, recorded with its reason ([DS-AC-004](../acceptance-criteria/DS-AC-004-priority-from-risk-techniques-per-strategy.md)).
