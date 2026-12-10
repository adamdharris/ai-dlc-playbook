---
type: practice
id: TM-PRAC-003
title: Test as part of each work item
bundle: test-management
layer: baseline
status: draft
obligation: recommended
confidence: high
sources:
- id: TM-SRC-002
  reference: 4.4.8 Continuous testing
- id: TM-SRC-008
  reference: 5.1.2 Tester's Contribution to Iteration and Release Planning; 5.1.6 Test Pyramid
- id: TM-SRC-010
  reference: 2.2 Process Area 2.2 Test Planning
- id: TM-SRC-011
  reference: 2.2 Test Planning
related:
- TM-RULE-009
- TM-RULE-006
---

# Test as part of each work item

Testing is part of building each work item, not a stage after it:

- before work starts, the team agrees the acceptance criteria, the tests and the risks the item touches;
- while it is built, testers test alongside developers, and automated tests are added to the pipeline;
- an item isn't done until its tests pass and its evidence is recorded ([TM-RULE-009](../rules/TM-RULE-009-entry-exit-criteria-explicit-policies.md)).

Most checks are automated low in the stack (unit and service level), with fewer slow end-to-end tests, and they run on every change. Release-level testing then covers only what needs the integrated release.

**Why.** Defects found while the work is still fresh are cheaper to fix, and the release decision isn't waiting on a long test stage at the end.
