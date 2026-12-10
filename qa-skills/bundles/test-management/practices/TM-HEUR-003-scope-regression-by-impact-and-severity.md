---
type: heuristic
id: TM-HEUR-003
title: Scope regression by change impact and defect severity
bundle: test-management
layer: baseline
status: draft
obligation: heuristic
confidence: medium
sources:
- id: TM-SRC-002
  reference: 4.2.5 Testing in development and maintenance life cycles; 4.4.6 Retesting and regression testing
- id: TM-SRC-008
  reference: 2.3 Maintenance Testing
related:
- TM-ACT-013
- TM-ACT-005
---

# Scope regression by change impact and defect severity

When deciding how much regression testing a change needs, consider:

- **change impact:** what the change touches, directly and through dependencies;
- **risk:** the ratings of the risks in the affected areas;
- **defect history:** areas where severe defects have been found before regress more often;
- **automation:** a fast automated suite can run in full on every change, so scoping matters most for slow or manual tests.

Replacing a component the product depends on (a library, platform or model) usually warrants broad regression, because its behaviour can change in ways no one predicted ([TM-ACT-013](../activities/TM-ACT-013-scope-testing-for-live-change.md)).
