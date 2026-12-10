---
type: template
id: TM-TMPL-002
title: Product risk register
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-004
  reference: 7.2.6 Risk register
- id: TM-SRC-007
  reference: 1.3.3 Quality Risk Assessment
- id: TM-SRC-005
  reference: 4.1 Product quality model structure
related:
- TM-ACT-001
- TM-ACT-003
- TM-AT-006
---

# Product risk register

A register of a product's risks, kept for the life of the product. It can be a spreadsheet, a table in the team's wiki or a list in the work tracking tool, as long as it has these fields.

**Header:** product; the organisation's risk matrix and its version; which ratings are the top bands; date last reviewed.

| Field | Content |
|---|---|
| Risk ID | Unique and never reused |
| Quality characteristic | From the question set ([TM-CHK-001](TM-CHK-001-product-risk-questions.md)), with subcharacteristic where useful |
| Description | The risk in one sentence |
| Cause | What could make it happen |
| Consequence | What the business or users would suffer |
| Affected part | Component, feature or integration; affected users |
| Likelihood, consequence, inherent rating | On the organisation's matrix |
| Treatment | Test, other control, transfer, or accept |
| Test response | Test levels, types and depth that address it |
| Controls and evidence | Links to the tests, results and other controls |
| Residual rating | Once controls are evidenced; blank until then |
| Owner | Accountable person, not the project manager |
| Decision record | For accepted risks: who accepted it, why and until when |
| Linked work items | Work items that touch the risk |
| Status and review date | Open, treated, accepted, closed; when last reviewed |

Keep project risks (schedule, people, environments, suppliers) on a separate list, or pass them to whoever manages delivery risks.
