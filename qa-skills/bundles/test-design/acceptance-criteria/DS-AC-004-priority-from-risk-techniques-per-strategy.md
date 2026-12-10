---
type: acceptance-criterion
id: DS-AC-004
title: Priority comes from risk; techniques are as in the strategy
bundle: test-design
layer: baseline
status: draft
obligation: mandatory
confidence: high
sources:
- id: DS-SRC-007
  reference: 2.1 Risk Analysis; 3.5.1 Selecting Test Techniques to Mitigate Product Risks
related:
- DS-RULE-005
- DS-RULE-006
---

# Priority comes from risk; techniques are as in the strategy

**Criterion.** Each test condition's priority traces to a product risk rating (or the absence of a risk is recorded), and the techniques used are those the product test strategy sets.

**Applies to.** Test design, the product risk register and the product test strategy.

**Evaluation.** Mixed.

**Evidence.** Condition-to-risk references; techniques compared with the strategy.

**Fails when.** A priority with no risk reference and no recorded reason, or a technique not in the strategy and no strategy update.
