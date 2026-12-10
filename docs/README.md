# docs

Orientation for this folder. Audience: anyone, human or agent, navigating the playbook repo's supporting documents. Two minutes.

| Folder | Holds | Rules |
|---|---|---|
| `adr/` | Decisions about the playbook itself: what we recommend and why we changed it | One file per decision, sequentially numbered, from the [ADR template](../standards/adr-template.md). Never edit an accepted ADR's substance; supersede it. |
| `research/` | Dated investigations that inform the playbook (add when needed) | Cite sources. Keep observed practice apart from recommendations. Check findings again when they get old. |
| `kb/` | How-to references for your tools and setup (add when needed) | One topic per file. Keep facts sourced, mark unverified claims, and update the reviewed date when content changes. |
| `assets/` | Binary files, only where Mermaid genuinely cannot express the diagram | Currently empty. Keep it that way unless [Chapter 09](../playbook/09-documentation-standards.md) says otherwise. |

The playbook content lives in [`../playbook/`](../playbook/); reusable templates and dated references in [`../standards/`](../standards/); the front door is the [README](../README.md).
