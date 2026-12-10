---
type: index
bundle: test-management
prefix: TM
version: 0.4
status: draft
---

# Test management starter bundle

**Status: draft.** All 77 baseline concepts are drafted and awaiting review. The organisation layer follows.

## Scope

How a test team plans, steers and reports testing in a product delivery organisation that works in continuous flow:

- product risk assessment as the basis of the test approach;
- the organisation's test strategy, and the test strategy for each product;
- release test planning;
- test monitoring and control while work flows, including entry and exit criteria as board policies and pipeline checks;
- test reporting at the organisation's delivery checkpoints, and test completion evidence for release decisions;
- tailoring testing to a product's risk tier.

**Not in this bundle:** test design techniques, test automation, performance testing, test environments and test data, and AI-specific assurance. Those belong in their own bundles or in the organisation's AI assurance framework.

## Layers

The baseline (every folder except the organisation folder) draws on the public sources in the [source register](sources/source-register.md). The organisation folder records the organisation's own decisions, the mapping of this bundle onto its delivery process, and worked examples. See [conventions](../_shared/conventions.md), section 5.

## Reading order

1. This index and the source register.
2. `process/`: the test management processes.
3. `rules/` and `controls/`: what must be true.
4. `templates/`: the test strategy and other outputs.
5. The organisation folder: how the organisation applies the bundle.

## Concept register

| ID | Type | Title | Obligation | Confidence | Status |
|---|---|---|---|---|---|
| [TM-DEC-001](decisions/TM-DEC-001-one-process-light-documentation.md) | decision | One test management process for every delivery style, documented where the information already lives | mandatory | high | draft |
| [TM-DEC-002](decisions/TM-DEC-002-organisation-values-in-organisation-layer.md) | decision | Organisation-specific values are read from the organisation layer | mandatory | high | draft |
| [TM-DEC-003](decisions/TM-DEC-003-top-bands-defined-by-organisation.md) | decision | The organisation defines which risk ratings are the top bands | mandatory | high | draft |
| [TM-PROC-001](process/TM-PROC-001-product-risk-assessment-for-testing.md) | process | Product risk assessment for testing | mandatory | medium | draft |
| [TM-PROC-002](process/TM-PROC-002-test-strategy-and-planning.md) | process | Test strategy and planning | mandatory | medium | draft |
| [TM-PROC-003](process/TM-PROC-003-test-monitoring-and-control-in-flow.md) | process | Test monitoring and control in flow | mandatory | medium | draft |
| [TM-PROC-004](process/TM-PROC-004-test-completion-and-release-evidence.md) | process | Test completion and release evidence | mandatory | medium | draft |
| [TM-ACT-001](activities/TM-ACT-001-set-up-product-risk-register.md) | activity | Set up the product risk register on the organisation's risk matrix | mandatory | medium | draft |
| [TM-ACT-002](activities/TM-ACT-002-identify-product-risks.md) | activity | Identify product risks | mandatory | medium | draft |
| [TM-ACT-003](activities/TM-ACT-003-analyse-risks-owners-treatment.md) | activity | Analyse risks, name owners and agree treatment | mandatory | medium | draft |
| [TM-ACT-004](activities/TM-ACT-004-keep-risks-current.md) | activity | Keep risks current as work is refined | recommended | medium | draft |
| [TM-ACT-005](activities/TM-ACT-005-write-product-test-strategy.md) | activity | Write or update the product test strategy | mandatory | medium | draft |
| [TM-ACT-006](activities/TM-ACT-006-agree-product-test-strategy.md) | activity | Walk through and agree the product test strategy | mandatory | medium | draft |
| [TM-ACT-007](activities/TM-ACT-007-plan-release-testing.md) | activity | Plan release testing | mandatory | medium | draft |
| [TM-ACT-008](activities/TM-ACT-008-monitor-test-progress-and-quality.md) | activity | Monitor test progress and product quality | mandatory | medium | draft |
| [TM-ACT-009](activities/TM-ACT-009-act-on-deviations.md) | activity | Act on deviations: replan, escalate or accept | mandatory | medium | draft |
| [TM-ACT-010](activities/TM-ACT-010-report-test-status.md) | activity | Report test status | mandatory | medium | draft |
| [TM-ACT-011](activities/TM-ACT-011-prepare-completion-evidence.md) | activity | Prepare test completion evidence for a release decision | mandatory | medium | draft |
| [TM-ACT-012](activities/TM-ACT-012-estimate-testing-effort.md) | activity | Estimate testing effort | recommended | medium | draft |
| [TM-ACT-013](activities/TM-ACT-013-scope-testing-for-live-change.md) | activity | Scope testing for a change to a live product | mandatory | medium | draft |
| [TM-GLOSS-001](glossary/TM-GLOSS-001-product-risk-assessment.md) | glossary-term | Product risk assessment | n/a | high | draft |
| [TM-GLOSS-002](glossary/TM-GLOSS-002-test-strategy-and-test-plan.md) | glossary-term | Test strategy and test plan | n/a | high | draft |
| [TM-GLOSS-003](glossary/TM-GLOSS-003-risk-based-testing.md) | glossary-term | Risk-based testing | n/a | high | draft |
| [TM-GLOSS-004](glossary/TM-GLOSS-004-inherent-and-residual-risk.md) | glossary-term | Inherent and residual risk | n/a | medium | draft |
| [TM-GLOSS-005](glossary/TM-GLOSS-005-mtbf-and-software-reliability-engineering.md) | glossary-term | MTBF and software reliability engineering | n/a | medium | draft |
| [TM-GLOSS-006](glossary/TM-GLOSS-006-test-sub-process.md) | glossary-term | Test sub-process | n/a | high | draft |
| [TM-GLOSS-007](glossary/TM-GLOSS-007-explicit-policy.md) | glossary-term | Explicit policy | n/a | high | draft |
| [TM-GLOSS-008](glossary/TM-GLOSS-008-test-completion-evidence.md) | glossary-term | Test completion evidence | n/a | high | draft |
| [TM-TMPL-001](templates/TM-TMPL-001-product-test-strategy.md) | template | Product test strategy | mandatory | medium | draft |
| [TM-ROLE-001](roles/TM-ROLE-001-test-lead.md) | role | Test lead | n/a | medium | draft |
| [TM-ROLE-002](roles/TM-ROLE-002-tester.md) | role | Tester | n/a | medium | draft |
| [TM-ROLE-003](roles/TM-ROLE-003-project-manager-or-delivery-lead.md) | role | Project manager or delivery lead | n/a | medium | draft |
| [TM-ROLE-004](roles/TM-ROLE-004-risk-owner.md) | role | Risk owner | n/a | medium | draft |
| [TM-ROLE-005](roles/TM-ROLE-005-product-owner.md) | role | Product owner | n/a | medium | draft |
| [TM-RULE-001](rules/TM-RULE-001-rate-risks-on-organisation-matrix.md) | rule | Rate risks on the organisation's risk matrix | mandatory | high | draft |
| [TM-RULE-002](rules/TM-RULE-002-risk-owner-not-project-manager.md) | rule | Every risk has an accountable owner who isn't the project manager | mandatory | medium | draft |
| [TM-RULE-003](rules/TM-RULE-003-top-band-residual-risks-drive-approach.md) | rule | Top-band residual risks drive the test approach | mandatory | medium | draft |
| [TM-RULE-004](rules/TM-RULE-004-test-strategy-levels-agree.md) | rule | Test strategies at different levels agree | mandatory | medium | draft |
| [TM-RULE-005](rules/TM-RULE-005-tailoring-recorded-and-approved.md) | rule | Tailoring is recorded and approved | mandatory | high | draft |
| [TM-RULE-006](rules/TM-RULE-006-test-work-traceable.md) | rule | Test work is traceable in the work tracking tool | mandatory | medium | draft |
| [TM-RULE-007](rules/TM-RULE-007-review-test-basis-and-assets.md) | rule | The test basis and test assets are reviewed before they're used | mandatory | medium | draft |
| [TM-RULE-008](rules/TM-RULE-008-status-visible-completion-evidence.md) | rule | Test status is visible continuously, and completion evidence supports each release decision | mandatory | medium | draft |
| [TM-RULE-009](rules/TM-RULE-009-entry-exit-criteria-explicit-policies.md) | rule | Entry and exit criteria are explicit policies | mandatory | high | draft |
| [TM-CTRL-001](controls/TM-CTRL-001-approval-of-product-test-strategy.md) | control | Approval of the product test strategy | mandatory | medium | draft |
| [TM-CTRL-002](controls/TM-CTRL-002-independent-review-before-agreement.md) | control | Independent review of risk assessments and strategies before agreement | mandatory | medium | draft |
| [TM-CTRL-003](controls/TM-CTRL-003-frozen-completion-evidence.md) | control | Release decisions use frozen completion evidence | mandatory | medium | draft |
| [TM-PRAC-001](practices/TM-PRAC-001-risk-based-testing.md) | practice | Risk-based testing | recommended | high | draft |
| [TM-PRAC-002](practices/TM-PRAC-002-identify-risks-by-quality-characteristic.md) | practice | Identify risks by quality characteristic | recommended | high | draft |
| [TM-PRAC-003](practices/TM-PRAC-003-test-as-part-of-each-work-item.md) | practice | Test as part of each work item | recommended | high | draft |
| [TM-PRAC-004](practices/TM-PRAC-004-flow-measures-for-testing.md) | practice | Use flow measures to monitor testing | recommended | high | draft |
| [TM-PRAC-005](practices/TM-PRAC-005-light-current-test-documentation.md) | practice | Keep test documentation light and current | recommended | high | draft |
| [TM-HEUR-001](practices/TM-HEUR-001-workshop-composition-length-follow-up.md) | heuristic | Workshop composition, length and follow-up | heuristic | medium | draft |
| [TM-HEUR-002](practices/TM-HEUR-002-assess-risks-realistically.md) | heuristic | Assess risks realistically | heuristic | medium | draft |
| [TM-HEUR-003](practices/TM-HEUR-003-scope-regression-by-impact-and-severity.md) | heuristic | Scope regression by change impact and defect severity | heuristic | medium | draft |
| [TM-HEUR-004](practices/TM-HEUR-004-document-type-from-content.md) | heuristic | Identify a document's type from its content, not its title | heuristic | medium | draft |
| [TM-AC-001](acceptance-criteria/TM-AC-001-risk-records-cause-and-consequence.md) | acceptance-criterion | Every risk records cause and consequence | mandatory | medium | draft |
| [TM-AC-002](acceptance-criteria/TM-AC-002-risk-has-owner-not-project-manager.md) | acceptance-criterion | Every risk has a named owner who isn't the project manager | mandatory | medium | draft |
| [TM-AC-003](acceptance-criteria/TM-AC-003-ratings-use-organisation-matrix.md) | acceptance-criterion | Ratings use the organisation's risk matrix | mandatory | medium | draft |
| [TM-AC-004](acceptance-criteria/TM-AC-004-top-band-risks-traced.md) | acceptance-criterion | Top-band residual risks are traced into the test approach | mandatory | medium | draft |
| [TM-AC-005](acceptance-criteria/TM-AC-005-strategy-required-sections-or-tailoring.md) | acceptance-criterion | The product test strategy has its required sections, or recorded tailoring | mandatory | medium | draft |
| [TM-AC-006](acceptance-criteria/TM-AC-006-strategy-risk-section-complete.md) | acceptance-criterion | The strategy's risk section is complete | mandatory | medium | draft |
| [TM-AC-007](acceptance-criteria/TM-AC-007-test-work-traceable.md) | acceptance-criterion | Test work is traceable | mandatory | medium | draft |
| [TM-AC-008](acceptance-criteria/TM-AC-008-no-placeholders-or-leftover-content.md) | acceptance-criterion | No placeholders or leftover content at issue | mandatory | medium | draft |
| [TM-AC-009](acceptance-criteria/TM-AC-009-independent-review-recorded.md) | acceptance-criterion | Independent review recorded before agreement | mandatory | medium | draft |
| [TM-AT-001](agent-tasks/TM-AT-001-strategy-conformance-checker.md) | agent-task | Test strategy conformance checker | n/a | medium | draft |
| [TM-AT-002](agent-tasks/TM-AT-002-tailoring-record-checker.md) | agent-task | Tailoring record checker | n/a | medium | draft |
| [TM-AT-003](agent-tasks/TM-AT-003-risk-question-subset-generator.md) | agent-task | Risk question subset generator | n/a | medium | draft |
| [TM-AT-004](agent-tasks/TM-AT-004-placeholder-and-leftover-content-scanner.md) | agent-task | Placeholder and leftover-content scanner | n/a | medium | draft |
| [TM-AT-005](agent-tasks/TM-AT-005-risk-to-approach-traceability-checker.md) | agent-task | Risk-to-test-approach traceability checker | n/a | medium | draft |
| [TM-AT-006](agent-tasks/TM-AT-006-risk-register-consistency-checker.md) | agent-task | Risk register consistency checker | n/a | medium | draft |
| [TM-TMPL-002](templates/TM-TMPL-002-product-risk-register.md) | template | Product risk register | mandatory | medium | draft |
| [TM-TMPL-003](templates/TM-TMPL-003-release-test-plan.md) | template | Release test plan | mandatory | medium | draft |
| [TM-TMPL-004](templates/TM-TMPL-004-test-status-summary.md) | template | Test status summary | recommended | medium | draft |
| [TM-TMPL-005](templates/TM-TMPL-005-test-completion-summary.md) | template | Test completion summary | mandatory | medium | draft |
| [TM-TMPL-006](templates/TM-TMPL-006-organisation-test-strategy.md) | template | Organisation test strategy | recommended | medium | draft |
| [TM-CHK-001](templates/TM-CHK-001-product-risk-questions.md) | checklist | Product risk questions by quality characteristic | recommended | medium | draft |
| [TM-CHK-002](templates/TM-CHK-002-product-test-strategy-review.md) | checklist | Product test strategy review checklist | recommended | medium | draft |

## Change log

| Version | Date | Change |
|---|---|---|
| 0.1 | 2026-10-28 | Structure, conventions and checks in place; no concepts yet |
| 0.2 | 2026-10-28 | First 29 concepts drafted from the standards: decisions, processes, activities, glossary and the product test strategy template |
| 0.3 | 2026-10-28 | Remaining 48 concepts drafted: roles, rules, controls, practices, heuristics, acceptance criteria, agent tasks, templates and checklists; step 3 concepts linked to them |
| 0.4 | 2026-10-28 | From ISO/IEC TS 42119-2: AI risks allocated to functional areas (TM-PROC-001, TM-ACT-002, TM-ACT-003); typical test responses for AI quality characteristics (TM-CHK-001); AI test levels in the product test strategy template (TM-TMPL-001) |
