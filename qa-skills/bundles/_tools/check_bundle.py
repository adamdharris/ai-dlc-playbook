#!/usr/bin/env python3
"""Check a starter bundle's structure and the terms it must not contain.

Usage:
    check_bundle.py PATH [--denylist FILE ...] [--baseline] [--org-terms FILE ...]

PATH is one bundle folder, or the folder holding several bundles (each with an index.md).
Exits 0 when no problems are found, 1 otherwise. The rules are in _shared/conventions.md.
"""
import argparse
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("check_bundle.py needs PyYAML: pip install pyyaml")

# type -> (folder, ID code), for baseline concepts (conventions section 1)
BASELINE_TYPES = {
    "process": ("process", "PROC"),
    "activity": ("activities", "ACT"),
    "role": ("roles", "ROLE"),
    "rule": ("rules", "RULE"),
    "control": ("controls", "CTRL"),
    "practice": ("practices", "PRAC"),
    "heuristic": ("practices", "HEUR"),
    "technique": ("techniques", "TECH"),
    "metric": ("metrics", "METRIC"),
    "acceptance-criterion": ("acceptance-criteria", "AC"),
    "agent-task": ("agent-tasks", "AT"),
    "template": ("templates", "TMPL"),
    "checklist": ("templates", "CHK"),
    "glossary-term": ("glossary", "GLOSS"),
    "decision": ("decisions", "DEC"),
    "open-question": ("open-questions", "OQ"),
}
ORG_TYPES = {
    "decision": ("decisions", "DEC"),
    "mapping": ("mapping", "MAP"),
    "example": ("examples", "EX"),
}
BASELINE_FOLDERS = {folder for folder, _ in BASELINE_TYPES.values()} | {"sources"}
STATUS = {"draft", "review", "approved", "retired"}
OBLIGATION = {"mandatory", "recommended", "heuristic", "n/a"}
CONFIDENCE = {"high", "medium", "low", "n/a"}
REQUIRED = ["type", "id", "title", "bundle", "layer", "status", "obligation", "confidence", "sources"]
TEXT_SUFFIXES = {".md", ".yml", ".yaml", ".json", ".txt", ".csv", ".feature", ".py", ".sh"}
WIKI_LINK = re.compile(r"\[\[([A-Z][A-Z0-9-]*-\d{3})\]\]")
MD_LINK = re.compile(r"\[([^\]\n]+)\]\(([^)\s#]+\.md)(?:#[^)\s]*)?\)")
ID_TEXT = re.compile(r"[A-Z][A-Z0-9]*(?:-[A-Z]+)*-\d{3}")
SOURCE_ROW = re.compile(r"^\|\s*([A-Z]+-SRC-\d{3})\s*\|", re.M)


class Findings:
    def __init__(self):
        self.items = []

    def add(self, path, message):
        self.items.append(f"{path}: {message}")


def load_patterns(files):
    """One regular expression per line; blank lines and lines starting with # are ignored."""
    patterns = []
    for file in files or []:
        for n, line in enumerate(Path(file).read_text(encoding="utf-8").splitlines(), 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            try:
                patterns.append((re.compile(line), f"{Path(file).name}:{n}"))
            except re.error as err:
                sys.exit(f"{file}:{n}: bad pattern {line!r}: {err}")
    return patterns


def split_frontmatter(text):
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 4)
    if end < 0:
        return None, text
    return text[4:end], text[end + 4:]


def bundles_under(path):
    if (path / "index.md").is_file():
        return [path]
    return sorted(p for p in path.iterdir() if p.is_dir() and (p / "index.md").is_file())


def org_folders(bundle):
    return [p for p in bundle.iterdir()
            if p.is_dir() and p.name not in BASELINE_FOLDERS and not p.name.startswith((".", "_"))]


def scan_terms(root, files, patterns, label, findings):
    for file in files:
        rel = file.relative_to(root)
        for pattern, where in patterns:
            if pattern.search(str(rel)):
                findings.add(rel, f"{label} term in file name ({where})")
        if file.suffix.lower() not in TEXT_SUFFIXES:
            continue
        for n, line in enumerate(file.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            for pattern, where in patterns:
                match = pattern.search(line)
                if match:
                    findings.add(f"{rel}:{n}", f"{label} term {match.group(0)!r} ({where})")


def check_bundle(bundle, root, findings, baseline_only=False):
    index_fm, index_body = split_frontmatter((bundle / "index.md").read_text(encoding="utf-8"))
    meta = yaml.safe_load(index_fm) if index_fm else None
    if not isinstance(meta, dict) or not meta.get("prefix"):
        findings.add((bundle / "index.md").relative_to(root), "frontmatter must set the bundle prefix")
        return
    prefix = meta["prefix"]

    register = bundle / "sources" / "source-register.md"
    source_ids = set(SOURCE_ROW.findall(register.read_text(encoding="utf-8"))) if register.is_file() else set()
    if not register.is_file():
        findings.add(bundle.relative_to(root), "missing sources/source-register.md")

    concepts = {}  # id -> (path, frontmatter, body, layer folder or None)
    orgs = org_folders(bundle)
    places = [(bundle / folder, None) for folder in sorted(BASELINE_FOLDERS - {"sources"})]
    if not baseline_only:  # with --baseline, check as if the organisation folders were removed
        places += [(org, org) for org in orgs]
    for place, org in places:
        if not place.is_dir():
            continue
        for file in sorted(place.rglob("*.md")):
            if file.name in {"README.md", "index.md"} or file.name.startswith("_"):
                continue
            rel = file.relative_to(root)
            fm_text, body = split_frontmatter(file.read_text(encoding="utf-8"))
            if fm_text is None:
                findings.add(rel, "no YAML frontmatter")
                continue
            try:
                fm = yaml.safe_load(fm_text) or {}
            except yaml.YAMLError as err:
                findings.add(rel, f"frontmatter isn't valid YAML: {err}")
                continue
            missing = [field for field in REQUIRED if field not in fm]
            if missing:
                findings.add(rel, f"frontmatter missing {', '.join(missing)}")
                continue
            cid, ctype = str(fm["id"]), fm["type"]
            types = ORG_TYPES if org else BASELINE_TYPES
            if ctype not in types:
                findings.add(rel, f"type {ctype!r} isn't allowed in the {'organisation layer' if org else 'baseline'}")
                continue
            folder, code = types[ctype]
            expected_dir = (org / folder) if org else (bundle / folder)
            if file.parent != expected_dir:
                findings.add(rel, f"a {ctype} belongs in {expected_dir.relative_to(root)}/")
            id_prefix = f"{org.name.upper()}-{prefix}" if org else prefix
            if not re.fullmatch(rf"{re.escape(id_prefix)}-{code}-\d{{3}}", cid):
                findings.add(rel, f"ID {cid!r} should look like {id_prefix}-{code}-001")
            if not file.name.startswith(cid):
                findings.add(rel, f"file name should start with the ID {cid}")
            if fm["bundle"] != bundle.name:
                findings.add(rel, f"bundle should be {bundle.name!r}")
            if fm["layer"] != ("organisation" if org else "baseline"):
                findings.add(rel, f"layer should be {'organisation' if org else 'baseline'}")
            for field, allowed in (("status", STATUS), ("obligation", OBLIGATION), ("confidence", CONFIDENCE)):
                if fm[field] not in allowed:
                    findings.add(rel, f"{field} {fm[field]!r} isn't one of {', '.join(sorted(allowed))}")
            sources = fm["sources"] or []
            if not org and not sources:
                findings.add(rel, "a baseline concept must cite at least one source")
            for source in sources:
                sid = source.get("id") if isinstance(source, dict) else None
                if not org and sid not in source_ids:
                    findings.add(rel, f"source {sid!r} isn't in the source register")
                if org and not sid and not (isinstance(source, dict) and source.get("title")):
                    findings.add(rel, "each source needs an id or a title")
            if cid in concepts:
                findings.add(rel, f"duplicate ID {cid} (also {concepts[cid][0].relative_to(root)})")
            concepts[cid] = (file, fm, body, org)

    org_prefixes = {f"{org.name.upper()}-{prefix}-" for org in orgs}
    by_path = {file.resolve(): cid for cid, (file, _, _, _) in concepts.items()}
    for cid, (file, fm, body, org) in concepts.items():
        rel = file.relative_to(root)
        for ref in [str(r).strip("[]") for r in (fm.get("related") or [])]:
            if ref not in concepts:
                findings.add(rel, f"related {ref} doesn't resolve")
            if org is None and ref.startswith(tuple(org_prefixes)):
                findings.add(rel, f"baseline concept refers to organisation-layer concept {ref}")
        for ref in WIKI_LINK.findall(body):
            findings.add(rel, f"[[{ref}]] isn't a portable link; write it as a Markdown link (run _tools/link_concepts.py)")
        for text, target in MD_LINK.findall(body):
            path = (file.parent / target).resolve()
            target_id = by_path.get(path)
            if org is None and any(part == o.name for o in orgs for part in path.parts[-3:]):
                findings.add(rel, f"baseline concept links into the organisation layer: {target}")
            if ID_TEXT.fullmatch(text) and target_id and text != target_id:
                findings.add(rel, f"link text {text} points to {target_id}")

    # every relative Markdown link in the bundle must reach a file
    for md in sorted(bundle.rglob("*.md")):
        if any(part.startswith(".") for part in md.relative_to(bundle).parts):
            continue
        if baseline_only and any(o in md.parents for o in orgs):
            continue
        for _, target in MD_LINK.findall(md.read_text(encoding="utf-8")):
            if "://" not in target and not (md.parent / target).resolve().exists():
                findings.add(md.relative_to(root), f"broken link to {target}")

    for cid, (file, _, _, org) in concepts.items():
        register_file = (org / "README.md") if org else (bundle / "index.md")
        if not register_file.is_file() or cid not in register_file.read_text(encoding="utf-8"):
            findings.add(file.relative_to(root), f"{cid} isn't listed in {register_file.relative_to(root)}")
    return len(concepts)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("path", type=Path)
    parser.add_argument("--denylist", action="append", help="file of patterns that must not appear anywhere")
    parser.add_argument("--baseline", action="store_true", help="ignore organisation-layer folders")
    parser.add_argument("--org-terms", action="append", help="with --baseline: patterns that must not appear in the baseline")
    args = parser.parse_args()

    root = args.path.resolve()
    bundles = bundles_under(root)
    if not bundles:
        sys.exit(f"{root}: no bundle found (a bundle folder has an index.md)")

    findings = Findings()
    excluded = {org for bundle in bundles for org in org_folders(bundle)} if args.baseline else set()
    # skip hidden files and folders (editor and VCS settings such as .obsidian/ or .git/)
    files = [f for f in sorted(root.rglob("*")) if f.is_file()
             and not any(part.startswith(".") for part in f.relative_to(root).parts)
             and not any(org in f.parents for org in excluded)]
    scan_terms(root, files, load_patterns(args.denylist), "denied", findings)
    if args.baseline:
        scan_terms(root, files, load_patterns(args.org_terms), "organisation", findings)

    total = sum(check_bundle(bundle, root, findings, args.baseline) or 0 for bundle in bundles)
    scope = "baseline" if args.baseline else "bundle"
    if findings.items:
        print("\n".join(findings.items))
        print(f"\n{len(findings.items)} problem(s) in {len(bundles)} {scope}(s), {total} concept(s) checked")
        return 1
    print(f"OK: {len(bundles)} {scope}(s), {total} concept(s), {len(files)} file(s) scanned")
    return 0


if __name__ == "__main__":
    sys.exit(main())
