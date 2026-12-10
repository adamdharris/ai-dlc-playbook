---
type: rule
id: TM-RULE-007
title: The test basis and test assets are reviewed before they're used
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-008
  reference: 3.2 Feedback and Review Process
- id: TM-SRC-002
  reference: 4.2.4.6 Static testing
related:
- TM-CTRL-002
- TM-RULE-009
---

# The test basis and test assets are reviewed before they're used

Requirements, acceptance criteria and designs (the test basis), and the tests, test code and test data built from them, are reviewed before testing relies on them.

In continuous flow the reviews are part of the workflow rather than separate events:

- acceptance criteria are reviewed during refinement, before a work item is pulled into progress ([TM-RULE-009](TM-RULE-009-entry-exit-criteria-explicit-policies.md));
- test code is reviewed through the same pull-request review as product code;
- test strategies and risk assessments get an independent review before they're agreed ([TM-CTRL-002](../controls/TM-CTRL-002-independent-review-before-agreement.md)).

**Why.** Reviews find defects before there is anything to run, and untestable requirements before anyone has built them.

**Evaluation.** The workflow shows a review step for each of these, and its records show it happens.
