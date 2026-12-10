---
type: index
bundle: test-design
prefix: DS
version: 0.3
status: draft
---

# Test design starter bundle

**Status: draft.** All 88 baseline concepts are drafted and awaiting review.

## Scope

How testers turn a test basis into well-chosen, traceable tests:

- analysing the test basis into test conditions, and setting their priority from product risk;
- choosing and applying test design techniques: data-based, behaviour-based, rule-based, structure-based and experience-based;
- designing tests collaboratively from acceptance criteria while work flows;
- session-based exploratory testing;
- representing tests, including Gherkin where the organisation uses it;
- choosing test oracles, and specifying test data and environment needs;
- reviewing test design and reporting coverage honestly.

**Not in this bundle:** test management (planning, monitoring, reporting and completion), which is in the test management bundle; writing automated test code (the test automation bundle); and the design of AI evaluation datasets and evaluators, which belongs in the organisation's AI assurance framework.

## Layers

The baseline (every folder except the organisation folder) draws on the public sources in the [source register](sources/source-register.md). The organisation folder records the organisation's own decisions, the mapping of this bundle onto its tools and delivery process, and worked examples. See [conventions](../_shared/conventions.md), section 5.

## Reading order

1. This index and the source register.
2. `process/`: test analysis and design, collaborative design, and exploratory testing.
3. `techniques/`: the test design techniques and their coverage measures.
4. `rules/` and `acceptance-criteria/`: what good test design looks like.
5. `templates/`: charters, test cases and checklists.
6. The organisation folder: how the organisation applies the bundle.

## Concept register

| ID | Type | Title | Obligation | Confidence | Status |
|---|---|---|---|---|---|
| [DS-DEC-001](decisions/DS-DEC-001-test-design-lives-in-tools.md) | decision | Test design lives in the tools, not in a design specification document | mandatory | high | draft |
| [DS-DEC-002](decisions/DS-DEC-002-gherkin-recommended-not-required.md) | decision | Gherkin is recommended, not required, for black-box test cases | recommended | high | draft |
| [DS-DEC-003](decisions/DS-DEC-003-organisation-values-in-organisation-layer.md) | decision | Organisation-specific values are read from the organisation layer | mandatory | high | draft |
| [DS-DEC-004](decisions/DS-DEC-004-assistants-draft-people-decide.md) | decision | Assistants draft and check; people decide priority, technique, testability and coverage | mandatory | high | draft |
| [DS-PROC-001](process/DS-PROC-001-test-analysis-and-design.md) | process | Test analysis and design | mandatory | high | draft |
| [DS-PROC-002](process/DS-PROC-002-collaborative-test-design-in-flow.md) | process | Collaborative test design in continuous flow | recommended | high | draft |
| [DS-PROC-003](process/DS-PROC-003-session-based-exploratory-testing.md) | process | Session-based exploratory testing | recommended | high | draft |
| [DS-ACT-001](activities/DS-ACT-001-establish-test-basis-and-oracle.md) | activity | Establish the test basis and the test oracle | mandatory | high | draft |
| [DS-ACT-002](activities/DS-ACT-002-identify-and-group-test-conditions.md) | activity | Identify and group test conditions | mandatory | high | draft |
| [DS-ACT-003](activities/DS-ACT-003-set-priority-from-product-risk.md) | activity | Set test condition priority from product risk | mandatory | high | draft |
| [DS-ACT-004](activities/DS-ACT-004-select-test-techniques.md) | activity | Select test techniques | mandatory | high | draft |
| [DS-ACT-005](activities/DS-ACT-005-design-test-cases.md) | activity | Design test cases | mandatory | high | draft |
| [DS-ACT-006](activities/DS-ACT-006-write-and-review-acceptance-criteria.md) | activity | Write and review acceptance criteria | mandatory | high | draft |
| [DS-ACT-007](activities/DS-ACT-007-specify-test-data-and-environment-needs.md) | activity | Specify test data and environment needs | recommended | high | draft |
| [DS-ACT-008](activities/DS-ACT-008-run-an-exploratory-session.md) | activity | Run an exploratory session | recommended | high | draft |
| [DS-ACT-009](activities/DS-ACT-009-select-regression-tests-for-a-change.md) | activity | Select regression tests for a change | recommended | high | draft |
| [DS-ACT-010](activities/DS-ACT-010-review-test-design.md) | activity | Review test design | recommended | high | draft |
| [DS-TECH-001](techniques/DS-TECH-001-equivalence-partitioning.md) | technique | Equivalence partitioning | recommended | high | draft |
| [DS-TECH-002](techniques/DS-TECH-002-boundary-value-analysis.md) | technique | Boundary value analysis | recommended | high | draft |
| [DS-TECH-003](techniques/DS-TECH-003-domain-testing.md) | technique | Domain testing | recommended | high | draft |
| [DS-TECH-004](techniques/DS-TECH-004-combinatorial-testing.md) | technique | Combinatorial testing | recommended | high | draft |
| [DS-TECH-005](techniques/DS-TECH-005-decision-table-testing.md) | technique | Decision table testing | recommended | high | draft |
| [DS-TECH-006](techniques/DS-TECH-006-state-transition-testing.md) | technique | State transition testing | recommended | high | draft |
| [DS-TECH-007](techniques/DS-TECH-007-scenario-based-testing.md) | technique | Scenario-based testing | recommended | high | draft |
| [DS-TECH-008](techniques/DS-TECH-008-crud-testing.md) | technique | CRUD testing | recommended | high | draft |
| [DS-TECH-009](techniques/DS-TECH-009-metamorphic-testing.md) | technique | Metamorphic testing | recommended | high | draft |
| [DS-TECH-010](techniques/DS-TECH-010-random-testing.md) | technique | Random testing | recommended | medium | draft |
| [DS-TECH-011](techniques/DS-TECH-011-statement-and-branch-testing.md) | technique | Statement and branch testing | recommended | high | draft |
| [DS-TECH-012](techniques/DS-TECH-012-error-guessing.md) | technique | Error guessing | recommended | high | draft |
| [DS-TECH-013](techniques/DS-TECH-013-checklist-based-testing.md) | technique | Checklist-based testing | recommended | high | draft |
| [DS-GLOSS-001](glossary/DS-GLOSS-001-test-basis.md) | glossary-term | Test basis | n/a | high | draft |
| [DS-GLOSS-002](glossary/DS-GLOSS-002-test-condition.md) | glossary-term | Test condition | n/a | high | draft |
| [DS-GLOSS-003](glossary/DS-GLOSS-003-test-case.md) | glossary-term | Test case | n/a | high | draft |
| [DS-GLOSS-004](glossary/DS-GLOSS-004-test-oracle.md) | glossary-term | Test oracle | n/a | high | draft |
| [DS-GLOSS-005](glossary/DS-GLOSS-005-coverage-item-and-coverage.md) | glossary-term | Coverage item and coverage | n/a | high | draft |
| [DS-GLOSS-006](glossary/DS-GLOSS-006-acceptance-criteria.md) | glossary-term | Acceptance criteria | n/a | high | draft |
| [DS-GLOSS-007](glossary/DS-GLOSS-007-exploratory-testing.md) | glossary-term | Exploratory testing | n/a | high | draft |
| [DS-GLOSS-008](glossary/DS-GLOSS-008-test-charter.md) | glossary-term | Test charter | n/a | high | draft |
| [DS-GLOSS-009](glossary/DS-GLOSS-009-feature-set.md) | glossary-term | Feature set | n/a | medium | draft |
| [DS-GLOSS-010](glossary/DS-GLOSS-010-testing-quadrants.md) | glossary-term | Testing quadrants | n/a | high | draft |
| [DS-GLOSS-011](glossary/DS-GLOSS-011-gherkin.md) | glossary-term | Gherkin | n/a | high | draft |
| [DS-GLOSS-012](glossary/DS-GLOSS-012-experience-based-test-technique.md) | glossary-term | Experience-based test technique | n/a | high | draft |
| [DS-ROLE-001](roles/DS-ROLE-001-tester-test-analyst.md) | role | Tester (test analyst) | n/a | high | draft |
| [DS-ROLE-002](roles/DS-ROLE-002-whole-team.md) | role | Whole team | n/a | high | draft |
| [DS-RULE-001](rules/DS-RULE-001-unique-identifiers.md) | rule | Feature sets, test conditions and test cases have unique identifiers | mandatory | high | draft |
| [DS-RULE-002](rules/DS-RULE-002-conditions-trace-to-test-basis.md) | rule | Test conditions trace to the test basis | mandatory | high | draft |
| [DS-RULE-003](rules/DS-RULE-003-conditions-need-acceptance-criteria.md) | rule | Test conditions need an identifiable acceptance criterion; untestable items are raised | mandatory | high | draft |
| [DS-RULE-004](rules/DS-RULE-004-identification-scheme-defined.md) | rule | The identification scheme is defined | mandatory | high | draft |
| [DS-RULE-005](rules/DS-RULE-005-techniques-follow-strategy.md) | rule | Techniques follow the test strategy | mandatory | high | draft |
| [DS-RULE-006](rules/DS-RULE-006-priority-from-product-risk.md) | rule | Test condition priority comes from product risk | mandatory | high | draft |
| [DS-RULE-007](rules/DS-RULE-007-coverage-claims-name-criterion.md) | rule | Coverage claims name their criterion and sit beside requirements coverage | mandatory | high | draft |
| [DS-RULE-008](rules/DS-RULE-008-record-exploratory-testing.md) | rule | Record exploratory testing | recommended | high | draft |
| [DS-PRAC-001](practices/DS-PRAC-001-collaboration-based-test-design.md) | practice | Collaboration-based test design | recommended | high | draft |
| [DS-PRAC-002](practices/DS-PRAC-002-gherkin-structure-for-test-design.md) | practice | Gherkin structure for test design | recommended | high | draft |
| [DS-PRAC-003](practices/DS-PRAC-003-gherkin-patterns-by-technique.md) | practice | Gherkin patterns by technique | recommended | medium | draft |
| [DS-PRAC-004](practices/DS-PRAC-004-importing-gherkin-into-test-management.md) | practice | Importing Gherkin into a test management tool | recommended | medium | draft |
| [DS-PRAC-005](practices/DS-PRAC-005-mind-maps-for-test-ideas.md) | practice | Mind maps for test ideas | recommended | medium | draft |
| [DS-PRAC-006](practices/DS-PRAC-006-choosing-a-test-oracle.md) | practice | Choosing a test oracle | recommended | high | draft |
| [DS-PRAC-007](practices/DS-PRAC-007-tool-and-ai-assisted-test-design.md) | practice | Tool-assisted and AI-assisted test design | recommended | high | draft |
| [DS-HEUR-001](practices/DS-HEUR-001-higher-priority-earlier-and-more-thoroughly.md) | heuristic | Higher priority, earlier and more thoroughly | heuristic | medium | draft |
| [DS-HEUR-002](practices/DS-HEUR-002-experience-complements-systematic.md) | heuristic | Experience-based techniques complement systematic ones | heuristic | medium | draft |
| [DS-HEUR-003](practices/DS-HEUR-003-systematic-techniques-guide-exploration.md) | heuristic | Use systematic techniques to guide exploration | heuristic | medium | draft |
| [DS-HEUR-004](practices/DS-HEUR-004-exploratory-coverage-unknown-unless-recorded.md) | heuristic | Exploratory coverage is unknown unless recorded | heuristic | medium | draft |
| [DS-HEUR-005](practices/DS-HEUR-005-combine-techniques.md) | heuristic | Combine techniques | heuristic | medium | draft |
| [DS-METRIC-001](metrics/DS-METRIC-001-exploratory-session-measures.md) | metric | Exploratory session measures | recommended | medium | draft |
| [DS-METRIC-002](metrics/DS-METRIC-002-coverage-measures-by-technique.md) | metric | Coverage measures by technique | recommended | high | draft |
| [DS-AC-001](acceptance-criteria/DS-AC-001-identifiers-unique-and-conformant.md) | acceptance-criterion | Identifiers are unique and conformant | mandatory | high | draft |
| [DS-AC-002](acceptance-criteria/DS-AC-002-conditions-trace-to-basis.md) | acceptance-criterion | Every test condition traces to the test basis | mandatory | high | draft |
| [DS-AC-003](acceptance-criteria/DS-AC-003-requirements-have-acceptance-criteria.md) | acceptance-criterion | Referenced requirements have acceptance criteria | mandatory | high | draft |
| [DS-AC-004](acceptance-criteria/DS-AC-004-priority-from-risk-techniques-per-strategy.md) | acceptance-criterion | Priority comes from risk; techniques are as in the strategy | mandatory | high | draft |
| [DS-AC-005](acceptance-criteria/DS-AC-005-tests-relevant-coverage-honest.md) | acceptance-criterion | Tests are relevant and coverage is reported honestly | mandatory | high | draft |
| [DS-AC-006](acceptance-criteria/DS-AC-006-acceptance-criteria-testable.md) | acceptance-criterion | Acceptance criteria are testable | mandatory | high | draft |
| [DS-AC-007](acceptance-criteria/DS-AC-007-test-cases-meet-quality-criteria.md) | acceptance-criterion | Test cases meet the quality criteria | mandatory | high | draft |
| [DS-AT-001](agent-tasks/DS-AT-001-test-design-reviewer.md) | agent-task | Test design reviewer | n/a | medium | draft |
| [DS-AT-002](agent-tasks/DS-AT-002-traceability-and-coverage-validator.md) | agent-task | Traceability and coverage validator | n/a | medium | draft |
| [DS-AT-003](agent-tasks/DS-AT-003-identifier-and-tag-validator.md) | agent-task | Identifier and tag validator | n/a | medium | draft |
| [DS-AT-004](agent-tasks/DS-AT-004-requirement-testability-checker.md) | agent-task | Requirement testability checker | n/a | medium | draft |
| [DS-AT-005](agent-tasks/DS-AT-005-black-box-test-case-drafter.md) | agent-task | Black-box test case drafter | n/a | medium | draft |
| [DS-AT-006](agent-tasks/DS-AT-006-exploratory-charter-drafter.md) | agent-task | Exploratory charter drafter | n/a | medium | draft |
| [DS-AT-007](agent-tasks/DS-AT-007-technique-and-coverage-reviewer.md) | agent-task | Technique and coverage reviewer | n/a | medium | draft |
| [DS-TMPL-001](templates/DS-TMPL-001-test-charter-and-session-sheet.md) | template | Test charter and session sheet | recommended | high | draft |
| [DS-TMPL-002](templates/DS-TMPL-002-test-design-tag-vocabulary.md) | template | Test design tag vocabulary | recommended | medium | draft |
| [DS-TMPL-003](templates/DS-TMPL-003-test-case.md) | template | Test case (high-level and low-level) | recommended | high | draft |
| [DS-CHK-001](templates/DS-CHK-001-test-design-review-checklist.md) | checklist | Test design review checklist | recommended | high | draft |
| [DS-CHK-002](templates/DS-CHK-002-acceptance-criteria-checklist.md) | checklist | Acceptance criteria checklist | recommended | high | draft |
| [DS-PRAC-008](practices/DS-PRAC-008-static-testing-of-rule-and-knowledge-bases.md) | practice | Static testing of rule and knowledge bases | recommended | high | draft |
| [DS-PRAC-009](practices/DS-PRAC-009-ai-specific-test-levels-and-types.md) | practice | AI-specific test levels and test types | recommended | medium | draft |
| [DS-TECH-014](techniques/DS-TECH-014-syntax-testing.md) | technique | Syntax testing | recommended | medium | draft |

## Change log

| Version | Date | Change |
|---|---|---|
| 0.1 | 2026-10-28 | Structure, conventions and checks in place; no concepts yet |
| 0.2 | 2026-10-28 | 85 concepts drafted from the ISTQB CTFL v4.0 and CTAL-TA v4.0 syllabi, ISO/IEC/IEEE 29119 and the Gherkin reference |
| 0.3 | 2026-10-28 | From ISO/IEC TS 42119-2: static testing of rule and knowledge bases, AI-specific test levels and types, and syntax testing added; combinatorial, decision table and structural techniques extended; AI results reported with confidence intervals; back-to-back testing added as an oracle |
