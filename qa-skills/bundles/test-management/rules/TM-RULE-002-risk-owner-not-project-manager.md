---
type: rule
id: TM-RULE-002
title: Every risk has an accountable owner who isn't the project manager
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-001
  reference: —
related:
- TM-ROLE-004
- TM-ROLE-003
- TM-AC-002
---

# Every risk has an accountable owner who isn't the project manager

Every product risk names a risk owner: the senior person accountable for its consequence ([TM-ROLE-004](../roles/TM-ROLE-004-risk-owner.md)). The project manager isn't the owner.

The test lead or project manager may identify and facilitate a risk; that doesn't make them its owner.

**Why.** Ownership decides who accepts residual risk at release. If the person managing the schedule also accepts the product's risks, the pressure to deliver can outweigh the consequence of failure.

**Evaluation.** Every risk has an owner; no owner is the project manager ([TM-AC-002](../acceptance-criteria/TM-AC-002-risk-has-owner-not-project-manager.md)).
