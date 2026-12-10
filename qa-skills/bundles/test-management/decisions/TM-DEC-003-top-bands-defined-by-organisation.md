---
type: decision
id: TM-DEC-003
title: The organisation defines which risk ratings are the top bands
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: high
sources:
- id: TM-SRC-001
  reference: —
- id: TM-SRC-007
  reference: 1.3 Risk-Based Testing
related:
- TM-DEC-002
- TM-GLOSS-004
- TM-RULE-003
---

# The organisation defines which risk ratings are the top bands

**Decision.** Where the bundle says that the highest-rated risks get particular treatment (for example, that they drive the test approach and need the strongest evidence), it refers to the **top bands** of the organisation's risk matrix. The organisation records which ratings those are, for example "High and Extreme" on a four-rating matrix, or "A-rated" on a lettered one.

**Rules for the bands:**

- The bands are named ratings on the organisation's own matrix, never rating names borrowed from elsewhere.
- Bands apply to **residual** ratings once controls are evidenced, and to inherent ratings until then ([TM-GLOSS-004](../glossary/TM-GLOSS-004-inherent-and-residual-risk.md)). Which one was used is always recorded.
- If the register has no residual rating, an assessment that needs one stops and asks; it never substitutes the inherent rating silently.

**Why.** Fixed rating names don't exist on every scale, so a rule written as "HIGH or EXTREME" can't be checked against a matrix that uses letters, numbers or colours.

**See also.** [TM-RULE-003](../rules/TM-RULE-003-top-band-residual-risks-drive-approach.md)
