---
type: rule
id: DS-RULE-002
title: Test conditions trace to the test basis
bundle: test-design
layer: baseline
status: draft
obligation: mandatory
confidence: high
sources:
- id: DS-SRC-006
  reference: 1.4.4 Traceability between the Test Basis and Testware
- id: DS-SRC-002
  reference: 4.3.2.4.2 Test specification
related:
- DS-AC-002
- DS-AT-002
---

# Test conditions trace to the test basis

Each test condition names the test basis items it covers: a requirement, an acceptance criterion or a design description. Every feature set refers to the features it covers. Test cases trace to their conditions. The links may be held in the test management tool or as tags, rather than in a separate matrix.

**Why.** Without traceability, coverage can't be shown, and when the test basis changes no one knows which tests to update or rerun.

**Evaluation.** Deterministic: no test condition without a basis reference, and no in-scope basis item without a condition ([DS-AC-002](../acceptance-criteria/DS-AC-002-conditions-trace-to-basis.md)).
