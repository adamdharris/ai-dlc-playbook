---
type: template
id: TM-TMPL-003
title: Release test plan
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-004
  reference: 7.2 Test plan; Annex E (example test plan)
- id: TM-SRC-003
  reference: 7.2 Test strategy and planning process
related:
- TM-ACT-007
- TM-TMPL-001
---

# Release test plan

The plan for testing one release, held in the test management tool rather than as a document ([TM-ACT-007](../activities/TM-ACT-007-plan-release-testing.md)). The tool's own release or test plan record holds most of these fields; link out for the rest.

| Field | Content |
|---|---|
| Release | Identifier, version, target date |
| Product test strategy | Link to the version that applies ([TM-TMPL-001](TM-TMPL-001-product-test-strategy.md)) |
| Scope | Linked work items, features and fixes; anything excluded and why |
| Risks touched | The register entries the release affects, with top-band risks highlighted |
| Release-level testing | The test sets or runs that need the integrated release: end-to-end regression, system and acceptance testing, non-functional testing |
| Environments and versions | Where each kind of testing runs; product, data and configuration versions |
| Exit criteria | Taken from the product test strategy, each one checkable |
| Schedule and people | When release-level testing happens and who does it |
| Dependencies | Anything outside the team the testing relies on |
