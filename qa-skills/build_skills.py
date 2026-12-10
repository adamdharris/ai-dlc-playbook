#!/usr/bin/env python3
"""Build the QA skills and the QA assistant agent from the QA knowledge bundles.

Each skill is hand-written in src/<skill>/SKILL.md. Its src/<skill>/references.yaml
lists which bundle concepts are copied into the skill's references/ folder. Every
other concept the SKILL.md cites is copied whole into okf/<ID>.md, and the build
appends a pointer to okf/ to SKILL.md. The build strips frontmatter, rewrites
links, checks the Agent Builder limits and writes to dist/:

- one .zip per skill, for Microsoft 365 Agent Builder;
- qa-skills-<version>.zip, a harness-neutral package that install.ps1 installs;
- agent-instructions.md and build-report.md.

    python build_skills.py                 # build everything
    python build_skills.py --version 1.2.0 # build a release
    python build_skills.py --check         # validate only, write nothing
    python build_skills.py --only test-strategy --check
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import zipfile
from dataclasses import dataclass, field
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
DEFAULT_BUNDLES = HERE / "bundles"
AGENT_META = HERE / "agent.yaml"
PACKAGE = "qa-skills"
VERSION_RE = re.compile(r"^[0-9A-Za-z][0-9A-Za-z.+-]*$")

# Agent Builder limits: https://learn.microsoft.com/microsoft-365/copilot/extensibility/declarative-agent-skills
MAX_SKILLS = 8
MAX_SKILL_MD_CHARS = 20_000
MAX_DESCRIPTION_CHARS = 1_024
MAX_INSTRUCTIONS_CHARS = 8_000
MAX_FILES = 350
MAX_ZIP_BYTES = 50 * 1024 * 1024
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")

ID_RE = r"(?:[A-Z]+-)?(?:TM|DS|AU|PF)-(?:PROC|ACT|ROLE|RULE|CTRL|PRAC|HEUR|TECH|METRIC|AC|AT|TMPL|CHK|GLOSS|DEC|OQ|MAP|EX)-\d{3}"
ID_FULL = re.compile(rf"^{ID_RE}$")
ID_ANY = re.compile(rf"\b{ID_RE}\b")
LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
FRONTMATTER = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.S)
OPEN_ITEM = re.compile(r"\[(?:CONFIRM|DECISION)[^\]]*\]")
OKF_POINTER = (
    "## Source concepts\n\n"
    "For a cited concept ID with no reference file, `okf/<ID>.md` (for example `okf/DS-RULE-001.md`) holds "
    "its full text. Read it when you need the exact wording, an example or a source, or when a step here doesn't settle a case."
)


@dataclass
class Concept:
    id: str
    title: str
    path: Path
    meta: dict
    body: str


@dataclass
class Report:
    errors: list[str] = field(default_factory=list)

    def error(self, msg: str) -> None:
        self.errors.append(msg)


def split_frontmatter(text: str) -> tuple[dict, str]:
    m = FRONTMATTER.match(text)
    if not m:
        return {}, text
    return yaml.safe_load(m.group(1)) or {}, text[m.end():]


def load_concepts(bundles: Path) -> dict[str, Concept]:
    concepts: dict[str, Concept] = {}
    for path in sorted(bundles.rglob("*.md")):
        meta, body = split_frontmatter(path.read_text(encoding="utf-8"))
        cid = meta.get("id")
        if not cid or not ID_FULL.match(str(cid)):
            continue
        concepts[cid] = Concept(cid, str(meta.get("title", "")), path, meta, body)
    return concepts


def demote_headings(body: str) -> str:
    out, fenced = [], False
    for line in body.splitlines():
        if line.lstrip().startswith("```"):
            fenced = not fenced
        elif not fenced and re.match(r"^#{1,5} ", line):
            line = "#" + line
        out.append(line)
    return "\n".join(out)


def render_concept(c: Concept, id_to_file: dict[str, str]) -> str:
    body = re.sub(r"^\s*# .*\n+", "", c.body, count=1)

    def relink(m: re.Match) -> str:
        text, target = m.group(1), m.group(2)
        if re.match(r"^[a-z]+://", target):
            return m.group(0)
        linked = text if ID_FULL.match(text) else None
        if not linked:
            fm = ID_ANY.search(Path(target).name)
            linked = fm.group(0) if fm else None
        if linked and linked in id_to_file:
            return f"[{text}]({id_to_file[linked]})"
        return text

    body = LINK.sub(relink, body)
    facts = [str(c.meta.get("type", ""))]
    for key in ("obligation", "confidence"):
        value = c.meta.get(key)
        if value and value != "n/a":
            facts.append(f"{key}: {value}")
    facts.append(f"status: {c.meta.get('status', 'draft')}")
    if c.meta.get("layer") == "organisation":
        facts.append("organisation layer")
    return f"## {c.id} {c.title}\n\n*{' · '.join(facts)}*\n\n{demote_headings(body).strip()}\n"


def build_skill(src: Path, concepts: dict[str, Concept], report: Report, out: Path | None) -> dict:
    name = src.name
    skill_md = src / "SKILL.md"
    stats = {"name": name, "chars": 0, "files": 0, "zip_bytes": 0, "concepts": set()}
    if not skill_md.exists():
        report.error(f"{name}: SKILL.md missing")
        return stats

    text = skill_md.read_text(encoding="utf-8")
    stats["chars"] = len(text)
    meta, body = split_frontmatter(text)
    if meta.get("name") != name:
        report.error(f"{name}: frontmatter name {meta.get('name')!r} must match the folder name")
    if not NAME_RE.match(name) or len(name) > 64:
        report.error(f"{name}: name must be lowercase letters, numbers and hyphens, at most 64 characters")
    description = str(meta.get("description", "")).strip()
    if not description:
        report.error(f"{name}: description missing")
    elif len(description) > MAX_DESCRIPTION_CHARS:
        report.error(f"{name}: description is {len(description)} characters (max {MAX_DESCRIPTION_CHARS})")
    if len(text) >= MAX_SKILL_MD_CHARS:
        report.error(f"{name}: SKILL.md is {len(text)} characters (max {MAX_SKILL_MD_CHARS - 1})")

    for cid in sorted(set(ID_ANY.findall(body))):
        if cid not in concepts:
            report.error(f"{name}: SKILL.md cites {cid}, which isn't in the bundles")
        stats["concepts"].add(cid)

    manifest_path = src / "references.yaml"
    manifest = yaml.safe_load(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}
    manifest = manifest or {}
    files: dict[str, dict] = {}
    for fname, spec in manifest.items():
        if not re.match(r"^[a-z0-9-]+\.md$", fname):
            report.error(f"{name}: reference file name {fname!r} must be lowercase-hyphenated .md")
        spec = spec or {}
        ids = spec.get("concepts", []) if isinstance(spec, dict) else spec
        title = spec.get("title") if isinstance(spec, dict) else None
        files[fname] = {"title": title or fname[:-3].replace("-", " ").capitalize(), "ids": ids}

    id_to_file: dict[str, str] = {}
    for fname, spec in files.items():
        for cid in spec["ids"]:
            if cid not in concepts:
                report.error(f"{name}: references.yaml lists {cid}, which isn't in the bundles")
            elif cid in id_to_file:
                report.error(f"{name}: {cid} is listed in both {id_to_file[cid]} and {fname}")
            else:
                id_to_file[cid] = fname
                stats["concepts"].add(cid)

    pointed = set(re.findall(r"references/([a-z0-9-]+\.md)", body))
    for fname in sorted(pointed - files.keys()):
        report.error(f"{name}: SKILL.md points to references/{fname}, which references.yaml doesn't define")
    for fname in sorted(files.keys() - pointed):
        report.error(f"{name}: references/{fname} has no pointer in SKILL.md, so the agent can't find it")
    if re.search(r"\]\(\.\./", body):
        report.error(f"{name}: SKILL.md links outside the skill folder")

    # Every cited concept without a reference file ships whole in okf/, read on demand.
    okf_ids = sorted(c for c in stats["concepts"] if c in concepts and c not in id_to_file)
    from_refs = {**id_to_file, **{c: f"../okf/{c}.md" for c in okf_ids}}
    from_okf = {**{c: f"../references/{f}" for c, f in id_to_file.items()}, **{c: f"{c}.md" for c in okf_ids}}
    rendered = {
        f"references/{fname}": f"# {spec['title']}\n\n" + "\n".join(render_concept(concepts[c], from_refs) for c in spec["ids"] if c in concepts)
        for fname, spec in files.items()
    }
    rendered.update({f"okf/{c}.md": render_concept(concepts[c], from_okf) for c in okf_ids})
    if okf_ids:
        text = text.rstrip() + "\n\n" + OKF_POINTER + "\n"
        stats["chars"] = len(text)
        if len(text) >= MAX_SKILL_MD_CHARS:
            report.error(f"{name}: SKILL.md with the okf/ pointer is {len(text)} characters (max {MAX_SKILL_MD_CHARS - 1})")
    stats["files"] = 1 + len(rendered)

    if out is not None:
        skill_out = out / name
        if skill_out.exists():
            shutil.rmtree(skill_out)
        skill_out.mkdir(parents=True)
        (skill_out / "SKILL.md").write_text(text, encoding="utf-8", newline="\n")
        for rel, content in rendered.items():
            (skill_out / rel).parent.mkdir(exist_ok=True)
            (skill_out / rel).write_text(content, encoding="utf-8", newline="\n")
        zip_path = out / f"{name}.zip"
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
            for f in sorted(skill_out.rglob("*")):
                if f.is_file():
                    z.write(f, f.relative_to(skill_out).as_posix())
        stats["zip_bytes"] = zip_path.stat().st_size
        if stats["zip_bytes"] > MAX_ZIP_BYTES:
            report.error(f"{name}: zip is {stats['zip_bytes']} bytes (max {MAX_ZIP_BYTES})")
    return stats


def open_items(bundles: Path) -> list[str]:
    items = []
    for path in sorted(bundles.rglob("*.md")):
        for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for m in OPEN_ITEM.finditer(line):
                items.append(f"{path.relative_to(bundles).as_posix()}:{n}  {m.group(0)}")
    return items


def git_commit() -> str:
    if os.environ.get("GITHUB_SHA"):
        return os.environ["GITHUB_SHA"]
    try:
        return subprocess.run(["git", "rev-parse", "HEAD"], cwd=HERE, capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


def load_agent_meta(report: Report) -> dict:
    if not AGENT_META.exists():
        report.error(f"{AGENT_META.name} missing")
        return {}
    meta = yaml.safe_load(AGENT_META.read_text(encoding="utf-8")) or {}
    for key in ("name", "description"):
        if not str(meta.get(key, "")).strip():
            report.error(f"{AGENT_META.name}: {key} missing")
    if meta.get("name") and not NAME_RE.match(str(meta["name"])):
        report.error(f"{AGENT_META.name}: name must be lowercase letters, numbers and hyphens")
    return meta


def write_package(out: Path, version: str, commit: str, skills: list[str], agent: dict, instructions: str) -> Path:
    """Write the harness-neutral package. install.ps1 maps it onto each harness's folders."""
    for old in out.glob(f"{PACKAGE}-*.zip"):
        old.unlink()
    frontmatter = yaml.safe_dump(
        {"name": agent["name"], "description": agent["description"]}, sort_keys=False, allow_unicode=True, width=1_000_000
    )
    manifest = {
        "package": PACKAGE,
        "version": version,
        "commit": commit,
        "agent": {"name": agent["name"], "description": agent["description"]},
        "skills": skills,
    }
    path = out / f"{PACKAGE}-{version}.zip"
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("manifest.json", json.dumps(manifest, indent=2) + "\n")
        z.writestr("agent/instructions.md", instructions)
        z.writestr("agent/agent.md", f"---\n{frontmatter}---\n\n{instructions}")
        z.write(out / "build-report.md", "build-report.md")
        for name in skills:
            for f in sorted((out / name).rglob("*")):
                if f.is_file():
                    z.write(f, f"skills/{name}/{f.relative_to(out / name).as_posix()}")
    return path


def write_report(out: Path, stats: list[dict], concepts: dict[str, Concept], items: list[str], instructions_chars: int, version: str, commit: str) -> None:
    used = set().union(*(s["concepts"] for s in stats)) if stats else set()
    unused = sorted(c for c in concepts if c not in used)
    lines = [
        "# Build report",
        "",
        f"Version {version}, built from commit `{commit}`.",
        "",
        f"Agent instructions: {instructions_chars} / {MAX_INSTRUCTIONS_CHARS} characters.",
        "",
        "| Skill | SKILL.md chars | Files | Zip bytes | Concepts |",
        "|---|---:|---:|---:|---:|",
    ]
    for s in stats:
        lines.append(f"| {s['name']} | {s['chars']} | {s['files']} | {s['zip_bytes']} | {len(s['concepts'])} |")
    lines += [
        "",
        f"Total files: {sum(s['files'] for s in stats)} / {MAX_FILES}. Concepts used: {len(used)} of {len(concepts)}.",
        "",
        "## Concepts not used by any skill",
        "",
        *([f"- {c} {concepts[c].title}" for c in unused] or ["None."]),
        "",
        "## Open items in the bundles",
        "",
        "Resolve these in the bundle source, update agent-instructions.md, then rebuild.",
        "",
        *([f"- `{i}`" for i in items] or ["None."]),
        "",
    ]
    (out / "build-report.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--bundles", type=Path, default=DEFAULT_BUNDLES, help="folder that holds test-management/ and test-design/")
    parser.add_argument("--out", type=Path, default=HERE / "dist")
    parser.add_argument("--only", action="append", help="build or check only this skill (repeatable)")
    parser.add_argument("--check", action="store_true", help="validate only; write nothing")
    parser.add_argument("--version", default="dev", help="package version, for example 1.2.0 (default: dev)")
    args = parser.parse_args()

    if not args.bundles.is_dir():
        print(f"Bundle folder not found: {args.bundles}", file=sys.stderr)
        return 2

    report = Report()
    if not VERSION_RE.match(args.version):
        report.error(f"--version {args.version!r}: use letters, numbers, '.', '+' and '-' only")
    agent = load_agent_meta(report)
    commit = git_commit()
    concepts = load_concepts(args.bundles)
    sources = sorted(p for p in (HERE / "src").iterdir() if p.is_dir())
    if len(sources) > MAX_SKILLS:
        report.error(f"{len(sources)} skills (max {MAX_SKILLS} per agent)")
    if args.only:
        unknown = set(args.only) - {p.name for p in sources}
        for u in sorted(unknown):
            report.error(f"--only {u}: no such skill in src/")
        sources = [p for p in sources if p.name in args.only]

    instructions = HERE / "agent-instructions.md"
    instructions_chars = len(instructions.read_text(encoding="utf-8")) if instructions.exists() else 0
    if not instructions.exists():
        report.error("agent-instructions.md missing")
    elif instructions_chars > MAX_INSTRUCTIONS_CHARS:
        report.error(f"agent-instructions.md is {instructions_chars} characters (max {MAX_INSTRUCTIONS_CHARS})")
    for cid in sorted(set(ID_ANY.findall(instructions.read_text(encoding="utf-8") if instructions.exists() else ""))):
        if cid not in concepts:
            report.error(f"agent-instructions.md cites {cid}, which isn't in the bundles")

    out = None if args.check else args.out
    if out is not None:
        out.mkdir(parents=True, exist_ok=True)
    stats = [build_skill(src, concepts, report, out) for src in sources]
    total_files = sum(s["files"] for s in stats)
    if total_files > MAX_FILES:
        report.error(f"{total_files} files across all skills (max {MAX_FILES})")

    items = open_items(args.bundles)
    package = None
    if out is not None and not report.errors:
        shutil.copyfile(instructions, out / "agent-instructions.md")
        if not args.only:
            write_report(out, stats, concepts, items, instructions_chars, args.version, commit)
            package = write_package(
                out, args.version, commit, [s["name"] for s in stats], agent, instructions.read_text(encoding="utf-8")
            )

    for s in stats:
        print(f"{s['name']:<40} {s['chars']:>6} chars  {s['files']:>3} files  {len(s['concepts']):>3} concepts")
    print(f"agent-instructions.md {instructions_chars} / {MAX_INSTRUCTIONS_CHARS} chars; {len(items)} open items in the bundles")
    if package:
        print(f"package: {package.relative_to(HERE).as_posix()}")
    for e in report.errors:
        print(f"ERROR: {e}", file=sys.stderr)
    return 1 if report.errors else 0


if __name__ == "__main__":
    sys.exit(main())
