#!/usr/bin/env python3
"""Check relative links and heading anchors in the repository's Markdown files.

For each link to a local file, the file must exist. For each link with a
heading anchor (#section) to a Markdown file, the heading must exist. The
anchor rules follow GitHub: lower case, punctuation removed, spaces as hyphens,
and -1, -2 for repeated headings. External links (http, https, mailto) are not
checked.

Usage:
    python scripts/check_links.py            # check all tracked Markdown files
    python scripts/check_links.py FILE ...   # check only these files

Exit code 0 means no broken links. Exit code 1 means one or more broken links.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent

# Paths that are not checked. Eval fixtures must not be edited to pass a check.
# The QA skills build makes the references/ files in qa-skills/src/ and checks
# them itself (python qa-skills/build_skills.py --check).
EXCLUDE = ("evals/", "qa-skills/dist/", "qa-skills/src/")

LINK = re.compile(r"(?<!\\)!?\[(?:[^\[\]]|\[[^\]]*\])*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
FENCE = re.compile(r"^\s*(```|~~~)")
HEADING = re.compile(r"^\s{0,3}(#{1,6})\s+(.*?)\s*#*\s*$")
HTML_ANCHOR = re.compile(r"<a\s+(?:name|id)=\"([^\"]+)\"", re.I)
INLINE_CODE = re.compile(r"`[^`]*`")


def tracked_markdown() -> list[Path]:
    out = subprocess.run(
        ["git", "ls-files", "-z", "*.md"], cwd=ROOT, capture_output=True, check=True
    ).stdout.decode("utf-8")
    return [ROOT / p for p in out.split("\0") if p and not p.startswith(EXCLUDE)]


def body_lines(text: str):
    """Yield (line number, line) for lines outside fenced code blocks."""
    in_fence = False
    for number, line in enumerate(text.splitlines(), 1):
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if not in_fence:
            yield number, line


def slug(heading: str) -> str:
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)  # link text only
    text = re.sub(r"<[^>]+>", "", text)  # HTML tags
    text = text.replace("`", "").lower()
    text = re.sub(r"[^\w\- ]", "", text)  # \w keeps letters, digits, _
    return text.replace(" ", "-")


_anchor_cache: dict[Path, set[str]] = {}


def anchors(path: Path) -> set[str]:
    if path not in _anchor_cache:
        seen: dict[str, int] = {}
        found: set[str] = set()
        text = path.read_text(encoding="utf-8", errors="replace")
        for _, line in body_lines(text):
            found.update(HTML_ANCHOR.findall(line))
            match = HEADING.match(line)
            if not match:
                continue
            base = slug(match.group(2))
            count = seen.get(base, 0)
            seen[base] = count + 1
            found.add(base if count == 0 else f"{base}-{count}")
        _anchor_cache[path] = found
    return _anchor_cache[path]


def check(path: Path) -> list[str]:
    errors = []
    rel = path.relative_to(ROOT).as_posix()
    text = path.read_text(encoding="utf-8", errors="replace")
    for number, line in body_lines(text):
        for target in LINK.findall(INLINE_CODE.sub("", line)):
            if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):
                continue  # http:, https:, mailto: and other schemes
            target_path, _, anchor = target.partition("#")
            target_path = unquote(target_path)
            dest = path if not target_path else (path.parent / target_path).resolve()
            if not dest.exists():
                errors.append(f"{rel}:{number}: missing file: {target}")
                continue
            if anchor and dest.suffix.lower() == ".md":
                if unquote(anchor).lower() not in anchors(dest):
                    errors.append(f"{rel}:{number}: missing anchor: {target}")
    return errors


def main(argv: list[str]) -> int:
    files = [Path(a).resolve() for a in argv] if argv else tracked_markdown()
    errors = [e for f in files for e in check(f)]
    for error in errors:
        print(error)
    print(f"Checked {len(files)} files: {len(errors)} broken links.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
