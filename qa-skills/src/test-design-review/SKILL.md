---
name: test-design-review
description: Test design review. Use to review tests or Gherkin feature files, for example in a pull request, against the test design review checklist; validate traceability from tests to Jira stories and acceptance criteria and measure coverage; validate identifiers and tags (@the organisation-, @risk-, @priority-, @fs/@tc, AI-generated label); or check technique use and coverage figures before they are reported.
---

# Test design review

## First, identify the job

Several jobs often run together on one pull request; run each that applies and report each separately.

- **Review test design** ("review this PR / these tests"): the checklist.
- **Traceability and coverage** ("which stories have no tests?"): links both ways, requirements coverage.
- **Identifiers and tags** ("check the tags before import"): the organisation's tag vocabulary (DS-TMPL-002).
- **Technique and coverage claims** ("is the BVA right?", "can we say 100%?").

**Confirm it is test design**: test conditions, manual or Cucumber tests, feature files or charters. An execution log or defect list isn't: stop and ask (DS-AT-001).

**Where test design lives** (DS-DEC-001): tests linked to the Jira story; feature files in the product repository; techniques in the product test strategy; acceptance criteria on the story. A missing design specification document is never a finding. Information held somewhere that plainly serves the purpose, such as a tag instead of a field, counts as present. For where an item belongs at the organisation, follow its organisation layer.

**What stays with people in every job** (DS-AT-001, DS-AT-002, DS-AT-003, DS-AT-007): priorities, technique choice, whether a requirement is testable, whether coverage is sufficient, and any edit to tests, identifiers or tags. Report the finding, name who decides, and leave the material unchanged.

**Inputs to ask for** when missing: the tests (the test management tool export or feature files); the in-scope Jira stories with acceptance criteria; the risk register; and the product test strategy.

## Review test design (pull request or peer review)

Feature files go through pull-request review; tests through peer review (DS-ACT-010). For a High or Extreme risk area, the reviewer is independent of the author.

1. **Checklist.** Apply every one of the 12 rows of [references/review-checklist.md](references/review-checklist.md) (DS-CHK-001). Give each a result with the evidence: test key, scenario or file and line, and the quoted text.
   - Check every row against every test. A sample is not a review.
   - Judge content: a field or step holding placeholder text (`TBC`, `<value>`, "expected result as per story") is not met.
   - A judgement row is never met merely because something is present. Rows 6, 8, 9 and 10 are judgement rows.
   - Mark a row not applicable only when it plainly doesn't apply, and say why. Add no rows of your own.
   - For rows 2, 3, 4, 6 and 7, run the matching job below and summarise its result in the row.
2. **Test case quality** (DS-AC-007, row 10). Flag a test that is ambiguous, duplicates another, has no clear expected result, lacks its test data, or can't be run. For the fields a manual test should hold, and how a Gherkin feature carries test design, use [references/test-case-forms.md](references/test-case-forms.md).
3. **Expected results** (row 9). Each comes from a stated oracle, usually the story's acceptance criterion, and is specific enough that two people reach the same verdict.
4. **Priority** (row 5, DS-RULE-006). Each `@priority-` value equals the risk rating of the risk in its `@risk-` tag; where several risks apply, a reason is recorded. Report a mismatch for the tester to fix.
5. **AI-generated tests** (row 12). They carry the AI-generated label and show a human review (PR approval or recorded peer review). An agent's own check is not that review.
6. **Data** (row 11). Flag personal or sensitive data in test data, steps or examples. Report the location, not the value.

**Output.**
1. The checklist table: row, check, result, evidence.
2. Findings per test or scenario, worst first, each with its row and concept ID.
3. The items a person must decide, reviewed before findings go on the PR or to the author: every judgement row and every row partly met or not met.

**Done when** all 12 rows have a result and evidence, every submitted test has been checked against every row, and every finding names its test and concept.

**Stop and ask** when most rows have no evidence, which suggests missing inputs (stories, strategy or register), or when the reviewer of a High or Extreme area is the author.

## Validate traceability and coverage

1. **List the in-scope test basis**: the Jira stories, requirements and acceptance criteria for the work item, feature or release. If you can't list it, stop and ask.
2. **Trace both ways** (DS-RULE-002, DS-AC-002, DS-AT-002).
   - Each test or scenario carries a Jira key (`@PROJ-123` tag or a requirement link in the test management tool). Report each test with none.
   - Each in-scope story or acceptance criterion has one or more tests. Report each with none.
   - Each feature (`@fs-`, test Set) names the features it covers.
   - Match by identifier. An unambiguous title match counts only when marked "uncertain"; similar wording alone is never a trace.
   - If links live in an external record (the test management tool coverage, a traceability export) you haven't been given, ask for it. Its absence is not zero traceability.
3. **Acceptance criteria** (DS-RULE-003, DS-AC-003, DS-AT-004). Each referenced story has an identifiable criterion in any form (prose, Given/When/Then, a table), possibly on a linked item. A reworded story is not a criterion; a test written against a story doesn't make it testable. Where none exists, check an issue was raised and the tests are tagged `@untestable`. If not, draft the issue (story and its tests) for a person to raise; writing criteria and blocking tests stay with people. If many stories lack criteria, stop: that is a requirements-quality problem, not single gaps.
4. **Test objective** (DS-AC-005). Each test serves an identifiable objective: a condition, a criterion or a risk. List any that don't.
5. **Measure requirements coverage**: in-scope basis items with one or more tests ÷ in-scope basis items. Count each basis item once, even when a test traces to two stories. In Gherkin, condition coverage counts scenarios, and technique coverage counts `Examples` rows (DS-PRAC-002).

**Output.** Orphan tests; uncovered basis items; stories without acceptance criteria, with issue status; tests without an objective; requirements coverage as "n of m in-scope stories (x%)", listing what was counted.

**Done when** every test and every in-scope basis item appears in the output as traced, orphan or uncovered, and the coverage figure states what was counted.

**Stop and ask** when the traceability source is unavailable, or the in-scope basis can't be listed.

**Human approval.** A person reviews before any coverage figure is shared.

## Validate identifiers and tags

The scheme is filling the baseline vocabulary in [references/tag-vocabulary.md](references/tag-vocabulary.md) (DS-TMPL-002); read it for the `@technique:` values, free tags and comments. Validate against the documented scheme only, never the pattern most tests follow: that flags the correct minority (DS-RULE-004, DS-AT-003).

1. **Uniqueness** (DS-RULE-001, DS-AC-001). No two feature sets, conditions or tests share an identifier. Imported tests use the test key; before import, `@fs-<area>` on features and `@tc-<nnn>` on scenarios, unique within the repository.
2. **Controlled tags, from the organisation values**. Differences of case and spacing are allowed.
   - Requirement: the bare Jira key, for example `@PROJ-123`, so the test management tool creates the requirement link. A prefixed form such as `@jira-PROJ-123` arrives only as a label: report it.
   - Risk: `@risk-` plus a risk ID, for example `@risk-AR-01`, checked against the risk register when available.
   - Priority: `@priority-low`, `-medium`, `-high` or `-extreme`,    the risk rating of the risk, held as a label, not the Jira priority field.
     - AI-generated: the label the organisation requires on assistant-drafted tests. If you don't know the team's label name, ask, then report presence or absence against it.
   - Test type: a label in the test management tool (functional, regression, accessibility...).
   - Both the Jira key and the risk ID are present: the readiness record joins on them.
3. **Placement** (DS-TMPL-002). `@fs-` sits on the `Feature`; `@tc-` and `@technique:` on the `Scenario` or `Scenario Outline`. A key, risk, priority or identifier in a `#` comment doesn't count: tools can't read it.
4. **Re-import.** Report scenarios without a stable identifier tag: re-import needs one to match existing tests instead of duplicating them.

**Output.** Exceptions only, each with location and matched text: duplicate, missing or non-conforming identifiers; controlled tags outside the vocabulary; missing Jira key or risk ID; tags in comments. Then the scheme used.

**Done when** every identifier and every controlled tag in the material has been checked, and every exception gives its location.

**Stop and ask** when the product uses a scheme other than the scheme in DS-TMPL-002 and it isn't written down. An undocumented scheme is itself the finding (DS-AC-001).

**Human approval.** A person confirms before any identifier or tag is changed.

## Review technique choice and coverage claims

An independent check of declared techniques and coverage figures (DS-AT-007). Coverage definitions by technique, and how each fits Gherkin, are in [references/coverage-measures.md](references/coverage-measures.md) (DS-METRIC-002).

1. **Techniques match the strategy** (DS-RULE-005, DS-AC-004). Compare each `@technique:` tag or the test management tool field with the techniques the product test strategy sets for that risk or feature. A technique not in the strategy, with no strategy update, is a finding. Whether it was the right technique is for the author and Test Lead.
2. **Techniques applied correctly.** Apply the declared technique's coverage definition mechanically: both sides of each declared boundary; one `Examples` row per decision table column or declared partition. Score only against what the author declared. List a suspected missing partition or boundary separately, as an advisory candidate.
3. **State transition** coverage needs a state model; transition scenarios alone aren't it. **Structural** coverage comes only from code coverage tools.
4. **Coverage figures** (DS-RULE-007, DS-AC-005, DS-METRIC-002). Every figure names its technique and criterion, for example "3-value boundary coverage of payment amount: 100%". Each sits beside requirements coverage, never in place of it. A figure missing either is a finding.
5. **Non-deterministic and AI outputs.** A pass rate gives the number of cases and a confidence interval ("accuracy 89% ± 7% at 95% confidence, n = 120"); under about 30 cases rarely supports a figure. Evaluation design is out of scope (see the organisation's AI evaluation framework).
6. **Exploratory testing** (DS-HEUR-004). As the main testing of a High or Extreme risk area, its coverage is unknown unless the test management tool session records show what was covered. Exploratory effort reported as systematic coverage is a finding.

**Output.** Two separate reports. (1) Technique coverage: per condition, the declared technique, the criterion, items covered ÷ items declared, met or not. (2) Requirements coverage, measured as in the traceability job. Then findings on coverage claims, and advisory technique candidates labelled as advice.

**Done when** every condition with a declared technique has a result, requirements coverage is reported beside it, and every coverage claim in the material has been checked.

**Stop and ask** when declared partitions or rules can't be recovered from the tests, the in-scope basis can't be listed, or most tests have no declared technique.

**Human approval.** A person reviews before any coverage figure is shared. The candidate list is advice only.
