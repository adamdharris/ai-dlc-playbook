---
type: acceptance-criterion
id: TM-AC-003
title: Ratings use the organisation's risk matrix
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-001
  reference: —
related:
- TM-RULE-001
- TM-TMPL-002
---

# Ratings use the organisation's risk matrix

**Criterion.** The register names the organisation's risk matrix and its version, and every likelihood, consequence and rating value is one that matrix allows ([TM-RULE-001](../rules/TM-RULE-001-rate-risks-on-organisation-matrix.md)).

**Applies to.** The product risk register.

**Evaluation.** Mostly deterministic, given the matrix; a person confirms the matrix named is the current one.

**Evidence.** Matrix named in the register; rating values checked against it.

**Fails when.** No matrix is named, a value isn't on the matrix, or likelihood and consequence don't give the recorded rating.
