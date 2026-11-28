#!/usr/bin/env python3
"""Scaffold docs/project/ from the skill's templates without overwriting existing files.

Usage:
    python init_docs.py <project-root> [--dir docs/project] [--only BUGS,PROGRESS] [--date YYYY-MM-DD]
"""
from __future__ import annotations

import argparse
import datetime as dt
import sys
from pathlib import Path

# Templates live next to this script: ../references/templates/*.md
TEMPLATES_DIR = Path(__file__).resolve().parent.parent / "references" / "templates"
DATE_PLACEHOLDER = "YYYY-MM-DD"


def available_templates() -> dict[str, Path]:
    """Map template name (e.g. 'BUGS') to its path."""
    return {p.stem.upper(): p for p in sorted(TEMPLATES_DIR.glob("*.md"))}


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("project_root", type=Path, help="Root folder of the project to document")
    parser.add_argument("--dir", default="docs/project", help="Docs folder relative to project root")
    parser.add_argument("--only", default="", help="Comma-separated subset, e.g. BUGS,PROGRESS")
    parser.add_argument("--date", default=dt.date.today().isoformat(), help="Date for 'Last updated' lines")
    return parser.parse_args(argv)


def select(templates: dict[str, Path], only: str) -> dict[str, Path]:
    if not only:
        return templates
    wanted = {name.strip().upper() for name in only.split(",") if name.strip()}
    unknown = wanted - templates.keys()
    if unknown:
        sys.exit(f"Unknown template(s): {', '.join(sorted(unknown))}. Available: {', '.join(templates)}")
    return {k: v for k, v in templates.items() if k in wanted}


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    root = args.project_root.resolve()
    if not root.is_dir():
        sys.exit(f"Project root not found: {root}")

    target = root / args.dir
    target.mkdir(parents=True, exist_ok=True)

    created, skipped = [], []
    for name, src in select(available_templates(), args.only).items():
        dest = target / src.name
        if dest.exists():  # never overwrite human or previous edits
            skipped.append(dest)
            continue
        # Only stamp the header date; entry dates stay as placeholders to be filled
        content = src.read_text(encoding="utf-8").replace(
            f"Last updated: {DATE_PLACEHOLDER}", f"Last updated: {args.date}", 1
        )
        dest.write_text(content, encoding="utf-8")
        created.append(dest)

    for path in created:
        print(f"created  {path.relative_to(root)}")
    for path in skipped:
        print(f"exists   {path.relative_to(root)} (left untouched)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
