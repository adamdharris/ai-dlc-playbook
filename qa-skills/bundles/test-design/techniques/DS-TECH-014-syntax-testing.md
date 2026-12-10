---
type: technique
id: DS-TECH-014
title: Syntax testing
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: medium
sources:
- id: DS-SRC-005
  reference: 5.2.4 Syntax testing
- id: DS-SRC-011
  reference: 6.4.2 Common test design techniques; 6.4.3 Common test coverage measures
- id: DS-SRC-001
  reference: —
related:
- DS-TECH-001
- DS-TECH-010
---

# Syntax testing

**Category.** Data-based (black-box).

**Model.** The formal syntax of a structured input, written as a grammar: an API request, a file or message format, a query or command language, a configuration file, or a template the product fills in.

**Test cases.**

- **Valid:** inputs that exercise each rule and option of the grammar at least once.
- **Invalid:** inputs made by deliberately breaking one element at a time: a missing, extra, wrong-type or wrongly ordered element, an illegal character, or a value outside its allowed form.

**Coverage.** There is no industry-agreed coverage measure. State which grammar rules and which kinds of mutation were covered.

**Finds** weak input validation and parsing, poor error handling, and security weaknesses where malformed input reaches the logic. Tools can generate large numbers of valid and mutated inputs, which overlaps with fuzz testing ([DS-TECH-010](DS-TECH-010-random-testing.md)).
