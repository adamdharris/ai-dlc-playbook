---
type: agent-task
id: TM-AT-005
title: Risk-to-test-approach traceability checker
bundle: test-management
layer: baseline
status: draft
obligation: n/a
confidence: medium
sources:
- id: TM-SRC-001
  reference: —
- id: TM-SRC-007
  reference: 1.3.4 Quality Risk Mitigation Through Appropriate Testing
related:
- TM-RULE-003
- TM-AC-004
- TM-DEC-003
---

# Risk-to-test-approach traceability checker

**Purpose.** Check that every top-band risk is carried into the product test strategy with a test response.

**Inputs.**

- the product risk register
- the draft product test strategy
- the organisation's risk matrix and which ratings are its top bands ([TM-DEC-003](../decisions/TM-DEC-003-top-bands-defined-by-organisation.md))

**Output.** A list of every top-band risk, showing whether it appears in the strategy with a test response, and whether the strategy lists them highest-rated first.

**Acceptance criteria.** [TM-AC-004](../acceptance-criteria/TM-AC-004-top-band-risks-traced.md).

**The assistant may:**

- match risks by ID, or by a close match of description where IDs are missing (marking those matches as uncertain)

**The assistant must not:**

- assume which ratings are the top bands; they must be supplied
- use an inherent rating where the strategy relies on residual ratings
- judge whether a test response is adequate, only whether it is present
- rate, re-rate or prioritise a risk, nominate a risk owner, set a threshold or approve anything

**Stop and ask a person when:**

- the register has no residual ratings and the strategy relies on them; stop rather than substitute inherent ratings
- it isn't clear which ratings are the top bands

**Human approval.** A person reviews the result and decides whether each test response is adequate.

**Likely failure modes.**

- silently using inherent ratings, which gives false assurance
- assuming rating names from another scale
