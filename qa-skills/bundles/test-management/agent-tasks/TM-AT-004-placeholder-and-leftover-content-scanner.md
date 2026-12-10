---
type: agent-task
id: TM-AT-004
title: Placeholder and leftover-content scanner
bundle: test-management
layer: baseline
status: draft
obligation: n/a
confidence: medium
sources:
- id: TM-SRC-001
  reference: —
related:
- TM-AC-008
---

# Placeholder and leftover-content scanner

**Purpose.** Find unreplaced placeholders and leftover content from other products, projects or organisations before a document is approved or shared.

**Inputs.**

- the draft document
- a placeholder pattern list
- a deny-list of names that must not appear

**Output.** Each finding with its location and the matched text.

**Acceptance criteria.** [TM-AC-008](../acceptance-criteria/TM-AC-008-no-placeholders-or-leftover-content.md).

**The assistant may:**

- flag likely placeholders that aren't on the pattern list

**The assistant must not:**

- change or delete any content
- clear a finding because the name looks generic
- rate, re-rate or prioritise a risk, nominate a risk owner, set a threshold or approve anything

**Stop and ask a person when:**

- a denied name appears where it might be a legitimate reference, such as a cited source

**Human approval.** A person reviews the findings before the document is issued; the scan itself is low risk.

**Likely failure modes.**

- overlooking text outside the main body, such as page headers and footers, table cells or embedded images
- missing placeholders written in an unusual style
