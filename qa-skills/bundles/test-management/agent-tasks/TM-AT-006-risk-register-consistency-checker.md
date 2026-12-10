---
type: agent-task
id: TM-AT-006
title: Risk register consistency checker
bundle: test-management
layer: baseline
status: draft
obligation: n/a
confidence: medium
sources:
- id: TM-SRC-001
  reference: —
related:
- TM-AC-001
- TM-AC-002
- TM-AC-003
- TM-TMPL-002
---

# Risk register consistency checker

**Purpose.** Check a product risk register for completeness and consistency.

**Inputs.**

- the product risk register ([TM-TMPL-002](../templates/TM-TMPL-002-product-risk-register.md))
- the organisation's risk matrix
- the name of the project manager

**Output.** An exception list: risks missing cause or consequence; risks with no owner or owned by the project manager; ratings that aren't valid on the matrix or don't follow from likelihood and consequence; top-band risks with no treatment; quality characteristics with no risks and no note saying why.

**Acceptance criteria.** [TM-AC-001](../acceptance-criteria/TM-AC-001-risk-records-cause-and-consequence.md), [TM-AC-002](../acceptance-criteria/TM-AC-002-risk-has-owner-not-project-manager.md), [TM-AC-003](../acceptance-criteria/TM-AC-003-ratings-use-organisation-matrix.md).

**The assistant may:**

- ignore differences of case and spacing when comparing rating values

**The assistant must not:**

- assign, change or infer any rating
- nominate an owner
- round an invalid rating to the nearest valid one; report it instead
- rate, re-rate or prioritise a risk, nominate a risk owner, set a threshold or approve anything

**Stop and ask a person when:**

- the register uses a different matrix from the one supplied
- the register mixes two scales

**Human approval.** A person reviews every exception.

**Likely failure modes.**

- quietly correcting an invalid value instead of reporting it
- assuming an empty owner cell means the owner above it applies
