---
type: practice
id: DS-PRAC-006
title: Choosing a test oracle
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: high
sources:
- id: DS-SRC-007
  reference: 1.3.4 Determining Test Oracles
- id: DS-SRC-002
  reference: 4.1.10 Test oracle
related:
- DS-ACT-001
- DS-TECH-009
- DS-GLOSS-004
---

# Choosing a test oracle

Every test needs a way to decide whether it passed ([DS-GLOSS-004](../glossary/DS-GLOSS-004-test-oracle.md)). Where the test basis gives exact expected results, use them. Where it doesn't (non-deterministic or AI-based behaviour, complex data, probabilistic outputs, or missing requirements), choose another strategy:

| Strategy | How it works |
|---|---|
| Pseudo-oracle | An independent implementation, such as a previous system or a simplified version, gives the expected result |
| Back-to-back | Run the same inputs through two versions or implementations and compare their outputs; differences point to a defect in one of them. Also used to compare two people's labelling of the same data |
| Model-based | A test model generates the expected outputs |
| Property-based | Check properties every correct output must have, such as a total never being negative |
| Metamorphic | Check relations between the outputs of related inputs ([DS-TECH-009](../techniques/DS-TECH-009-metamorphic-testing.md)) |
| Human | An expert judges the result; costly, but natural in exploratory and acceptance testing |

Assertions in automated tests implement the oracle in code. Record the oracle chosen, so others can judge how much a pass means.
