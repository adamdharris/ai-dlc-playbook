# Bundle conventions

These conventions apply to every bundle. [check_bundle.py](../_tools/check_bundle.py) enforces the ones marked **(checked)**.

## 1. Folders and concept types

Each concept is one Markdown file with YAML frontmatter. A concept's type sets its folder and the code in its ID. **(checked)**

| Type | Folder | ID code | What it holds |
|---|---|---|---|
| `process` | `process/` | `PROC` | An end-to-end process, its purpose, inputs, outputs and activities |
| `activity` | `activities/` | `ACT` | One activity within a process: who does it, when, and what it produces |
| `role` | `roles/` | `ROLE` | A role's responsibilities in this area of testing |
| `rule` | `rules/` | `RULE` | Something that must or should always be true |
| `control` | `controls/` | `CTRL` | A check, restriction or approval that protects quality or compliance |
| `practice` | `practices/` | `PRAC` | A recommended way of working |
| `heuristic` | `practices/` | `HEUR` | A rule of thumb for professional judgement; never applied mechanically |
| `technique` | `techniques/` | `TECH` | A test design technique: what it models, its coverage items and how coverage is measured |
| `metric` | `metrics/` | `METRIC` | A measure: what it counts, how it is calculated, and how it may and may not be used |
| `acceptance-criterion` | `acceptance-criteria/` | `AC` | How to tell whether an output is acceptable |
| `agent-task` | `agent-tasks/` | `AT` | A bounded task an AI assistant may do, with its inputs, limits and the human approval it needs |
| `template` | `templates/` | `TMPL` | The structure of an output, such as a test strategy |
| `checklist` | `templates/` | `CHK` | A list of checks for reviewing an output |
| `glossary-term` | `glossary/` | `GLOSS` | A term and its meaning |
| `decision` | `decisions/` | `DEC` | A decision that shapes the bundle, with its reason |
| `open-question` | `open-questions/` | `OQ` | An unresolved question, its effect and a suggested owner |

The organisation layer may also use these types:

| Type | Folder | ID code | What it holds |
|---|---|---|---|
| `decision` | `<org>/decisions/` | `DEC` | The organisation's decisions: risk matrix, delivery process, roles, tools |
| `mapping` | `<org>/mapping/` | `MAP` | How baseline concepts map onto the organisation's process and artefacts |
| `example` | `<org>/examples/` | `EX` | A worked example from the organisation's own work |

Each bundle also has:

- `index.md`: the bundle overview and the register of every baseline concept;
- `sources/source-register.md`: every source the baseline cites;
- `<org>/README.md`: the register of every organisation-layer concept.

## 2. IDs

**(checked)**

- Baseline concepts: `<bundle prefix>-<type code>-<three digits>`, for example `TM-RULE-001`.
- Organisation-layer concepts: `<ORG>-<bundle prefix>-<type code>-<three digits>`, where `<ORG>` is the organisation folder name in capitals, for example `ACME-TM-DEC-001` in `test-management/acme/`. The bundle prefix keeps IDs unique when several bundles are loaded together.
- Sources: `<bundle prefix>-SRC-<three digits>`, listed in the source register.
- The file name starts with the ID, followed by a short slug: `TM-RULE-001-top-band-risks-drive-the-approach.md`.
- IDs are never reused. A concept that is no longer needed gets status `retired`.

Bundle prefixes:

| Bundle | Prefix |
|---|---|
| Test management | `TM` |
| Test design | `DS` |
| Test automation | `AU` |
| Performance testing | `PF` |

## 3. Frontmatter

**(checked)**

```yaml
---
type: rule                      # a type from section 1
id: TM-RULE-001
title: Top-band residual risks drive the test approach
bundle: test-management
layer: baseline                 # baseline, or organisation in the organisation folder
status: draft                   # draft | review | approved | retired
obligation: mandatory           # mandatory | recommended | heuristic | n/a
confidence: high                # high | medium | low | n/a
sources:
  - id: TM-SRC-002              # baseline: an ID from the source register
    reference: "clause 7.2.4"   # clause, section or page
related:
  - TM-PRAC-001
---
```

| Field | Rule |
|---|---|
| `obligation` | **mandatory**: must be followed; any departure is recorded and approved. **recommended**: should be followed unless there's a good reason. **heuristic**: guidance for judgement. **n/a**: for types where obligation doesn't apply, such as glossary terms |
| `confidence` | **high**: directly supported by the cited source. **medium**: supported indirectly or by several sources together. **low**: inferred; needs review before use |
| `sources` | A baseline concept cites at least one source from the register. Organisation-layer concepts may instead give `title` and `reference` for an organisation document |
| `related` | IDs of related concepts. Baseline concepts never refer to organisation-layer concepts |

In the body, link to another concept with a relative Markdown link whose text is the concept's ID, for example `[TM-RULE-001](../rules/TM-RULE-001-rate-risks-on-organisation-matrix.md)`. Plain Markdown links work in any viewer (VS Code, GitHub, Obsidian) and can be converted to page links when the bundle is imported into a wiki. While drafting you can write `[[TM-RULE-001]]` and run `_tools/link_concepts.py` to convert. Every link must reach a file, and the link text must match the target's ID. **(checked)**

## 4. Sources

- Cite the clause, section or page, so a reader can check the content against the source.
- **Don't copy standard text.** Paraphrase ISO and IEC content and cite it. Don't reproduce its tables, figures or templates.
- ISTQB syllabus content is used with the acknowledgement the syllabus copyright notice asks for, recorded in the source register.
- Where content reflects established practice with no single published source, cite the register's practitioner baseline entry and set `confidence` no higher than `medium`.

## 5. Layers and neutrality

- The baseline doesn't name an organisation, its people, its systems or its documents. **(checked with `--baseline --org-terms`)**
- No concept names a person; use role names.
- The baseline doesn't depend on the organisation layer: no baseline `related` entry or `[[ID]]` reference points into it. **(checked)**
- Where the baseline needs an organisation value, it says "the organisation's risk matrix", "the organisation's delivery process" and so on, and the organisation layer records the value as a decision.

## 6. Writing

- Plain English and Australian spelling. Short sentences; one idea per paragraph.
- Write rules as what must be true, and say how to tell whether it is (the "Evaluation" line).
- Agent tasks always state what the assistant must not assume and when it must stop and ask a person. Assistants draft and check; people decide, rate risks, set thresholds and approve.
