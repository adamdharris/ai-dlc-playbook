---
type: technique
id: DS-TECH-009
title: Metamorphic testing
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: high
sources:
- id: DS-SRC-007
  reference: 3.3.2 Metamorphic Testing; 1.3.4 Determining Test Oracles
- id: DS-SRC-005
  reference: 5.2.11 Metamorphic testing
related:
- DS-PRAC-006
- DS-TECH-010
---

# Metamorphic testing

**Category.** Rule-based (black-box).

**Idea.** Even when you can't say what the right output is for one input, you can often say how the output **should change** when the input changes. That expected relationship is a **metamorphic relation**.

**Method.**

1. Start from a **source test case**.
2. Apply a metamorphic relation to create one or more **follow-up test cases**.
3. Run them together and check that the outputs satisfy the relation. If not, the test fails.

Example: the average of a list shouldn't change if the list is reordered, and should double if every value is doubled.

**Why it matters.** It addresses the test oracle problem ([DS-PRAC-006](../practices/DS-PRAC-006-choosing-a-test-oracle.md)): systems with no practical expected result, such as AI-based, probabilistic or highly data-dependent systems. For a question-answering system, for instance, rephrasing a question without changing its meaning shouldn't change the substance of the answer.

**Coverage.** No recognised coverage measure gives a useful exit criterion. Covering each relation once isn't enough; combine with random testing ([DS-TECH-010](DS-TECH-010-random-testing.md)) to generate many source and follow-up cases.
