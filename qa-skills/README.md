# QA skills

This folder holds the QA assistant agent and its eight skills. The build makes them from the QA knowledge bundles. A release publishes one package that installs into different agent harnesses, such as GitHub Copilot and Claude Code. The same release has the skill files for Microsoft 365 Agent Builder.

## Layout

| Path | Contents |
|---|---|
| `bundles/` | The QA knowledge bundles. This is the master copy. Read `bundles/README.md` and `bundles/_shared/conventions.md`. |
| `src/<skill>/SKILL.md` | The hand-written skill. The limit is 20,000 characters. |
| `src/<skill>/references.yaml` | The bundle concepts that the build copies into the `references/` folder of the skill. |
| `agent-instructions.md` | The instructions of the agent. The limit is 8,000 characters. |
| `agent.yaml` | The name and description of the agent. |
| `build_skills.py` | The build and the checks. |
| `harnesses.json` | The skills and agents folders of each harness. `install.ps1` reads this file. |
| `install.ps1` | The installer. |
| `dist/` | The build output. Git ignores this folder. |

## Install or update

You need the GitHub CLI (`gh`). Sign in with an account that can read this repository. To install from a copy of the repository, give `-Repo <owner>/<name>`.

1. Clone this repository, or pull the latest changes.
2. Run the installer:

   ```powershell
   powershell -ExecutionPolicy Bypass -File qa-skills\install.ps1
   ```

3. Restart your agent harness.

The installer downloads the latest release. It installs to each harness that it finds on your computer. Run it again to update.

Options:

- `-Harness copilot` installs to one harness only. The names are in `harnesses.json`.
- `-Version 1.2.0` installs a specific release.
- `-SkillsPath <folder> -AgentPath <folder>` installs to a harness that is not in `harnesses.json`.
- `-Uninstall` removes the skills and the agent.

The installer changes only the skills and the agent that it installed. It stops if another skill has the same name. Use `-Force` to replace that skill.

## Add a harness

1. Add an entry to `harnesses.json`. Give the skills folder, the agents folder, and the name of the agent file.
2. Use `agent.md` as the agent source if the harness reads `name` and `description` frontmatter. Use `instructions.md` if it does not.
3. Test the installer with `-Harness <name>`.

## Build

You need Python 3.9 or later and PyYAML.

```powershell
python qa-skills\build_skills.py --check   # check only, write nothing
python qa-skills\build_skills.py           # build into qa-skills\dist
```

The build writes these files into `dist/`:

- One `.zip` for each skill, for Microsoft 365 Agent Builder.
- `qa-skills-<version>.zip`. This is the package for `install.ps1`. It has the skills, the agent, `manifest.json` and the build report.
- `agent-instructions.md` and `build-report.md`.

The build fails if one of these conditions is true:

- There are more than 8 skills.
- A skill name is not the same as its folder name.
- A description has more than 1,024 characters.
- A `SKILL.md` has 20,000 characters or more.
- The agent instructions have more than 8,000 characters.
- The skills have more than 350 files in total.
- A concept ID is not in the bundles.
- A reference file has no pointer in its `SKILL.md`.

## Release

1. Merge the change into `main`.
2. Push a tag with the `qa-skills-v` prefix:

   ```powershell
   git tag qa-skills-v1.2.0
   git push origin qa-skills-v1.2.0
   ```

The `qa-skills release` workflow checks the bundles, builds, and publishes a GitHub release. A version with a hyphen, such as `1.2.0-rc.1`, becomes a pre-release. The installer does not install pre-releases unless you give `-Version`.

## Upload to Microsoft 365 Agent Builder

1. Download the skill `.zip` files and `agent-instructions.md` from the release.
2. In Copilot chat, open the agent and go to **Configure**.
3. Paste `agent-instructions.md` into **Instructions**.
4. Under **Skills**, select **Add**. Upload each skill `.zip` file.
5. Record the release version that you uploaded.

## Change the bundles

1. Edit the concept in `bundles/`.
2. Run `python qa-skills\bundles\_tools\check_bundle.py qa-skills\bundles`.
3. Run the build check. The build updates the concepts in `references/` and `okf/`.
4. If the change affects a rule or a value in a `SKILL.md` or in `agent-instructions.md`, edit that file too. The concept IDs in the file show what to check.
5. If you change an organisation value in the bundles, update the **Organisation values** in `agent-instructions.md`.

Do not edit the build output. Edit the bundles or `src/`, then build again.
