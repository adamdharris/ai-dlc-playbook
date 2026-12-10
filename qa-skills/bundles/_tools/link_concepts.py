#!/usr/bin/env python3
"""Turn [[ID]] references into relative Markdown links, so they work in any Markdown viewer and import.

Usage:
    link_concepts.py PATH

PATH is one bundle folder, or the folder holding several bundles. Each [[ID]] in a concept's body
becomes [ID](relative/path/to/ID-slug.md). Files are changed in place; running it twice changes nothing.
Write [[ID]] while drafting if that's easier, then run this before checking.
"""
import os
import re
import sys
from pathlib import Path

WIKI_LINK = re.compile(r"\[\[([A-Z][A-Z0-9-]*-\d{3})\]\]")
ID_FILE = re.compile(r"^([A-Z][A-Z0-9]*(?:-[A-Z]+)*-\d{3})(?:-|\.md$)")


def bundles_under(path):
    if (path / "index.md").is_file():
        return [path]
    return sorted(p for p in path.iterdir() if p.is_dir() and (p / "index.md").is_file())


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    total, missing = 0, []
    for bundle in bundles_under(Path(sys.argv[1]).resolve()):
        files = [f for f in bundle.rglob("*.md") if not any(p.startswith(".") for p in f.relative_to(bundle).parts)]
        where = {m.group(1): f for f in files if (m := ID_FILE.match(f.name))}
        for f in files:
            text = f.read_text(encoding="utf-8")

            def to_link(m):
                target = where.get(m.group(1))
                if target is None:
                    missing.append(f"{f.relative_to(bundle.parent)}: {m.group(1)}")
                    return m.group(0)
                return f"[{m.group(1)}]({Path(os.path.relpath(target, f.parent)).as_posix()})"

            new, n = WIKI_LINK.subn(to_link, text)
            if new != text:
                f.write_text(new, encoding="utf-8")
                total += n
    print(f"{total} link(s) converted")
    if missing:
        print("No file found for:\n  " + "\n  ".join(missing))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
