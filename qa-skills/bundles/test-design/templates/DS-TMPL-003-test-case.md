---
type: template
id: DS-TMPL-003
title: Test case (high-level and low-level)
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: high
sources:
- id: DS-SRC-004
  reference: 8.3 Test case specification; 8.3.3 Test cases
- id: DS-SRC-007
  reference: 1.3.1 High-Level Test Cases and Low-Level Test Cases; 1.3.2 Quality Criteria for Test Cases
related:
- DS-ACT-005
- DS-GLOSS-003
- DS-AC-007
---

# Test case (high-level and low-level)

The fields of a test case held in a test management tool. Most tools provide them; this lists what to fill in.

| Field | High-level | Low-level |
|---|---|---|
| Identifier and title | Required; the title states the objective | Required |
| Test condition and basis references | Required | Required |
| Risk and priority | Required | Required |
| Technique and coverage items | Required | Required |
| Preconditions | Described in general terms | Exact state and data |
| Inputs and actions | Kinds of input; key actions | Exact values and steps |
| Expected result | Kind of result (for example "discount applied") | Exact result (for example "total $27.00") |
| Postconditions | Where relevant | Where relevant |
| Test data and environment | Needs identified | Data set and environment named |

**Rules of thumb.** One objective per test case. Keep test data separate from steps where the tool allows. Avoid vague words ("suitable", "several"). Make expected results specific enough that two people would reach the same verdict ([DS-AC-007](../acceptance-criteria/DS-AC-007-test-cases-meet-quality-criteria.md)).
