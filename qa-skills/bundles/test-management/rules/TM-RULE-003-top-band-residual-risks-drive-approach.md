---
type: rule
id: TM-RULE-003
title: Top-band residual risks drive the test approach
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-002
  reference: 4.2.3 Risks and requirements as the basis of a test strategy
- id: TM-SRC-007
  reference: 1.3.4 Quality Risk Mitigation Through Appropriate Testing
related:
- TM-DEC-003
- TM-ACT-005
- TM-AC-004
---

# Top-band residual risks drive the test approach

Every product risk rated in the organisation's top bands ([TM-DEC-003](../decisions/TM-DEC-003-top-bands-defined-by-organisation.md)) appears in the product test strategy with a named test response: the test levels, test types and depth of testing that address it. The strategy lists them highest-rated first.

Ratings are residual where controls are evidenced and inherent until then; the strategy says which.

**Why.** These are the risks that would cost most if testing missed them, so they set the shape of the approach.

**Evaluation.** Each top-band risk in the register appears in the strategy with a test response ([TM-AC-004](../acceptance-criteria/TM-AC-004-top-band-risks-traced.md)). Whether the response is enough is a human judgement.
