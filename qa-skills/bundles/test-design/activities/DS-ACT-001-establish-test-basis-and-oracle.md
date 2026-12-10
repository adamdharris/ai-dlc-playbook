---
type: activity
id: DS-ACT-001
title: Establish the test basis and the test oracle
bundle: test-design
layer: baseline
status: draft
obligation: mandatory
confidence: high
sources:
- id: DS-SRC-002
  reference: 4.1.9 Test basis; 4.1.10 Test oracle
- id: DS-SRC-007
  reference: 1.3.4 Determining Test Oracles
- id: DS-SRC-006
  reference: 1.4.1 Test Activities and Tasks
related:
- DS-PROC-001
- DS-PRAC-006
- DS-RULE-003
---

# Establish the test basis and the test oracle

**Who.** The tester, with the product owner, analysts and developers.

**What.**

- **Identify the test basis:** the information the tests are designed from. Requirements and acceptance criteria, user stories, designs and interface specifications, the product risk register, existing behaviour, user profiles and past defects can all be part of it.
- **Check it is good enough to test against.** Where information is missing, ambiguous or contradictory, raise it as a test-basis issue through the organisation's route rather than guessing ([DS-RULE-003](../rules/DS-RULE-003-conditions-need-acceptance-criteria.md)). Where requirements aren't written down, building a model to test against is normal work, and the model itself is reviewed.
- **Identify the test oracle:** where the expected results will come from, for example the specification, an expert, a previous version of the system, or a relation between inputs and outputs. Where no practical oracle exists (common with AI-based or non-deterministic systems), choose a strategy for it ([DS-PRAC-006](../practices/DS-PRAC-006-choosing-a-test-oracle.md)). The code under test is never its own oracle.

**Output.** A known, referenced test basis and an agreed source of expected results.
