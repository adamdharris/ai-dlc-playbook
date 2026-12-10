---
type: agent-task
id: TM-AT-001
title: Test strategy conformance checker
bundle: test-management
layer: baseline
status: draft
obligation: n/a
confidence: medium
sources:
- id: TM-SRC-001
  reference: —
- id: TM-SRC-004
  reference: 7.2 Test plan
related:
- TM-CHK-002
- TM-AC-005
- TM-TMPL-001
---

# Test strategy conformance checker

**Purpose.** Check a draft product test strategy against the review checklist and report each row's result.

**Inputs.**

- the draft product test strategy
- the review checklist ([TM-CHK-002](../templates/TM-CHK-002-product-test-strategy-review.md))
- the organisation test strategy, if one exists

**Output.** The completed checklist, with a result for every row (met, partly met, not met, not applicable) and the text that supports it, plus a list of required rows not met.

**Acceptance criteria.** [TM-AC-005](../acceptance-criteria/TM-AC-005-strategy-required-sections-or-tailoring.md).

**The assistant may:**

- treat a section as present when it appears under a different heading that clearly covers the same content
- mark a row not applicable when it plainly doesn't apply, saying why

**The assistant must not:**

- infer that a missing required section was deliberately tailored; a missing tailoring record is a finding
- mark a judgement row met because a heading exists
- add rows that aren't in the checklist
- rate, re-rate or prioritise a risk, nominate a risk owner, set a threshold or approve anything

**Stop and ask a person when:**

- the document may not be a product test strategy ([TM-HEUR-004](../practices/TM-HEUR-004-document-type-from-content.md))
- more than a quarter of the required rows are not met, which suggests the wrong document or checklist

**Human approval.** A person reviews every row marked partly met or not met, and every judgement row, before findings are shared.

**Likely failure modes.**

- passing a section because its heading looks right, when its content doesn't do the job
- marking template placeholder text as met
