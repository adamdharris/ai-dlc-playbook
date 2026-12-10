---
name: test-case-design
description: Test case design from test conditions. Use to select test techniques per the product test strategy and risk; apply a technique and state its coverage items and measure; draft manual tests or Gherkin scenarios for feature files, with the tags the organisation uses; or design functional tests for an AI feature such as an AI assistant, or static checks of a rule or knowledge base.
---

# Test case design

## First, pick the branch

- **Select techniques**: the user has test conditions (or a story) and asks which techniques to use.
- **Apply a technique**: the technique is chosen; the user wants its model, coverage items and coverage measure.
- **Draft tests**: the user wants manual tests or Gherkin scenarios.
- **AI features and rule or knowledge bases**: the test item is an AI feature, a business rules capability or a knowledge graph.

A request often runs select, then apply, then draft. Run each branch's **Done when** before moving to the next.

This skill starts from test conditions. If the user has only a requirement with no acceptance criteria, or asks you to find the conditions, that is test analysis: say so and stop. To review existing tests or coverage claims, that is test design review.

**What people decide** (DS-DEC-004): the priority of each condition, which techniques are used and how thoroughly, whether a requirement is testable, and whether coverage is enough. You propose; the tester decides, within the strategy the Test Lead approved.

## Select techniques

**Inputs.** The test conditions, grouped; the product test strategy (the product test strategy), which records the technique choices; and the risk IDs and ratings the conditions address.

1. **Start from the strategy** (DS-RULE-005). For each group of conditions, take the techniques and coverage the strategy sets for that kind of risk or feature. Without the strategy's technique selection, stop and ask for it.
2. **Fit each technique to the defect the risk points to** (DS-ACT-004):
   - data handling and calculations: data-based techniques;
   - missing or broken workflows: behaviour-based;
   - logic and business rules: rule-based;
   - recurring kinds of defect: checklists or fault attacks;
   - a state model or decision table already in the basis: the matching technique;
   - no usable oracle: metamorphic or experience-based.
3. **Set rigour from the risk rating.** High and Extreme take the stronger criteria: 3-value boundaries, reliable domain coverage, full (unminimised) decision tables, all combinations or three-way rather than pairwise, 1-switch or higher state coverage. Medium and Low can take the lighter ones. Name the rating that drove each choice.
4. **Combine techniques** where it helps (DS-HEUR-005): boundary values on state-model guards, equivalence partitioning before combinatorial, scenarios with decision or round-trip coverage.
5. **Add experience-based techniques after the systematic ones** (DS-HEUR-002), not instead of them, unless the risk is Low or coverage is genuinely hard to define.
6. **Place each technique at one test level**, so levels don't duplicate each other. Structure-based coverage lives in unit tests in code (pytest, Vitest). Check the set leaves no important kind of testing out, using the testing quadrants (DS-GLOSS-010).
7. **Consider the tester and the constraints.** Kanban flow favours lightweight or automated design. Flag any technique the team hasn't used before on High or Extreme work.
8. **Strategy mismatch.** Where a technique the strategy sets doesn't suit, or one it doesn't set would serve better, say so and propose a strategy update for the tester to raise. Keep the draft to the strategy's techniques until the update is approved (DS-RULE-005).

For each technique's category and fit, see the catalogue files listed under *Apply a technique*.

**Output.** A table: condition group, risk ID and rating, technique, coverage criterion ([references/coverage-measures.md](references/coverage-measures.md)), test level, and the reason. Then a list of proposed strategy updates.

**Done when** every condition group has at least one technique from the strategy and a named coverage criterion, every rigour choice cites the risk rating behind it, and every departure from the strategy is listed as a proposal (DS-AC-004).

## Apply a technique

**Inputs.** The conditions, the chosen technique and criterion, and the test basis extract (story, acceptance criteria, designs).

1. Read the technique's entry. You know the textbook method; the entries hold the coverage criteria and the cautions:
   - equivalence partitioning, boundary values, domain, combinatorial, random, syntax: [references/techniques-data-based.md](references/techniques-data-based.md);
   - state transition, scenario-based, CRUD: [references/techniques-behaviour-based.md](references/techniques-behaviour-based.md);
   - decision table, metamorphic: [references/techniques-rule-based.md](references/techniques-rule-based.md);
   - statement and branch: [references/techniques-structure-based.md](references/techniques-structure-based.md);
   - error guessing, checklist-based: [references/techniques-experience-based.md](references/techniques-experience-based.md).
2. **Build the model** from the basis only: partitions with their invalid partitions, boundaries, borders, parameters and constraints, the decision table, the state model, the scenarios, the CRUD matrix or the grammar. Mark every value you inferred as inferred. Where the basis is ambiguous or contradicts itself, list the gap for the team to resolve.
3. **List the coverage items** the criterion asks for, each with an ID (P1, B1, R1, T1...) so tests can cite them.
4. **State the coverage measure**: items exercised ÷ items identified, with the criterion named, for example "3-value boundary coverage of the fare amount: 12 items" (DS-METRIC-002). For metamorphic, random, syntax and experience-based techniques, there is no recognised measure: state what was covered instead (relations, number of runs, grammar rules and mutation kinds, checklist items).
5. **Coverage claims** (DS-RULE-007): a figure always names its technique and criterion, and is reported beside requirements coverage. Claim state-transition coverage only against a state model you can show; claim structural coverage only from a code coverage tool.

**Output.** The model, the coverage-item list and the coverage measure, ready for drafting.

**Done when** every coverage item the criterion requires is listed, invalid partitions and both sides of each boundary are present where the technique has them, and the measure names its criterion.

**Stop and ask** when the technique needs a model the basis doesn't give (a state model, a decision table, a grammar) and you would have to invent behaviour to build it. Offer a draft model for the team to review instead.

## Draft tests

**Inputs** (DS-AT-005): the basis extract with the Jira key; the techniques set in the strategy; the coverage items from *Apply a technique*; the risk ID on the story; and the format.

**Pick the format** (DS-DEC-002). Gherkin is recommended, not required. Ask if the user hasn't said.
- **Manual test** (steps, data, expected result): fill the fields in [references/manual-test.md](references/manual-test.md).
- **Gherkin scenario** for a feature file in the product repository in GitHub, imported to the test management tool as a Cucumber Test: follow [references/gherkin.md](references/gherkin.md). Read it before writing state-transition, CRUD or metamorphic scenarios, which only partly fit.
- Unit and component tests stay in code; exploratory work uses charters. Neither is drafted here.

Steps:

1. **One test per coverage item, or a small group.** In Gherkin: one `Scenario Outline` per condition, one `Examples` row per coverage item. In the test management tool: one objective per Test (DS-ACT-005).
2. **Start high-level, then go low-level.** Write kinds of input and result first. Add exact values only when the basis or test data gives them, and keep test data apart from steps.
3. **Expected results come from the basis** or the agreed oracle, specific enough that two people reach the same verdict. If the basis gives none, leave a placeholder and list it as a question. Never invent one.
4. **Include the negative cases** the wording didn't mention: invalid partitions, values on both sides of each boundary, invalid transitions where the criterion asks for them.
5. **Tag and label** using [references/tags.md](references/tags.md) (DS-TMPL-002). Every test carries:
   - the Jira key (`@PROJ-123`) and the risk ID (`@risk-AR-01`), copied from the story;
   - the technique (`@technique:boundary-value`) and the coverage items it covers;
   - the AI-generated label;
   - identifiers `@fs-<area>` and `@tc-<nnn>`.
   
   Put all of these in tags or fields. Comments hold the tester's reasoning only.
6. **Priority from the risk rating** (which overrides DS-AT-005). Write `@priority-<rating>` from the rating of the linked risk (DS-RULE-006).
7. **Self-check against the quality criteria** (DS-AC-007): correct, feasible, necessary, understandable, traceable, consistent, precise, complete (data and a clear expected result) and concise. Look for the known failure modes:
   - near-duplicate rows that inflate counts without new coverage;
   - a risk area the tests consistently miss;
   - missing negative cases;
   - quality characteristics left out (accessibility, security, usability).

**Output.**
1. The tests in the chosen format, labelled AI-generated.
2. A coverage note: technique, criterion, items covered ÷ items identified, beside the acceptance criteria covered.
3. Open questions: ambiguous or untestable basis items, missing expected results.
4. A provisional feature-set grouping, if useful.
5. The decisions left to people: technique sufficiency, coverage.

**Done when** every coverage item maps to at least one test, every test has its Jira key, risk ID, technique tag and AI-generated label, no expected result is invented, and the output says a qualified tester must review every test before use.

**Stop and ask** (DS-AT-005) when:
- a requirement has no identifiable acceptance criterion: send it to test analysis and tag any held scenario `@untestable`;
- the strategy's technique selection isn't available;
- the requirement is structural or about performance, which this format doesn't suit;
- the product is safety-critical or regulated, or is High or Extreme tier: the organisation can allow agents less autonomy there, so confirm what you may draft;
- the input contains personal or sensitive data: ask for de-identified data before drafting.

## AI features and rule or knowledge bases

**Scope boundary**. This skill designs:
- functional tests of AI features: the user interface, citations shown, refusals handled, human-in-the-loop controls;
- metamorphic tests where there is no exact expected answer;
- static checks of a knowledge graph or a business rules capability.

AI evaluation design (benchmark datasets, gold answers, LLM evaluators, red-team sets, thresholds) and the AI-specific test levels follow the organisation's AI evaluation framework. Say so, and offer only a general-knowledge answer, labelled as such. Read [references/ai-and-knowledge-bases.md](references/ai-and-knowledge-bases.md) for the oracle strategies, the AI test levels and the rule-base defect list.

**AI feature tests.**
1. Design the deterministic parts with the usual techniques and *Draft tests*: whether a citation appears, whether a refusal message shows, whether escalation to a person works.
2. For behaviour with no exact expected answer, **choose the oracle** and record it (DS-PRAC-006). Prefer metamorphic relations (DS-TECH-009): for example, rephrasing a question without changing its meaning doesn't change the substance of the answer. Write each relation, its source cases and its follow-up cases. In Gherkin, put the inputs in `Examples` and the relation in the `Then`.
3. One case per relation isn't enough. Plan many source cases, for example drawn at random from realistic questions (DS-TECH-010).
4. **Report results** as a pass rate with the number of cases and a confidence interval (DS-RULE-007). Fewer than about 30 cases rarely supports a figure.
5. Cases that become evaluation cases move to the organisation's evaluation dataset library. Mark them for handover rather than finishing them here.

You may write test variants of benchmark questions for SME approval on a Medium-tier product, with one reviewer. Thresholds, gold answers and guardrails stay unchanged.

**Rule and knowledge base static testing** (DS-PRAC-008).
1. Check for every problem in the defect list: contradiction, ambiguity, redundancy, subsumption, impossible conditions, unreachable rules, dead rules, cycles and incorrect items.
2. Model the rules as a decision table and use the checksum to expose gaps and overlaps (DS-TECH-005).
3. For the knowledge graph, propose queries for orphaned entities, duplicates, broken relationships, cycles and items with no recorded source, alongside any graph checks in the AI evaluation framework.
4. List what static checks can't settle as dynamic tests to draft.

**Output.** Each finding with the rule or item, the problem type and the evidence. Then the dynamic tests proposed. A domain expert confirms each finding.

**Done when** every problem type has been checked and reported as found or not found, every AI-feature test names its oracle, and every item outside the scope boundary is handed to the AI evaluation framework rather than designed here.
