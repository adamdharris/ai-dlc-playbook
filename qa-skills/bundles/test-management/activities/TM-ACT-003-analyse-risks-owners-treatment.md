---
type: activity
id: TM-ACT-003
title: Analyse risks, name owners and agree treatment
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-002
  reference: 4.2.2.2 Risk management process
- id: TM-SRC-008
  reference: 5.2.3 Product risk analysis; 5.2.4 Product risk control
- id: TM-SRC-007
  reference: 1.3.3 Quality Risk Assessment; 1.3.4 Quality Risk Mitigation Through Appropriate Testing
- id: TM-SRC-003
  reference: 7.2.4 Activities and tasks (test strategy and planning)
- id: TM-SRC-014
  reference: 6.1 Introduction to test approaches for AI systems; Annex D
related:
- TM-PROC-001
- TM-ACT-002
- TM-ACT-005
- TM-GLOSS-004
- TM-RULE-002
- TM-ROLE-004
- TM-HEUR-002
- TM-AC-002
- TM-AT-006
---

# Analyse risks, name owners and agree treatment

**Who.** The test lead facilitates; the risk owners and the product owner decide.

**What.**

- **Rate** each risk for likelihood and consequence on the organisation's matrix. The people who know the business and the technology rate risks; the test lead records the ratings and doesn't set them.
- Likelihood depends on factors such as the quality of the requirements, the team's capability, the complexity of the system and the history of similar work.
- **Name an owner** for each risk: the senior person accountable for the consequence. The project manager isn't the owner; they manage the delivery, not the business consequence.
- **Agree a treatment** for each risk: test it (and how), reduce it in another way, transfer it, or accept it with a recorded reason and the person who accepted it. Treatments that need delivery action, such as a design change, are passed to the project manager.
- **Record the test response** for each risk that testing addresses: the test levels, test types and checks, and how deeply. For AI systems the test levels can include data quality testing and model testing, and the test types the AI-specific ones; [TM-CHK-001](../templates/TM-CHK-001-product-risk-questions.md) gives typical responses for each AI quality characteristic. This becomes the risk section of the product test strategy ([TM-ACT-005](TM-ACT-005-write-product-test-strategy.md)).
- Once controls are evidenced, record the residual rating alongside the inherent rating ([TM-GLOSS-004](../glossary/TM-GLOSS-004-inherent-and-residual-risk.md)).

**Output.** A rated register with owners, treatments and test responses; the list of top-band risks.

**See also.** [TM-RULE-002](../rules/TM-RULE-002-risk-owner-not-project-manager.md), [TM-ROLE-004](../roles/TM-ROLE-004-risk-owner.md), [TM-HEUR-002](../practices/TM-HEUR-002-assess-risks-realistically.md), [TM-AC-002](../acceptance-criteria/TM-AC-002-risk-has-owner-not-project-manager.md), [TM-AT-006](../agent-tasks/TM-AT-006-risk-register-consistency-checker.md)
