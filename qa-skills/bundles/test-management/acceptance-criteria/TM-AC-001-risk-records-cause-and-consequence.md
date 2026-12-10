---
type: acceptance-criterion
id: TM-AC-001
title: Every risk records cause and consequence
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-001
  reference: —
- id: TM-SRC-007
  reference: 1.3.2 Identification of Quality Risks
related:
- TM-ACT-002
- TM-TMPL-002
---

# Every risk records cause and consequence

**Criterion.** Every risk in the product risk register states what could cause it and what the consequence would be for the business or its users.

**Applies to.** The product risk register ([TM-TMPL-002](../templates/TM-TMPL-002-product-risk-register.md)), after identification ([TM-ACT-002](../activities/TM-ACT-002-identify-product-risks.md)).

**Evaluation.** Deterministic: the fields are present and not empty.

**Evidence.** Cause and consequence fields completed for every risk.

**Fails when.** Any risk has a description but no cause, or no consequence.
