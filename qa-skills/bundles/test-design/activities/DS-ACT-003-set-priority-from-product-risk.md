---
type: activity
id: DS-ACT-003
title: Set test condition priority from product risk
bundle: test-design
layer: baseline
status: draft
obligation: mandatory
confidence: high
sources:
- id: DS-SRC-007
  reference: 2.1 Risk Analysis
- id: DS-SRC-006
  reference: 5.1.5 Test Case Prioritization; 5.2.4 Product Risk Control
related:
- DS-RULE-006
- DS-HEUR-001
- DS-DEC-003
---

# Set test condition priority from product risk

**Who.** The tester, using the ratings in the product risk register.

**What.**

- For each test condition, find the product risks it addresses in the register.
- Take its priority from the rating of those risks, using the register's own rating values unchanged ([DS-RULE-006](../rules/DS-RULE-006-priority-from-product-risk.md)). Where several risks with different ratings apply, choose one and record why.
- Where a condition addresses no registered risk, record that explicitly rather than leaving its priority blank. It may reveal a risk the register is missing.
- Use priority to order and size the testing: higher-priority conditions are tested earlier and more thoroughly ([DS-HEUR-001](../practices/DS-HEUR-001-higher-priority-earlier-and-more-thoroughly.md)).

**Don't.** Invent priorities that aren't on the organisation's scale, or translate them into another scale.
