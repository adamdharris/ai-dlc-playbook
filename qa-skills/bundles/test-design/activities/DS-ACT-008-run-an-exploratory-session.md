---
type: activity
id: DS-ACT-008
title: Run an exploratory session
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: high
sources:
- id: DS-SRC-007
  reference: 3.4.1 Test Charters Supporting Session-Based Testing
- id: DS-SRC-006
  reference: 4.4.2 Exploratory Testing
- id: DS-SRC-002
  reference: 4.4.5.2 Tours; 4.4.5.3 Attacks
related:
- DS-PROC-003
- DS-TMPL-001
- DS-RULE-008
- DS-HEUR-003
---

# Run an exploratory session

**Who.** A tester, sometimes paired with a developer or user.

**Steps.**

1. **Prepare the charter** ([DS-TMPL-001](../templates/DS-TMPL-001-test-charter-and-session-sheet.md)): the mission ("Explore *target* with *resources* to discover *information*"), with the scope, setup, priority, references and time-box. Draw on the requirements, user journeys, the product's features and design, known defects and the time available.
2. **Run the session** within the time-box. Design and run tests as you go, using test techniques to guide the exploration ([DS-HEUR-003](../practices/DS-HEUR-003-systematic-techniques-guide-exploration.md)), tours of the product, or attacks on likely weaknesses.
3. **Record as you go** on the session sheet: what was tested, how, what was found, questions and new test ideas ([DS-RULE-008](../rules/DS-RULE-008-record-exploratory-testing.md)).
4. **Raise defects** for what was found, linked to the session.
5. **Debrief** with a colleague: what happened, what was achieved, what got in the way, what's left, and how it felt. Record follow-up charters.

**Questions that drive good exploration.** What's most important to learn here? Where is it likely to break? What would a user try next? What if the input, timing or order is unusual? Would this actually meet the user's need?
