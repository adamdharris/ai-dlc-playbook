---
type: acceptance-criterion
id: TM-AC-004
title: Top-band residual risks are traced into the test approach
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
- TM-RULE-003
- TM-AT-005
---

# Top-band residual risks are traced into the test approach

**Criterion.** Every risk in the organisation's top bands appears in the product test strategy with a named test response, listed highest-rated first ([TM-RULE-003](../rules/TM-RULE-003-top-band-residual-risks-drive-approach.md)).

**Applies to.** The product test strategy and the product risk register.

**Evaluation.** Mixed: presence and order are deterministic; whether a test response is adequate is a human judgement.

**Evidence.** A trace from each top-band risk to its entry in the strategy ([TM-AT-005](../agent-tasks/TM-AT-005-risk-to-approach-traceability-checker.md)).

**Fails when.** A top-band risk is missing from the strategy, or present without a test response.
