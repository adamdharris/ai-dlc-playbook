---
type: technique
id: DS-TECH-006
title: State transition testing
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: high
sources:
- id: DS-SRC-006
  reference: 4.2.4 State Transition Testing
- id: DS-SRC-007
  reference: 3.2.2 State Transition Testing
- id: DS-SRC-005
  reference: 5.2.8 State transition testing
related:
- DS-TECH-007
---

# State transition testing

**Category.** Behaviour-based (black-box).

**Model.** A state model: **states**, **transitions** between them triggered by **events**, with guard conditions and actions. Shown as a diagram or a state table. The model must reflect the expected behaviour at the level of detail testing needs; if the specification has none, build one and review it.

**Coverage criteria**, weakest to strongest:

| Criterion | Coverage items |
|---|---|
| All states | Every state visited |
| Valid transitions (0-switch) | Every valid transition exercised. The most widely used |
| All transitions | Every valid transition, plus an attempt at every invalid one (one invalid transition per test) |
| N-switch | Every valid sequence of N+1 consecutive transitions. 1-switch is common; 2-switch and above for high risk, as the number grows quickly |
| Round-trip | Every loop that starts and ends in the same state without repeating another state |

**Combine** with boundary value analysis for guard conditions ([DS-HEUR-005](../practices/DS-HEUR-005-combine-techniques.md)).

**Representation.** Individual transitions can be written as scenarios, but the model itself must be kept as a model: coverage can't be claimed from scenarios alone, because they don't show which states and transitions exist.
