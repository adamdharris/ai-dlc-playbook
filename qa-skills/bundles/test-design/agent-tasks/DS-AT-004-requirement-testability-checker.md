---
type: agent-task
id: DS-AT-004
title: Requirement testability checker
bundle: test-design
layer: baseline
status: draft
obligation: n/a
confidence: medium
sources:
- id: DS-SRC-001
  reference: —
- id: DS-SRC-006
  reference: 4.5.2 Acceptance Criteria
related:
- DS-RULE-003
- DS-AC-003
---

# Requirement testability checker

**Purpose.** Find requirements used as test conditions that have no identifiable acceptance criterion.

**Inputs.**

- the test conditions and their basis references
- the test basis

**Output.** A list of requirements without a criterion, with the conditions that reference them, drafted as test-basis issues for a person to raise.

**Acceptance criteria.** [DS-AC-003](../acceptance-criteria/DS-AC-003-requirements-have-acceptance-criteria.md).

**The assistant may:**

- accept a criterion in any form (prose, scenario, table) as long as it can be identified

**The assistant must not:**

- write the missing criterion
- raise the issue or mark tests blocked itself
- judge a requirement testable because a test was written against it
- suppress a finding because the test looks reasonable

**Stop and ask a person when:**

- many requirements lack criteria, which points to a requirements-quality problem rather than single gaps

**Human approval.** Mandatory: testability is a professional judgement; the assistant only finds candidates.

**Likely failure modes.**

- treating the requirement reworded as if it were its criterion
- missing criteria held in a linked item
