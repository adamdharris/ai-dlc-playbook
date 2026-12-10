---
type: practice
id: DS-PRAC-004
title: Importing Gherkin into a test management tool
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: medium
sources:
- id: DS-SRC-001
  reference: —
- id: DS-SRC-007
  reference: 1.3.7 Tools Applied in Managing the Testware
related:
- DS-PRAC-002
- DS-TMPL-002
---

# Importing Gherkin into a test management tool

Where tests are written in Gherkin and also managed in a test management tool:

- **Treat the version-controlled feature files as the master copy.** Treat the tool's copy as a synchronised view.
- **Use the tool's own import where it supports Gherkin**; otherwise the conversion is a project decision, recorded in the strategy.
- **Expect tags to arrive as plain labels.** Find out which tags the tool turns into real links (for example a requirement link) and which it doesn't, and write the requirement tags in the form the tool recognises.
- **Decide how re-import matches existing tests,** for example by a stable identifier tag, so tests aren't duplicated.
- **Check the behaviour on your own version of the tool** before relying on it, and record the version.

**Organisation values.** The tool, its version, and the mapping from tags to tool fields.
