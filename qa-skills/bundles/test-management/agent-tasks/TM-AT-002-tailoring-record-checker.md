---
type: agent-task
id: TM-AT-002
title: Tailoring record checker
bundle: test-management
layer: baseline
status: draft
obligation: n/a
confidence: medium
sources:
- id: TM-SRC-001
  reference: —
- id: TM-SRC-003
  reference: 4.1.3 Tailored conformance
related:
- TM-RULE-005
- TM-AT-001
---

# Tailoring record checker

**Purpose.** Find each required item that a strategy leaves out or changes, and check that a tailoring record exists for it.

**Inputs.**

- the draft product test strategy
- the output of [TM-AT-001](TM-AT-001-strategy-conformance-checker.md)
- the organisation test strategy, if one exists

**Output.** A list of omitted or changed required items, each marked recorded (with the reason and approver found) or not recorded.

**Acceptance criteria.** [TM-RULE-005](../rules/TM-RULE-005-tailoring-recorded-and-approved.md).

**The assistant may:**

- accept a tailoring record held elsewhere if the strategy links to it

**The assistant must not:**

- accept a reason without a named approver
- judge whether a reason is good enough
- rate, re-rate or prioritise a risk, nominate a risk owner, set a threshold or approve anything

**Stop and ask a person when:**

- a reason exists but the approver is unnamed or unclear

**Human approval.** A person decides whether each reason is adequate.

**Likely failure modes.**

- treating a passing remark as a tailoring record
- accepting an unapproved reason
