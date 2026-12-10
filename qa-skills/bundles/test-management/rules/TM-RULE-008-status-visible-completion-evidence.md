---
type: rule
id: TM-RULE-008
title: Test status is visible continuously, and completion evidence supports each release decision
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-002
  reference: 4.6 Communication and reporting
- id: TM-SRC-003
  reference: 7.3 Test monitoring and control process; 7.4 Test completion process
related:
- TM-ACT-010
- TM-ACT-011
---

# Test status is visible continuously, and completion evidence supports each release decision

Test status is available to everyone who needs it, whenever they need it, and every release decision gets completion evidence ([TM-ACT-010](../activities/TM-ACT-010-report-test-status.md), [TM-ACT-011](../activities/TM-ACT-011-prepare-completion-evidence.md)).

**Why.** People who decide on releases need to see the state of testing before the decision, not afterwards; and teams need to see problems while they can still act.

**Evaluation.** Live status exists for each active release, and each release decision record links to its completion evidence.

**Organisation values.** The audiences and how often each is reported to.
