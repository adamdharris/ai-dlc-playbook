---
type: technique
id: DS-TECH-004
title: Combinatorial testing
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: high
sources:
- id: DS-SRC-007
  reference: 3.1.2 Combinatorial Testing
- id: DS-SRC-005
  reference: 5.2.2 Classification tree method; 5.2.5 Combinatorial test design techniques
- id: DS-SRC-011
  reference: 6.4.2 Common test design techniques (all combinations, pairwise, each choice, base choice)
related:
- DS-TECH-001
- DS-HEUR-005
---

# Combinatorial testing

**Category.** Data-based (black-box).

**Purpose.** Find failures caused by particular **combinations** of parameter values: configuration settings (browsers, devices, options) or input values.

**Model.** The parameters and their values, often reduced first with equivalence partitioning and captured in a classification tree. Record constraints: combinations that are impossible or invalid.

**Coverage criteria.**

- **Pairwise:** every pair of values for every two parameters appears in at least one test. Most interaction failures involve one or two parameters, so pairwise testing is usually efficient. Tools generate the set.
- **Each choice:** every value of every parameter appears in at least one test. The weakest criterion; a quick first pass.
- **Base choice:** pick a typical ("base") value for each parameter, then vary one parameter at a time from the base.
- **Stronger criteria** for higher risk: three-way and above, or **all combinations** where the numbers allow.

**Tips.** Add known problem combinations by hand. Remove infeasible combinations before generating.
