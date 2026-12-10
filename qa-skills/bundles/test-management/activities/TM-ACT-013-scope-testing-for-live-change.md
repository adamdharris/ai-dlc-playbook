---
type: activity
id: TM-ACT-013
title: Scope testing for a change to a live product
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-002
  reference: 4.2.5 Testing in development and maintenance life cycles; 3.64 regression testing; 3.68 retesting
- id: TM-SRC-008
  reference: 2.3 Maintenance testing
- id: TM-SRC-007
  reference: 1.3 Risk-Based Testing
- id: TM-SRC-001
  reference: —
related:
- TM-PROC-001
- TM-PROC-002
- TM-ACT-005
- TM-HEUR-003
---

# Scope testing for a change to a live product

**Who.** The test lead, with the product team and the affected risk owners.

**When.** For any change to a product already in use: a fix, an upgrade of a component or model, a configuration or data change, a migration, or the retirement of part of the product.

**What.**

- **Assess the impact:** which parts of the product, which integrations and which registered risks the change touches, and whether it creates new risks. Use the risk register, the traceability from risks to tests, and the people who know the system.
- **Scope the testing:** testing of the change itself, plus regression of what it could affect, in proportion to the risks touched. Where a component the product depends on is replaced, such as a library, platform or model, regression is usually broad, because behaviour can change in ways the change description doesn't predict.
- **Decide the depth** using the product's risk tier and the organisation's tailoring rules.
- **Update the product test strategy** if the change alters the product's risks or approach.

**Output.** A recorded test scope for the change, with the risks it addresses, feeding the release test plan ([TM-ACT-007](TM-ACT-007-plan-release-testing.md)).

**See also.** [TM-HEUR-003](../practices/TM-HEUR-003-scope-regression-by-impact-and-severity.md)
