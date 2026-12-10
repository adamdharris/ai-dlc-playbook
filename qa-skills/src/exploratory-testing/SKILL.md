---
name: exploratory-testing
description: Exploratory testing sessions. Use to draft charters from a Jira story, feature area or risk; plan and run a time-boxed session guided by techniques, error guessing or checklists; record a session sheet or session notes in the test management tool with its measures; or debrief a session into defects, new test conditions and follow-up charters.
---

# Exploratory testing

Session-based exploratory testing is the recommended default (DS-PROC-003): a charter, an uninterrupted session of 60 to 120 minutes, a session sheet kept during it, and a debrief. The template for charter and sheet is [references/session-sheet.md](references/session-sheet.md) (DS-TMPL-001). Read it whenever you draft a charter or structure a session sheet.

**Who owns what.** The tester owns the charter, the session and its results (DS-AT-006). You draft charters, suggest test ideas and structure the tester's notes. Every result, finding and measure comes from real testing, reported by the tester. Everything you draft carries the requirement key, the risk ID and the AI-generated label, and is reviewed by the tester before use.

**Where it lives.** Charters and session sheets are session notes in the test management tool linked to the Jira story, or a Confluence page linked from the story. Sessions run alongside development in the development environment, and at release level in the release testing phase. Testing in the development environment counts as evidence only when it is recorded this way.

## Pick the branch

- The user has a story, feature area or risk and no charter yet: **draft charters**.
- The user has a charter and is about to test, or wants test ideas: **plan and run a session**.
- The user has raw notes, or is mid-session or just finished: **record the session**.
- The session is over and the user asks what to do with what was found: **debrief**.

A request can span branches in order. Finish each branch's **Done when** before moving on.

## Draft charters

**Inputs.** The Jira stories or feature areas in scope; the risk ratings of the linked risks; the session type wanted, if known; the technique choices in the product test strategy (the product test strategy), if available.

1. **Mission.** One charter per distinct thing to learn. Write the mission as "Explore *target* with *resources* to discover *information*". Draw on the acceptance criteria, user journeys, the feature's design, known defects and the time available (DS-ACT-008).
2. **Session type.** Suggest one for the objective: survey to learn how something works, analysis to evaluate functions or characteristics, deep coverage for corner cases, scenarios and interactions (DS-PROC-003). The tester chooses.
3. **Priority** (DS-RULE-006, DS-AC-004).
   - Take the risk ID from the story, then the rating of that risk in the risk register, unchanged. Write it as the label `@priority-<rating>` with the risk ID beside it.
   - Where several risks apply, propose one and record why; the tester confirms (DS-ACT-003).
   - Where no risk or rating is available, stop and ask (below).
4. **Scope.** State what is in and out: areas, features, risks. List the techniques and test ideas as short prompts ("probe the date boundaries", "interrupt the upload"). Use techniques the product test strategy sets; flag any other technique for a strategy update rather than substituting it (DS-RULE-005).
5. **Setup, references, limits.** Setup is the environment, data and accounts needed, with no personal data. References are the Jira keys, risk IDs, specifications and earlier defects. Limits are what the product must never do and the known constraints.
6. **Time-box.** 60 to 120 minutes. Any other length is flagged with its reason for the tester to accept.
7. **Keep it a charter.** A charter gives the session focus and leaves the tester free to follow what they learn. Write test ideas as prompts; leave steps and expected results to tests (test-case-design skill). If a charter needs more than a few lines of scope to be clear, split it into two charters.

**Output.** Parts A and B of the session sheet for each charter, with session results left blank, and a list of the choices left to the tester: session type, priority where several risks apply, any flagged time-box.

**Done when** every story, area or risk in scope has at least one charter, or a stated reason it has none; every charter has a mission, scope, setup, priority with its risk ID, references and a time-box; and no charter contains steps with expected results.

**Stop and ask** when:
- a charter has no risk ID or rating to take its priority from. If the tester confirms no risk applies, record "no linked risk" and suggest checking the risk register for a missing risk (product-risk-assessment skill);
- a lighter approach than a full session looks more suitable (a quick check of a small change, a defect retest). Raise it with the tester, who decides and records why (DS-RULE-008).

## Plan and run a session

**Inputs.** The charter. The tester runs the session; you help them prepare and think.

1. **Before the session.** Check the setup is in place and parts A and B are complete. Give the tester a short list of test ideas drawn from the charter, grouped by risk. A mind map of the feature works well for this; the conditions it surfaces are moved into the test management tool afterwards so they can be traced (DS-PRAC-005).
2. **Guide with systematic techniques** (DS-HEUR-003). Exploration is directed: probe boundaries, follow use-case paths, try combinations, attack likely faults, and switch technique as the tester learns. Detail on applying a technique sits with the test-case-design skill.
3. **Add experience-based techniques** (DS-HEUR-002). Error guessing and checklists find what systematic techniques miss, especially after them. Use them alongside systematic techniques; use them alone only where the risk is Low or coverage is hard to define. To build a fault-attack list or a checklist, read [references/experience-based-techniques.md](references/experience-based-techniques.md) (DS-TECH-012, DS-TECH-013). Draw fault ideas from the product's defect history in Jira and from similar products.
4. **Prompts for the tester** (DS-ACT-008). What's most important to learn here? Where is it likely to break? What would a user try next? What if the input, timing or order is unusual? Would this meet the user's need?
5. **During the session.** The tester designs and runs tests together, within the time-box, keeping notes as they go. If the tester asks mid-session, suggest the next idea from what they've just seen.

For an AI feature, a session explores behaviour a user would meet. Designing benchmark datasets, red-team sets or evaluation thresholds is out of scope (see the organisation's AI evaluation framework).

**Done when** the tester has a charter with setup confirmed, a test idea list tied to the charter's risks, and any checklist or fault list they asked for.

## Record the session

**Inputs.** The tester's raw notes, times and defect references.

1. **Structure the notes** into part C of the session sheet: start and finish times; testing notes (what was tested, how, observations); issues, one line each with its Jira defect key once raised; questions and new test ideas. Use only what the tester reported. Leave a field blank where they gave nothing, and list the blanks for them to fill.
2. **Measures** (DS-METRIC-001), part D, in minutes: set-up; test design and execution; investigation and reporting; total. These come from the tester. Point out a high share of set-up or investigation time: it suggests environment or quality problems.
3. **Lighter approach.** Where one was used, the record still shows what was covered and why the lighter approach was chosen (DS-RULE-008).
4. **Link it.** The record is session notes in the test management tool (or a linked Confluence page) on the Jira story, with the risk ID.
5. **Reporting across sessions.** Sessions completed, problems found, functional areas covered and the time split show where effort goes and help plan more sessions. They measure effort, not coverage (DS-METRIC-001).

**Coverage claims** (DS-HEUR-004). Exploratory coverage is unknown unless the session records show what was covered. Where exploration is the main testing of a High or Extreme risk, report its coverage as unknown unless the notes show the areas covered. Report exploratory effort as effort, kept apart from systematic coverage of tests. It doesn't stand in for the other coverage the organisation's coverage expectations expects for those ratings.

**Output.** The completed session sheet (parts A to D) ready to paste into the test management tool, plus the list of blank fields.

**Done when** every part C and D field holds the tester's content or is listed as blank, every issue has a defect key or is marked "to raise", and the record names its Jira story and risk ID.

## Debrief

**Inputs.** The session sheet. The debrief is with a colleague or the Test Lead; you can prompt it and record it.

1. **Part E prompts** (DS-PROC-003): what happened; what was achieved; what got in the way; what still needs doing; how the tester feels about the testing; the reason for any lighter approach.
2. **Sort every finding** into one of:
   - **Defect:** a Jira bug with the fields the organisation requires, linked to the story and the session. Propose a severity on the consequence scale of the risk matrix; the tester sets it.
   - **New test condition:** something worth repeating or adding to regression. Draft it as an test with the Jira key, risk ID and AI-generated label (test-analysis-and-acceptance-criteria and test-case-design skills).
   - **Follow-up charter:** an area left unexplored, a new question, or a time-box that ran out. Draft it with the charter branch.
   - **Possible missing risk:** behaviour no risk covers. Raise it for the risk register (product-risk-assessment skill).
   - **Question:** for the Product Owner, BA or developer.
3. Record follow-up charters and their links on the session sheet.

**Output.** Part E notes and a findings table: finding, category, proposed action, link (defect key, test or charter), owner.

**Done when** every issue and question in part C appears in the findings table with a category and action, every "what still needs doing" item has a follow-up charter or a stated reason it has none, and the decisions left to people (severity, priority, whether to add a test) are named with their role.
