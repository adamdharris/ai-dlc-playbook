---
type: rule
id: TM-RULE-005
title: Tailoring is recorded and approved
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: high
sources:
- id: TM-SRC-003
  reference: 4.1.3 Tailored conformance
- id: TM-SRC-004
  reference: 4.1.3 Tailored conformance
- id: TM-SRC-002
  reference: 4.2.7 Test strategy contents (deviations from the organizational test practices)
related:
- TM-RULE-004
- TM-AC-005
- TM-AT-002
---

# Tailoring is recorded and approved

A product may leave out, combine or change parts of the organisation test strategy, or required sections of the product test strategy, when that suits its risk and context. Each departure is recorded with its reason and the name of the person who approved it.

The test standards allow this: they call it tailored conformance, provided the tailoring is documented.

**Evaluation.** For every required item that is missing or changed, a reason and an approver are recorded. Whether the reason is adequate is a human judgement ([TM-AT-002](../agent-tasks/TM-AT-002-tailoring-record-checker.md)).
