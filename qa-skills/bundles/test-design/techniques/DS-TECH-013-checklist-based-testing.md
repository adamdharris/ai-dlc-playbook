---
type: technique
id: DS-TECH-013
title: Checklist-based testing
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: high
sources:
- id: DS-SRC-006
  reference: 4.4.3 Checklist-Based Testing
- id: DS-SRC-007
  reference: 3.4.2 Checklists Supporting Experience-Based Test Techniques
- id: DS-SRC-002
  reference: 4.4.5.4 Checklist-based testing
related:
- DS-TECH-012
---

# Checklist-based testing

**Category.** Experience-based.

**Method.** Design and run tests to cover the items on a checklist. Checklists record experience: what matters to users, and why and how software fails.

**Two kinds.**

- **Read-do:** concrete items to check, such as specific invalid inputs for a field.
- **Do-confirm:** prompts that guide thinking, such as "are the search results relevant?"

**Writing a good checklist.** Decide its scope and format; gather items from experienced people, defect history and taxonomies, risks and documentation; write each item as a question answerable yes, no or not applicable; give items priorities; group them logically. A checklist is never finished: review it after each use and share it.

**Trade-off.** Gives consistency where detailed test cases don't exist, with some variability between testers: potentially broader coverage, less repeatability.
