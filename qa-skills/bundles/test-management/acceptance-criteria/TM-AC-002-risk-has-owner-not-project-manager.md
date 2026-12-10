---
type: acceptance-criterion
id: TM-AC-002
title: Every risk has a named owner who isn't the project manager
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-001
  reference: —
related:
- TM-RULE-002
- TM-TMPL-002
---

# Every risk has a named owner who isn't the project manager

**Criterion.** Every risk names an owner, and no owner is the project manager ([TM-RULE-002](../rules/TM-RULE-002-risk-owner-not-project-manager.md)).

**Applies to.** The product risk register, after analysis ([TM-ACT-003](../activities/TM-ACT-003-analyse-risks-owners-treatment.md)).

**Evaluation.** Deterministic, given the name of the project manager.

**Evidence.** Owner field completed for every risk.

**Fails when.** Any risk has no owner, or its owner is the project manager.
