---
type: technique
id: DS-TECH-010
title: Random testing
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: medium
sources:
- id: DS-SRC-007
  reference: 3.1.3 Random Testing
- id: DS-SRC-005
  reference: 5.2.10 Random testing
related:
- DS-TECH-009
---

# Random testing

**Category.** Data-based (black-box).

**Method.** Select test inputs at random from the input domain, following a stated probability distribution: one based on real usage when validating, or usage-neutral when verifying. **Guided** random testing (for example adaptive random testing) spreads inputs out based on those already chosen; **unguided** keeps the distribution fixed.

**Needs** an automated test oracle for the volume of tests, or a relation such as a metamorphic relation ([DS-TECH-009](DS-TECH-009-metamorphic-testing.md)).

**Strengths.** Large volumes cheaply; avoids testers' blind spots; useful where domain knowledge is limited. The basis of fuzz testing.

**Limits.** No recognised coverage criteria, so exit criteria are numbers of tests or time; ignores what the data means; may produce redundant tests; random outputs can give inconsistent results.
