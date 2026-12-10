---
type: process
id: DS-PROC-003
title: Session-based exploratory testing
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: high
sources:
- id: DS-SRC-006
  reference: 4.4.2 Exploratory Testing
- id: DS-SRC-007
  reference: 3.4.1 Test Charters Supporting Session-Based Testing
- id: DS-SRC-002
  reference: 4.4.3.3 Exploratory testing; 4.4.5 Experience-based testing
related:
- DS-ACT-008
- DS-TMPL-001
- DS-GLOSS-007
- DS-GLOSS-008
---

# Session-based exploratory testing

**Purpose.** Learn about the product by designing and running tests at the same time, each result shaping the next test, within a structure that keeps the testing focused and accountable.

**Structure.**

- **Charter:** the mission for a session: what to explore, with what, to find out what ([DS-GLOSS-008](../glossary/DS-GLOSS-008-test-charter.md), [DS-TMPL-001](../templates/DS-TMPL-001-test-charter-and-session-sheet.md)).
- **Session:** an uninterrupted, time-boxed period of testing, usually 60 to 120 minutes.
- **Session sheet:** notes of what was tested, what was found and open questions, kept during the session.
- **Debrief:** a short review of each session with a colleague or the test lead: what happened, what was achieved, what got in the way, what still needs doing, and how the tester feels about it.

**Session types.** Survey (learn how it works), analysis (evaluate functions or characteristics), and deep coverage (corner cases, scenarios, interactions).

**When it works well.** Thin or missing specifications; time pressure; complementing systematic techniques; finding out quickly how a new or third-party component behaves; evaluating usability and fitness for purpose.

**Judgement.** The session-based structure is the recommended default. Where it is too heavy for the situation, a tester may use a lighter approach, and records why ([DS-RULE-008](../rules/DS-RULE-008-record-exploratory-testing.md)).
