---
type: rule
id: TM-RULE-009
title: Entry and exit criteria are explicit policies
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: high
sources:
- id: TM-SRC-008
  reference: 5.1.3 Entry Criteria and Exit Criteria
- id: TM-SRC-012
  reference: Defining and Visualizing the Workflow (explicit policies)
- id: TM-SRC-002
  reference: 4.2.7 Test strategy contents (entry and exit criteria)
related:
- TM-GLOSS-007
- TM-PRAC-003
---

# Entry and exit criteria are explicit policies

Entry and exit criteria for testing are written as explicit policies ([TM-GLOSS-007](../glossary/TM-GLOSS-007-explicit-policy.md)) that the team can see and check:

- what a work item needs before it is pulled into progress, for example acceptance criteria agreed, risk IDs recorded, test data and environment needs known;
- what "done" includes, for example tests passing in the pipeline, evidence recorded, no open defects above an agreed severity;
- what a release needs before its release decision, taken from the product test strategy.

Where a tool can enforce a criterion, such as a required pipeline check, it does.

**Evaluation.** The criteria are visible on the board or in the pipeline, and each can be answered yes or no.
