---
type: process
id: DS-PROC-001
title: Test analysis and design
bundle: test-design
layer: baseline
status: draft
obligation: mandatory
confidence: high
sources:
- id: DS-SRC-003
  reference: 8.2 Test design and implementation process
- id: DS-SRC-006
  reference: 1.4.1 Test Activities and Tasks; 4.1 Test Techniques Overview
- id: DS-SRC-007
  reference: 1.2.1 Test Analysis; 1.2.2 Test Design
- id: DS-SRC-002
  reference: 4.4.1 Test model; 4.4.4 Test design techniques
- id: DS-SRC-010
  reference: PA 2.4 Test Design and Execution
related:
- DS-ACT-001
- DS-ACT-002
- DS-ACT-003
- DS-ACT-004
- DS-ACT-005
- DS-ACT-007
- DS-ACT-010
---

# Test analysis and design

**Purpose.** Work out *what* to test (test analysis) and *how* to test it (test design), so that a relatively small set of tests covers what matters most.

**Activities.**

1. Establish the test basis and the test oracle ([DS-ACT-001](../activities/DS-ACT-001-establish-test-basis-and-oracle.md)).
2. Identify test conditions and group them ([DS-ACT-002](../activities/DS-ACT-002-identify-and-group-test-conditions.md)).
3. Set each condition's priority from product risk ([DS-ACT-003](../activities/DS-ACT-003-set-priority-from-product-risk.md)).
4. Select test techniques ([DS-ACT-004](../activities/DS-ACT-004-select-test-techniques.md)).
5. Design test cases: first high-level, then low-level where needed ([DS-ACT-005](../activities/DS-ACT-005-design-test-cases.md)).
6. Specify the test data and environment the cases need ([DS-ACT-007](../activities/DS-ACT-007-specify-test-data-and-environment-needs.md)).
7. Review the design ([DS-ACT-010](../activities/DS-ACT-010-review-test-design.md)).

**Test models.** Many techniques work by building a model of the required behaviour (partitions, a decision table, a state model, scenarios), identifying coverage items in the model and designing test cases to cover them. Building the model often finds defects in the test basis before anything is built.

**Outputs.** Test conditions, test cases (or charters), test data and environment needs, and traceability from each to the test basis and to product risks.

**In continuous flow.** These activities happen for each work item as it is refined and built ([DS-PROC-002](DS-PROC-002-collaborative-test-design-in-flow.md)), not as a phase. See also [DS-PROC-003](DS-PROC-003-session-based-exploratory-testing.md) for exploratory testing, where design and execution happen together.
