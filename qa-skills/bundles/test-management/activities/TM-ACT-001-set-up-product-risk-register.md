---
type: activity
id: TM-ACT-001
title: Set up the product risk register on the organisation's risk matrix
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-001
  reference: —
- id: TM-SRC-008
  reference: 5.2.1 Risk definition and risk attributes
related:
- TM-PROC-001
- TM-DEC-002
- TM-DEC-003
- TM-RULE-001
- TM-TMPL-002
- TM-AC-003
---

# Set up the product risk register on the organisation's risk matrix

**Who.** The test lead.

**When.** Before risk identification starts for a product ([TM-PROC-001](../process/TM-PROC-001-product-risk-assessment-for-testing.md)).

**What.**

- Create the product's risk register from the bundle's register template, or use the organisation's existing register if it has the same fields.
- Load the organisation's risk matrix: its likelihood and consequence levels, the ratings they produce, and which ratings are the top bands ([TM-DEC-002](../decisions/TM-DEC-002-organisation-values-in-organisation-layer.md), [TM-DEC-003](../decisions/TM-DEC-003-top-bands-defined-by-organisation.md)).
- Record which matrix and which version the register uses.
- Include fields for cause, consequence, inherent and residual rating, owner, treatment, and the tests and evidence that address the risk.

**Output.** An empty register calibrated to the organisation's matrix, ready for risk identification.

**Don't.** Use another organisation's scale, or invent one, when the organisation has its own.

**See also.** [TM-RULE-001](../rules/TM-RULE-001-rate-risks-on-organisation-matrix.md), [TM-TMPL-002](../templates/TM-TMPL-002-product-risk-register.md), [TM-AC-003](../acceptance-criteria/TM-AC-003-ratings-use-organisation-matrix.md)
