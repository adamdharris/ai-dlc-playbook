---
type: agent-task
id: DS-AT-003
title: Identifier and tag validator
bundle: test-design
layer: baseline
status: draft
obligation: n/a
confidence: medium
sources:
- id: DS-SRC-001
  reference: —
related:
- DS-RULE-001
- DS-RULE-004
- DS-TMPL-002
- DS-AC-001
---

# Identifier and tag validator

**Purpose.** Check identifiers and controlled tags against the documented scheme and vocabulary.

**Inputs.**

- the test conditions and cases, or feature files
- the identification scheme and tag vocabulary ([DS-TMPL-002](../templates/DS-TMPL-002-test-design-tag-vocabulary.md)) with the organisation's values

**Output.** Exceptions: duplicate, missing or non-conforming identifiers; controlled tags with values outside the vocabulary; confirmation that the scheme is documented.

**Acceptance criteria.** [DS-AC-001](../acceptance-criteria/DS-AC-001-identifiers-unique-and-conformant.md).

**The assistant may:**

- ignore differences of case and spacing

**The assistant must not:**

- assign or repair identifiers
- work out the scheme from existing identifiers; an undocumented scheme is itself the finding
- set or change a priority, choose techniques beyond those in the strategy, judge a requirement testable, or declare coverage sufficient

**Stop and ask a person when:**

- no scheme or vocabulary is documented

**Human approval.** Low risk; a person confirms before anything is changed.

**Likely failure modes.**

- taking the majority pattern as the scheme and flagging the correct minority as wrong
