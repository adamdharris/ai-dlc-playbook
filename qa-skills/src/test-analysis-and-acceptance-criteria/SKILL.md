---
name: test-analysis-and-acceptance-criteria
description: Test analysis of a Jira story or requirement. Use to write or review acceptance criteria and check testability before a story is pulled into In progress; break a story into test conditions by feature set, traced to the test basis; establish the test basis and choose a test oracle; set condition priority from the risk rating; specify test data and environment needs; or prepare a three amigos refinement.
---

# Test analysis and acceptance criteria

This skill decides *what* to test for a story or requirement (DS-PROC-001). Techniques, tests and Gherkin belong to test-case-design; reviewing finished tests to test-design-review.

## First, pick the branch

- Acceptance criteria to write or check, or requirements to check for testability: **acceptance criteria and testability**.
- What to test, or a list of test conditions: **test conditions**.
- What the tests are based on, or how pass or fail is decided: **test basis and oracle**.
- How important a condition is, or `@priority-` labels: **priority**.
- What data or environment the tests need: **test data and environment**.
- Refinement with a BA and developer: **three amigos**.

Requests often span branches ("analyse this story" means basis, conditions and priority). Run them in order: basis, acceptance criteria, conditions, priority, data and environment.

**Inputs for every branch.** The Jira story (key, description, acceptance criteria and linked items) and the risk IDs and ratings it touches. Ask for whichever is missing. Check linked items and sub-tasks for criteria before reporting one missing (DS-AT-004).

**Where results go** (DS-DEC-001): acceptance criteria in the Jira story; test conditions and tests in tests linked to the story; feature sets as test sets by feature area. Produce no separate test design document. Where the organisation layer maps these to its own tools and process, follow it.

## Acceptance criteria and testability

This is the check behind the pull criteria for In progress.

### Write acceptance criteria

1. Draft criteria in plain language, as `Given / When / Then` scenarios or as rules, as the team already does (DS-ACT-006).
2. Cover, where relevant (DS-AC-006): functional behaviour, including invalid input; quality characteristics, each with a measure; the main scenario plus important alternatives and exceptions; business rules with their conditions; and what must not happen.
3. Take every expected result from the story, the BA or the Product Owner. Where none of them states it, write the criterion as an open question for the BA, not as an invented value.
4. Label the draft a proposal for the tester, BA and developer to agree in refinement.
5. Run the review below on your own draft.

### Review acceptance criteria

1. **The story.** Check it against INVEST (DS-ACT-006).
2. **The criteria.** Apply every row of [references/acceptance-criteria-checklist.md](references/acceptance-criteria-checklist.md) (DS-CHK-002). Give each row met, partly met, not met or not applicable, with the quoted text. Row 10 is met only when the story carries its risk ID.
3. **Pass or fail.** A criterion passes only if a tester could record a clear pass or fail against it. Quote each ambiguous word and say what measure is missing.
4. **Topics left out.** A relevant topic (behaviour, quality, workflow, business rule) with no criterion and no stated reason is a finding (DS-AC-006).

### Check requirement testability

Use this when conditions or tests already reference requirements (DS-AT-004, DS-RULE-003).

1. For each requirement used as a test condition, find an identifiable acceptance criterion. Accept any form: prose, scenario or table.
2. A reworded requirement is not its criterion, and an existing test doesn't make a requirement testable. Report the gap even when the test looks reasonable.
3. For each gap, draft a test-basis issue: the Jira key, the requirement text, the conditions that reference it, and what is missing.
4. Report the gaps and leave the criterion's wording to the team; draft it only if the user asks (the **write** steps).
5. The tester raises the issue and marks the tests blocked. A blocked scenario carries `@untestable` (DS-TMPL-002). Whether a requirement is testable is a person's judgement (DS-DEC-004); you only find candidates.

**Done when** every criterion has a checklist result with quoted text, every ambiguous word is quoted, and every requirement used as a condition has either its criterion or a drafted test-basis issue (DS-AC-003).

**Output.**
1. Proposed criteria (write) or the checklist table (review).
2. The INVEST result.
3. The drafted test-basis issues.
4. Questions for the BA or Product Owner.

**Stop and ask** when:
- many requirements lack criteria: that points to a requirements-quality problem, so raise it as one finding for the Test Lead rather than a long list of gaps (DS-AT-004);
- the user hasn't said how the organisation raises a test-basis issue: the bundles leave the route undefined (DS-RULE-003), so ask rather than assume.

## Test conditions

1. Establish the test basis first (next branch). Split the test object into feature sets, following the product's own structure. Each feature set has an identifier, an objective, a priority and its basis references. It becomes an test Set or a Gherkin feature file (DS-ACT-002).
2. Within each feature set, list the test conditions: each distinct business rule, boundary, state change, scenario or quality characteristic the basis states. Keep splitting until one test technique could be applied to each condition.
3. **Trace each condition** to the basis items it covers: the Jira key plus the acceptance criterion number or scenario name (DS-RULE-002). Record the risk IDs it addresses.
4. **Check the reverse direction.** List every in-scope criterion or requirement with no condition (DS-AC-002).
5. **Identifiers.** Use test keys once tests exist. Before import, use `@fs-<area>` and `@tc-<nnn>`. Keep them unique within the product (DS-RULE-001). A scheme guessed from existing identifiers doesn't count (DS-RULE-004).
6. A condition whose requirement lacks a criterion goes to the testability check, not into design.
7. Set priority (below), then hand the conditions to test-case-design.

**Done when** every condition has an identifier, a basis reference and a risk reference (or "no registered risk"), and every in-scope basis item has a condition.

**Output.** A table per feature set: ID, condition, basis (Jira key and criterion), risk ID, proposed priority, oracle. Then the basis items with no condition and conditions with no basis. Label it assistant-drafted, for the tester to review.

## Test basis and oracle

1. **Name the test basis** (DS-ACT-001). The story's acceptance criteria are the primary basis (DS-PROC-002). Add what applies: designs and interface specifications, the risk, existing behaviour, user profiles and past defects.
2. **Check it is good enough.** For each item that is missing, ambiguous or contradicts another, draft a test-basis issue (DS-RULE-003). Leave the gap open; don't guess the intended behaviour.
3. **Undocumented behaviour.** Build a model of the expected behaviour (rules, states or scenarios) for the BA to review. It joins the basis only once reviewed.
4. **Choose the oracle** for each condition or group: the source of expected results (DS-PRAC-006).
   - Where the basis gives exact expected results, use them.
   - Otherwise propose a strategy from [references/oracle-strategies.md](references/oracle-strategies.md): pseudo-oracle, back-to-back, model-based, property-based, metamorphic or human.
   - The code under test is never its own oracle.
   - Record the oracle chosen, so a reader can judge how much a pass means.
5. **AI features.** For functional tests of an AI feature (the interface, citations shown, refusals, human-in-the-loop controls), the oracle strategies apply. Cases that become evaluation cases move to the organisation's evaluation dataset library and follow its AI evaluation framework.

**Done when** every basis item is referenced, every gap has a drafted issue, and every condition has a named oracle.

## Priority

1. For each condition, find the risk it addresses (DS-ACT-003). You propose; the tester sets the priority.
2. Propose its priority as the risk rating of that risk, unchanged: `@priority-low`, `-medium`, `-high` or `-extreme` (DS-RULE-006).
3. **Several risks with different ratings.** Propose one rating and give the reason. The choice is a judgement the tester records (DS-AC-004).
4. **No registered risk.** Write "no registered risk" in place of a priority. Ask whether it reveals a risk missing from the risk register; if so, the product-risk-assessment skill applies.
5. Order the conditions by priority. Higher priority means earlier and more thorough: stronger coverage, more techniques, more independent review. The strategy sets how much more in proportion to risk, not as a quota (DS-HEUR-001).

**Done when** every condition has a proposed risk rating with its risk ID, or "no registered risk", and every multi-risk choice has a reason.

## Test data and environment

Use this once conditions or tests exist (DS-ACT-007).

1. **Test data**, for each feature set or group of tests:
   - the data each coverage item needs, including invalid data for negative tests;
   - how close to production it must be, and whether synthetic data covers the patterns and outliers that matter;
   - dependencies, time-sensitive values and data that ages;
   - how it is set up, reset and disposed of, kept apart from the test steps (for example as a precondition in the test management tool).
2. **Personal and sensitive data.** State whether the data must be synthetic, pseudonymised or anonymised. The bundles don't hold the organisation's test data policy, so ask the user which applies. Use only synthetic or anonymised values in your output.
3. **Environment.** List the items needed (software, services, interfaces, data, tools), who provides each, when and for how long, and how each differs from production. Where a dependency won't be available, propose a stub or simulated service.
4. Record the needs on the tests or in the release test plan, early enough to be provided.

Building and managing environments is outside the bundles: label any advice on it as general knowledge.

**Done when** every feature set has its data needs, every needed environment item has a provider and a timing, and every production difference is stated.

## Three amigos

The tester, BA and developer agree the acceptance criteria and the tests before build (DS-PROC-002).

1. **Prepare.** From the story, draft questions under three headings (DS-ROLE-002):
   - business: what problem are we solving?
   - development: how will it be built, and what is hard to test?
   - testing: how could it fail, what happens at the edges, what must not happen?
2. **Map the test ideas** where it helps, as an indented outline (feature, then rules, edges, risks and data). It shows gaps and overlaps. Transfer the agreed conditions into the test management tool so they can be traced (DS-PRAC-005).
3. **Agree acceptance criteria** using the acceptance criteria branch. Give each criterion a concrete example (DS-PRAC-001).
4. **Derive the tests**: positive cases first, then negative cases, then quality characteristics. Record the risk ID on the story (DS-PRAC-001).
5. **Check readiness to pull.** The story has agreed, testable criteria and its risk ID.

**Done when** every question has an owner (BA, developer or tester), every criterion has an example, and the story either meets the pull criteria or has a list of what's missing.

**Output.** The questions by perspective, the outline, the proposed criteria with examples, the risks to confirm, and the pull-readiness result.
