---
type: rule
id: TM-RULE-006
title: Test work is traceable in the work tracking tool
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-008
  reference: 1.4.4 Traceability between the Test Basis and Testware
- id: TM-SRC-002
  reference: 4.3.2.4.2 Test specification (traceability)
related:
- TM-AC-007
- TM-PRAC-003
---

# Test work is traceable in the work tracking tool

Test work and its results can be traced in both directions, using links in the organisation's tools rather than a separate matrix:

- work items to the risks they touch;
- work items and risks to the tests that cover them;
- tests to their results, and to the release they were run for;
- failed results to the defects raised.

**Why.** Traceability shows coverage, lets regression be selected when something changes, and lets a release decision see which risks have evidence.

**Evaluation.** For a sample of in-scope work items and top-band risks, each link exists ([TM-AC-007](../acceptance-criteria/TM-AC-007-test-work-traceable.md)).
