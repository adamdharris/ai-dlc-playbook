---
type: heuristic
id: DS-HEUR-005
title: Combine techniques
bundle: test-design
layer: baseline
status: draft
obligation: heuristic
confidence: medium
sources:
- id: DS-SRC-007
  reference: 3.5.1 Selecting Test Techniques to Mitigate Product Risks
related:
- DS-ACT-004
---

# Combine techniques

Techniques work well together, for example:

- boundary value analysis on the guard conditions of a state model;
- domain testing for the variables within a scenario or a decision table condition;
- scenarios combined with decision or branch coverage for business processes;
- scenarios combined with round-trip coverage for cyclical processes;
- equivalence partitioning to reduce values before combinatorial testing.
