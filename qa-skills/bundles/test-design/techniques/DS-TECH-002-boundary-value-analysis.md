---
type: technique
id: DS-TECH-002
title: Boundary value analysis
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: high
sources:
- id: DS-SRC-006
  reference: 4.2.2 Boundary Value Analysis
- id: DS-SRC-005
  reference: 5.2.3 Boundary value analysis
related:
- DS-TECH-001
- DS-TECH-003
---

# Boundary value analysis

**Category.** Data-based (black-box). An extension of equivalence partitioning for ordered partitions.

**Model.** The boundaries of ordered partitions: the minimum and maximum value of each.

**Coverage items.**

- **2-value:** each boundary value and its closest neighbour in the adjacent partition.
- **3-value:** each boundary value and both of its neighbours. More rigorous: it can find defects 2-value misses.

Coverage = coverage items exercised ÷ coverage items identified.

**Applies to** input and output fields, interfaces with extreme values, time and size limits (timeouts, table sizes), and non-functional limits in performance and load testing.

**Tip.** Developers often get boundaries wrong by one (using `<` where `<=` was meant), which is why the values on and just either side of each boundary matter.
