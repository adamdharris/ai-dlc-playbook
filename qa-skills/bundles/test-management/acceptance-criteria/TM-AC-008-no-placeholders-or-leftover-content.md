---
type: acceptance-criterion
id: TM-AC-008
title: No placeholders or leftover content at issue
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-001
  reference: —
related:
- TM-AT-004
---

# No placeholders or leftover content at issue

**Criterion.** A document produced from a template contains no unreplaced placeholders (such as `[TO FILL]`, `<product name>` or instructions left from the template) and no names, details or examples belonging to another product, project or organisation.

**Applies to.** Any strategy, plan, register or report before it is approved or shared.

**Evaluation.** Deterministic for placeholders and for names on a supplied deny-list ([TM-AT-004](../agent-tasks/TM-AT-004-placeholder-and-leftover-content-scanner.md)); a person checks the rest.

**Evidence.** A clean scan, plus the reviewer's confirmation.

**Fails when.** Any placeholder or leftover name remains.
