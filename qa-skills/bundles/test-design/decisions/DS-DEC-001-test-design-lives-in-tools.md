---
type: decision
id: DS-DEC-001
title: Test design lives in the tools, not in a design specification document
bundle: test-design
layer: baseline
status: draft
obligation: mandatory
confidence: high
sources:
- id: DS-SRC-002
  reference: 4.3.3 Documentation requirements
- id: DS-SRC-004
  reference: 8.2 to 8.4 (test model, test case and test procedure specifications)
related:
- DS-PROC-001
- DS-TMPL-003
---

# Test design lives in the tools, not in a design specification document

**Decision.** Test design is recorded where the tests themselves are kept, not in a separate design specification document:

- test conditions and test cases in the test management tool, or as scenarios in feature files under version control;
- the reasons for choosing techniques in the product test strategy;
- exploratory testing in charters and session sheets;
- review and approval through the tool's history or pull-request review.

The test documentation standard requires the information in a test model, test case or test procedure specification, not a document with those names, and allows it to be held in tools.

**Why.** A design document written alongside the tests duplicates them and goes stale. Reviewers and auditors can check the tests directly, with their traceability.
