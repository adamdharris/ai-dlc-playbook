---
type: template
id: TM-TMPL-005
title: Test completion summary
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-004
  reference: 7.4 Test completion report; Annex G (example test completion report)
- id: TM-SRC-002
  reference: 3.87 test completion report
related:
- TM-ACT-011
- TM-CTRL-003
---

# Test completion summary

The completion evidence for a release decision ([TM-ACT-011](../activities/TM-ACT-011-prepare-completion-evidence.md)). It can be assembled from the tools; its content is fixed when the decision is requested ([TM-CTRL-003](../controls/TM-CTRL-003-frozen-completion-evidence.md)).

| Section | Content |
|---|---|
| Release and evidence version | What release this covers; this evidence's version and date |
| Testing performed | What was tested, at which levels and of which types |
| Deviations | Planned testing not done, or done differently, and why |
| Evaluation against exit criteria | Each exit criterion and whether it is met |
| Coverage | Of the release's work items and of its risks, especially top-band risks |
| Defects | Open defects by severity; any accepted, with who accepted them |
| Residual risks | Risks carried into release, with their owner's acceptance |
| Blockers | Anything that limited testing |
| Versions tested | Product, configuration, data and test assets |
| Deliverables and reusable assets | What was produced, and what is kept for reuse |
| Lessons learned | What to keep and what to change |
| Recommendation | Ready, ready with conditions, or not ready, with the conditions |
