---
type: acceptance-criterion
id: DS-AC-001
title: Identifiers are unique and conformant
bundle: test-design
layer: baseline
status: draft
obligation: mandatory
confidence: high
sources:
- id: DS-SRC-001
  reference: —
related:
- DS-RULE-001
- DS-RULE-004
- DS-AT-003
---

# Identifiers are unique and conformant

**Criterion.** Every feature set, test condition and test case has a unique identifier that follows the documented scheme.

**Applies to.** Test design in the tool or feature files.

**Evaluation.** Deterministic ([DS-AT-003](../agent-tasks/DS-AT-003-identifier-and-tag-validator.md)).

**Evidence.** An identifier report.

**Fails when.** Any duplicate, missing or non-conforming identifier, or no documented scheme.
