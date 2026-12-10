---
type: agent-task
id: DS-AT-006
title: Exploratory charter drafter
bundle: test-design
layer: baseline
status: draft
obligation: n/a
confidence: medium
sources:
- id: DS-SRC-001
  reference: —
- id: DS-SRC-007
  reference: 3.4.1 Test Charters Supporting Session-Based Testing
related:
- DS-TMPL-001
- DS-PROC-003
- DS-RULE-006
---

# Exploratory charter drafter

**Purpose.** Draft charters for exploratory sessions.

**Inputs.**

- the work items or feature areas in scope
- the product risk register
- the session type wanted

**Output.** Draft charters in the session sheet format ([DS-TMPL-001](../templates/DS-TMPL-001-test-charter-and-session-sheet.md)): mission, scope, setup, priority with its risk or work item reference, references, time-box.

**Acceptance criteria.** [DS-AC-004](../acceptance-criteria/DS-AC-004-priority-from-risk-techniques-per-strategy.md).

**The assistant may:**

- propose charter missions from the work items and risks
- suggest a session type for the stated objective

**The assistant must not:**

- set a priority not taken from the related work item or risk
- propose a time-box outside 60 to 120 minutes without flagging it
- write session results, findings or measures; those come from real testing

**Stop and ask a person when:**

- no risk or work item priority is available for a charter
- a lighter approach than a full session seems more suitable; raise it with the tester

**Human approval.** Mandatory: the charter belongs to the tester, who can change or discard it.

**Likely failure modes.**

- charters so detailed they become scripts
- inventing a priority where there's no risk link
