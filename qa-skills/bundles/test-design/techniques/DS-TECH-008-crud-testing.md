---
type: technique
id: DS-TECH-008
title: CRUD testing
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: high
sources:
- id: DS-SRC-007
  reference: 3.2.1 CRUD Testing
related:
- DS-TECH-007
---

# CRUD testing

**Category.** Behaviour-based (black-box).

**Purpose.** Check the lifecycle of data entities: that each is **created**, **read**, **updated** and **deleted** correctly and consistently by the functions that handle it.

**Model.** A CRUD matrix: entities as columns, functions as rows, with C, R, U or D where a function performs that operation on that entity. Pay attention to reads, which are often implied by the other operations.

**Two parts.**

- **Completeness** (static): does every entity have its whole lifecycle? A missing operation is an anomaly to investigate.
- **Consistency** (dynamic): tests that combine functions to take each entity through its lifecycle, plus negative tests such as reading an entity not yet created.

**Coverage.** Operations exercised ÷ operations in the matrix; more rigorous variants cover sequences, such as every read after each update.

**Finds** data integrity violations, access control defects and inconsistent data, mainly at system level.
