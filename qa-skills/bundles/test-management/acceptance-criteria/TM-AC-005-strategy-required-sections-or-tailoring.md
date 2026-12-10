---
type: acceptance-criterion
id: TM-AC-005
title: The product test strategy has its required sections, or recorded tailoring
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-004
  reference: 4.1.3 Tailored conformance; 7.2 Test plan
related:
- TM-TMPL-001
- TM-RULE-005
- TM-AT-001
---

# The product test strategy has its required sections, or recorded tailoring

**Criterion.** Every section the product test strategy template marks required ([TM-TMPL-001](../templates/TM-TMPL-001-product-test-strategy.md)) is present with real content, or its absence is recorded as tailoring with a reason and approver ([TM-RULE-005](../rules/TM-RULE-005-tailoring-recorded-and-approved.md)).

**Applies to.** Each product test strategy, before approval.

**Evaluation.** Mixed: presence is deterministic; whether content is real rather than placeholder needs reading ([TM-AT-001](../agent-tasks/TM-AT-001-strategy-conformance-checker.md)).

**Evidence.** The strategy review checklist completed ([TM-CHK-002](../templates/TM-CHK-002-product-test-strategy-review.md)).

**Fails when.** A required section is missing with no recorded tailoring, or contains only placeholder text.
