---
type: agent-task
id: DS-AT-002
title: Traceability and coverage validator
bundle: test-design
layer: baseline
status: draft
obligation: n/a
confidence: medium
sources:
- id: DS-SRC-001
  reference: —
- id: DS-SRC-006
  reference: 1.4.4 Traceability between the Test Basis and Testware
related:
- DS-RULE-002
- DS-RULE-007
- DS-AC-002
- DS-AC-005
---

# Traceability and coverage validator

**Purpose.** Check traceability in both directions between the test basis, test conditions and test cases, and summarise coverage honestly.

**Inputs.**

- the test conditions and cases with their links or tags
- the in-scope test basis
- any external traceability record

**Output.** Orphans in both directions (conditions with no basis item; basis items with no condition), and a coverage summary with requirements coverage and technique coverage reported separately.

**Acceptance criteria.** [DS-AC-002](../acceptance-criteria/DS-AC-002-conditions-trace-to-basis.md), [DS-AC-005](../acceptance-criteria/DS-AC-005-tests-relevant-coverage-honest.md).

**The assistant may:**

- match by identifier, or by an unambiguous title match marked as uncertain

**The assistant must not:**

- infer a trace from similar wording alone
- report technique coverage without requirements coverage beside it
- treat a missing external record as zero traceability; ask for it instead
- set or change a priority, choose techniques beyond those in the strategy, judge a requirement testable, or declare coverage sufficient

**Stop and ask a person when:**

- the traceability source is unavailable
- the in-scope test basis can't be listed

**Human approval.** A person reviews before any coverage figure is shared.

**Likely failure modes.**

- a high technique coverage figure hiding poor requirements coverage
- counting a condition twice when it traces to two requirements
