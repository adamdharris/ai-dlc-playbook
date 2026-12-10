---
type: activity
id: TM-ACT-002
title: Identify product risks
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-002
  reference: 4.2.2.2 Risk management process
- id: TM-SRC-005
  reference: 3.1 to 3.9 (the nine characteristics); 4.1 Product quality model structure
- id: TM-SRC-006
  reference: 5.2 to 5.7 (new and modified subcharacteristics); 6.2 Societal and ethical risk mitigation
- id: TM-SRC-008
  reference: 5.2.3 Product risk analysis
- id: TM-SRC-007
  reference: 1.3.2 Identification of Quality Risks
- id: TM-SRC-014
  reference: 5 Identifying risks in AI systems
related:
- TM-PROC-001
- TM-ACT-001
- TM-ACT-003
- TM-CHK-001
- TM-HEUR-001
- TM-AT-003
- TM-AC-001
---

# Identify product risks

**Who.** The test lead facilitates. Participants include the product owner, business representatives, architects, developers and testers.

**When.** When a product or significant capability is taken on; then as work is refined ([TM-ACT-004](TM-ACT-004-keep-risks-current.md)).

**What.**

- Use the product quality characteristics as prompts, so no area is overlooked: functional suitability, performance efficiency, compatibility, interaction capability, reliability, security, maintainability, flexibility and safety. For AI systems, add the subcharacteristics the AI quality model introduces (user controllability, functional adaptability, robustness, transparency and intervenability), remember that functional correctness has a modified meaning for AI output, and consider societal and ethical risks to the people affected. The AI quality model was written against the 2011 edition of the product quality model, so some characteristic names differ (for example usability rather than interaction capability).
- For each risk, record its **cause** (what could make it happen) and its **consequence** (what the business or its users would suffer if it did).
- **For AI systems, also allocate each risk to the part of the system it arises in:** development and operational processes (design choices, how the model is built, human oversight of its outputs); the AI functions (its decisions and reasoning); the model; the data (training, tuning, grounding, test and production data); and the outputs and what they connect to. The area points to the test level and test type that can treat the risk, such as data quality testing for data risks or model testing for model risks.
- Record project risks you come across, and pass them to whoever manages delivery risks.
- Circulate the register for review, and check with individuals that each risk says what they meant.

**Output.** A register of identified risks, each with cause and consequence, reviewed by the participants.

**Good practice.** Mix business and technical people, or run separate sessions for a large product. Follow up one to one with people who say little in a group. Keep sessions short and focused.

**See also.** [TM-CHK-001](../templates/TM-CHK-001-product-risk-questions.md), [TM-HEUR-001](../practices/TM-HEUR-001-workshop-composition-length-follow-up.md), [TM-AT-003](../agent-tasks/TM-AT-003-risk-question-subset-generator.md), [TM-AC-001](../acceptance-criteria/TM-AC-001-risk-records-cause-and-consequence.md)
