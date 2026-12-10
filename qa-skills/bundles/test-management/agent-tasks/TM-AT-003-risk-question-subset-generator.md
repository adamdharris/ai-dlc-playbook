---
type: agent-task
id: TM-AT-003
title: Risk question subset generator
bundle: test-management
layer: baseline
status: draft
obligation: n/a
confidence: medium
sources:
- id: TM-SRC-001
  reference: —
- id: TM-SRC-005
  reference: 4.1 Product quality model structure
related:
- TM-CHK-001
- TM-ACT-002
---

# Risk question subset generator

**Purpose.** Prepare a focused set of risk questions for a risk identification session, drawn from the question set.

**Inputs.**

- a description of the product: purpose, users, architecture, integrations, data
- the delivery context, such as a new build, a migration or a change to a live product
- the question set ([TM-CHK-001](../templates/TM-CHK-001-product-risk-questions.md))

**Output.** Questions grouped by quality characteristic, with a short note for each characteristic on why it was included or left out.

**Acceptance criteria.** Every characteristic in the question set is either included or explicitly left out with a reason.

**The assistant may:**

- prioritise characteristics that the product description makes obviously relevant
- include a characteristic when the description is silent about it

**The assistant must not:**

- drop a characteristic without saying so
- write new questions that aren't in the question set (suggest them separately, marked as suggestions)
- rate, re-rate or prioritise a risk, nominate a risk owner, set a threshold or approve anything

**Stop and ask a person when:**

- the description is too thin to justify leaving anything out
- the product looks safety-critical, regulated or AI-based, where the full set should be kept

**Human approval.** The session facilitator chooses which questions are used.

**Likely failure modes.**

- leaving out a whole area, so it never gets discussed
- reading missing information as missing risk
