# Testing starter bundles

Starter bundles of operating knowledge for software testing. Each bundle sets out what a test team needs to know and do in one area of testing, in a structured form that people can read and AI assistants can use. The structure covers the processes, activities, roles, rules, good practices, templates, checks and terms for that area.

The bundles are a starting point. An organisation takes them, records its own decisions in an organisation layer, and keeps them current as its practice matures.

## Bundles

| Bundle | Folder | ID prefix | Status |
|---|---|---|---|
| Test management | [test-management/](test-management/index.md) | `TM` | In development (pilot) |
| Test design | [test-design/](test-design/index.md) | `DS` | In development |
| Test automation | test-automation/ | `AU` | Planned |
| Performance testing | performance-testing/ | `PF` | Planned |

## How a bundle is organised

Each bundle has two layers:

- **Baseline.** Knowledge drawn from published standards and syllabi (ISO/IEC/IEEE 29119, ISO/IEC 25010, the ISTQB syllabi and similar) and from established industry practice. The baseline doesn't name any organisation. Where a value depends on the organisation, such as its risk matrix, delivery process or tools, the baseline says so and reads the value from the organisation layer.
- **Organisation layer.** One folder inside the bundle, named for the organisation. It holds that organisation's decisions, how the baseline maps onto its delivery process, and worked examples from its own work. Removing the folder leaves a complete baseline.

The folders, concept types, ID scheme, frontmatter and writing rules are in [_shared/conventions.md](_shared/conventions.md). A blank concept file is in [_shared/concept-template.md](_shared/concept-template.md).

## Checking a bundle

[_tools/check_bundle.py](_tools/check_bundle.py) checks the structure of a bundle and the terms it must not contain. It needs Python 3.9 or later and PyYAML.

```bash
# Structure: frontmatter, IDs, links, sources and the index
python3 _tools/check_bundle.py test-management

# Also fail on terms that must not appear (one regular expression per line)
python3 _tools/check_bundle.py test-management --denylist my-terms.txt

# Baseline only: ignore the organisation layer, and fail on the organisation's own names
python3 _tools/check_bundle.py test-management --baseline --org-terms org-names.txt
```

Run the check before every change is merged. It exits with status 1 if it finds a problem.

## Links, and loading the bundles into a wiki

Concepts link to each other with ordinary relative Markdown links, so the links work when the files are browsed in VS Code, on GitHub or in Obsidian. `_tools/link_concepts.py` converts any `[[ID]]` shorthand written while drafting.

To publish the bundles to a wiki such as Confluence:

- Use an importer that turns relative links between Markdown files into links between pages; several open-source Markdown-to-Confluence tools do this. Test it on one bundle first.
- Title each page with the concept's ID followed by its title, for example "TM-PRAC-001 Risk-based testing". Wiki page titles usually have to be unique, and some concepts share a title (a glossary term and a practice, or the same decision in two bundles); the ID keeps them apart.
- Import each bundle's `index.md` as the parent page, with the concept folders beneath it.
- Treat the Markdown files as the master and re-import after changes, rather than editing the wiki pages directly.

## Adapting a bundle

1. Record your decisions (risk matrix, delivery process, roles, tools) in the organisation layer.
2. Change a baseline concept only when the change holds for any organisation; otherwise record it as an organisation decision.
3. Keep the sources: a concept should always say where its content comes from.
4. Move a concept's status from `draft` to `approved` once a qualified person in your organisation has reviewed it.
