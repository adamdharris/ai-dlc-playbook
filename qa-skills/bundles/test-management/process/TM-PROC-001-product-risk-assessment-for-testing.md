---
type: process
id: TM-PROC-001
title: Product risk assessment for testing
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-002
  reference: 4.2.2 Risks and risk management; 4.2.3 Risks and requirements as the basis of a test strategy
- id: TM-SRC-003
  reference: 7.2.4 Activities and tasks (test strategy and planning)
- id: TM-SRC-008
  reference: 5.2 Risk management
- id: TM-SRC-007
  reference: 1.3 Risk-Based Testing
- id: TM-SRC-005
  reference: 4.1 Product quality model structure
- id: TM-SRC-014
  reference: 5 Identifying risks in AI systems
related:
- TM-ACT-001
- TM-ACT-002
- TM-ACT-003
- TM-ACT-004
- TM-PROC-002
- TM-GLOSS-001
- TM-PRAC-001
- TM-PRAC-002
- TM-HEUR-002
- TM-TMPL-002
- TM-ROLE-004
---

# Product risk assessment for testing

**Purpose.** Find out what could go wrong with the product that would matter to the business or its users, how likely and how serious each failure would be, and what testing should do about it. The result directs test effort to where failure would cost most ([TM-GLOSS-001](../glossary/TM-GLOSS-001-product-risk-assessment.md)).

**When.**

- When a product, or a significant new capability, is taken on.
- As work is refined: new stories and changes can add, remove or change risks ([TM-ACT-004](../activities/TM-ACT-004-keep-risks-current.md)).
- Before each release decision, so the completion evidence reflects the current ratings.
- After a change to a live product that could change its risks ([TM-ACT-013](../activities/TM-ACT-013-scope-testing-for-live-change.md)).

**Activities.**

1. Set up the product risk register on the organisation's risk matrix ([TM-ACT-001](../activities/TM-ACT-001-set-up-product-risk-register.md)).
2. Identify product risks, using the quality characteristics as prompts ([TM-ACT-002](../activities/TM-ACT-002-identify-product-risks.md)).
3. Analyse each risk, name its owner and agree its treatment ([TM-ACT-003](../activities/TM-ACT-003-analyse-risks-owners-treatment.md)).
4. Keep the register current as work is refined ([TM-ACT-004](../activities/TM-ACT-004-keep-risks-current.md)).

**AI systems.** Risks are also allocated to the part of the AI system they arise in (processes, AI functions, model, data, outputs), which guides the choice of test level and test type ([TM-ACT-002](../activities/TM-ACT-002-identify-product-risks.md)).

**Product and project risks.** Product risks are about the quality of what is delivered: a function that gives wrong results, a slow response, a security weakness. Project risks are about the delivery: schedule, people, environments, suppliers. This process deals with product risks. Project risks it finds are passed to whoever manages the delivery's risks.

**Risks and requirements.** Failing to meet stakeholder requirements is usually one of the biggest product risks, so testing that requirements are met is part of a risk-based approach, not an alternative to it. Treatments interact: a treatment for one risk can create or increase another, as when deeper testing adds schedule risk.

**Outputs.** A product risk register with cause, consequence, rating, owner and treatment for each risk; and the list of top-band risks ([TM-DEC-003](../decisions/TM-DEC-003-top-bands-defined-by-organisation.md)) that the product test strategy must address ([TM-PROC-002](TM-PROC-002-test-strategy-and-planning.md)).

**Organisation values.** The risk matrix and its top bands; where the register is kept; where escalated risks go.

**See also.** [TM-PRAC-001](../practices/TM-PRAC-001-risk-based-testing.md), [TM-PRAC-002](../practices/TM-PRAC-002-identify-risks-by-quality-characteristic.md), [TM-HEUR-002](../practices/TM-HEUR-002-assess-risks-realistically.md), [TM-TMPL-002](../templates/TM-TMPL-002-product-risk-register.md), [TM-ROLE-004](../roles/TM-ROLE-004-risk-owner.md)
