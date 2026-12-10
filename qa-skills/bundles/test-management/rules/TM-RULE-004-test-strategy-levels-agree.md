---
type: rule
id: TM-RULE-004
title: Test strategies at different levels agree
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-002
  reference: 4.3.1.6.3 Test management level instantiation
- id: TM-SRC-007
  reference: 1.4.2 Analyzing the Organizational Test Strategy, Project Context and Other Aspects
related:
- TM-PROC-002
- TM-RULE-005
---

# Test strategies at different levels agree

The release test plan agrees with the product test strategy, and the product test strategy agrees with the organisation test strategy ([TM-PROC-002](../process/TM-PROC-002-test-strategy-and-planning.md)). Where a product needs something different, the difference is recorded as tailoring ([TM-RULE-005](TM-RULE-005-tailoring-recorded-and-approved.md)), not left as a silent contradiction.

**Evaluation.** A reviewer compares each level with the one above it. Differences are either recorded tailoring or findings.
