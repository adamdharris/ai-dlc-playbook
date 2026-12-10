---
type: practice
id: TM-PRAC-001
title: Risk-based testing
bundle: test-management
layer: baseline
status: draft
obligation: recommended
confidence: high
sources:
- id: TM-SRC-002
  reference: 3.69 risk-based testing; 4.2.2 Risks and risk management
- id: TM-SRC-007
  reference: 1.3 Risk-Based Testing
- id: TM-SRC-008
  reference: 5.2 Risk Management
related:
- TM-PROC-001
- TM-GLOSS-003
- TM-PRAC-002
---

# Risk-based testing

Let product risk decide what is tested, in what order, how deeply and with which techniques ([TM-GLOSS-003](../glossary/TM-GLOSS-003-risk-based-testing.md)):

- test the highest risks earliest and most thoroughly;
- choose techniques and coverage in proportion to risk;
- keep the risk view current as work and evidence change ([TM-PROC-001](../process/TM-PROC-001-product-risk-assessment-for-testing.md));
- report test results in terms of risk: which risks have evidence, which don't.

**How heavy.** Approaches range from a lightweight session that lists and rates risks with the team, to formal analysis for safety-critical systems. Use the lightest approach that gives the people deciding on releases the confidence they need.

**Signs it's working.** Serious defects are found early rather than by users; testing effort follows the risk ratings; and the people deciding on releases can see the remaining risk.
