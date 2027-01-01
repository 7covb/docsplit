#!/usr/bin/env python3
"""Check that docs/project/ still matches the code, without relying on the model's judgement.

Usage:
    python check_docs.py <project-root> [--docs docs/project] [--strict]

Checks (each one is a small function registered in CHECKS, so new ones are easy to add):
  - paths      backticked file paths (`src/lib/db.ts`, `prisma/schema.prisma:12`) exist in the repo
  - scripts    `npm run x`, `pnpm x`, `yarn x`, `make x` refer to scripts/targets that exist
  - proposed   commands still tagged (proposed)/(propuesto) although their script now exists
  - ids        BUG-/ADR- ids are unique and every reference points to a defined id
  - verified   bugs under "Fixed" say how the fix was verified

Exit code: 0 = no errors, 1 = errors found (warnings alone exit 0 unless --strict).
Lines that mark something as planned (proposed, TBD, planned…) are reported as info, not errors.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

# Words that mark a line as a plan rather than a fact (English + Spanish + Portuguese)
PLANNED = re.compile(r"propuest|proposed|propost|\bTBD\b|_TBD_|planned|planead|planejad|future|futur", re.I)
INFERRED = re.compile(r"inferred|inferid", re.I)

PATH_TOKEN = re.compile(r"`([^`\s]+)`")
LINE_SUFFIX = re.compile(r":\d+(-\d+)?$")
FILE_LIKE = re.compile(r"^[\w.@\-\[\]()/]+\.[A-Za-z0-9]{1,8}$|^[\w.@\-]+(/[\w.@\-\[\]()]+)+/?$")
SKIP_PATH = re.compile(r"^(https?:|www\.|[a-z]+://)|[<>*{}$]|^\.\.?$|^~|^[A-Z]:\\")

RUNNERS = {
    "npm": re.compile(r"\bnpm run ([\w:.\-]+)|\bnpm (test|start)\b"),
    "pnpm": re.compile(r"\bpnpm (?:run )?([\w:.\-]+)"),
    "yarn": re.compile(r"\byarn (?:run )?([\w:.\-]+)"),
    "make": re.compile(r"\bmake ([\w.\-]+)"),
}
# pnpm/yarn built-in commands that are not package.json scripts
PM_BUILTINS = {"install", "add", "remove", "dlx", "exec", "i", "up", "upgrade", "why", "init", "create", "list", "ls", "audit"}

BUG_DEF = re.compile(r"^#{2,4}\s*(BUG-\d+)\b")
ADR_DEF = re.compile(r"^#{2,4}\s*(ADR-\d+)\b")
ID_REF = re.compile(r"\b((?:BUG|ADR)-\d+)\b")
FIXED_HEADING = re.compile(r"^##\s*(Fixed|Corregidos|Resueltos|Corrigidos)\b", re.I)
VERIFIED_FIELD = re.compile(r"\*\*(Verified|Verificado|Verificaci[oó]n|Verification|Verifica[cç][aã]o)", re.I)


@dataclass
class Finding:
    level: str  # error | warning | info
    check: str
    where: str
    message: str


@dataclass
class Context:
    root: Path
    docs: list[Path]
    lines: dict[Path, list[str]] = field(default_factory=dict)

    def rel(self, path: Path, lineno: int) -> str:
        return f"{path.relative_to(self.root)}:{lineno}"

    def iter_lines(self):
        for doc, lines in self.lines.items():
            for i, line in enumerate(lines, 1):
                yield doc, i, line


# ---------- helpers ----------

def load_package_scripts(root: Path) -> set[str] | None:
    pkg = root / "package.json"
    if not pkg.is_file():
        return None
    try:
        return set(json.loads(pkg.read_text(encoding="utf-8")).get("scripts", {}))
    except (json.JSONDecodeError, OSError):
        return None


def load_make_targets(root: Path) -> set[str] | None:
    mk = root / "Makefile"
    if not mk.is_file():
        return None
    text = mk.read_text(encoding="utf-8", errors="ignore")
    return set(re.findall(r"^([\w.\-]+)\s*:(?!=)", text, re.M))


def level_for(line: str) -> str:
    """Planned lines are info; inferred lines are warnings; everything else is an error."""
    if PLANNED.search(line):
        return "info"
    if INFERRED.search(line):
        return "warning"
    return "error"


def in_code_fence(lines: list[str]) -> list[bool]:
    flags, inside = [], False
    for line in lines:
        if line.strip().startswith("```"):
            inside = not inside
            flags.append(True)
        else:
            flags.append(inside)
    return flags


# ---------- checks ----------

def check_paths(ctx: Context) -> list[Finding]:
    out = []
    for doc, lines in ctx.lines.items():
        fences = in_code_fence(lines)
        for i, line in enumerate(lines, 1):
            if fences[i - 1]:
                continue  # code blocks hold commands, not path references
            for token in PATH_TOKEN.findall(line):
                candidate = LINE_SUFFIX.sub("", token).rstrip(",.;")
                if "@" in candidate or SKIP_PATH.search(candidate) or not FILE_LIKE.match(candidate):
                    continue  # @scope/pkg, action@ref, URLs and placeholders are not repo paths
                if "/" not in candidate:
                    continue  # bare names like `schema.prisma` are too ambiguous to judge
                first, last = candidate.split("/")[0], candidate.rstrip("/").split("/")[-1]
                if not (ctx.root / first).exists() and "." not in last:
                    continue  # `next/navigation`-style imports: not a path in this repo
                if not (ctx.root / candidate).exists():
                    out.append(Finding(level_for(line), "paths", ctx.rel(doc, i), f"`{candidate}` does not exist"))
    return out


def check_scripts(ctx: Context) -> list[Finding]:
    available = {
        "npm": load_package_scripts(ctx.root),
        "pnpm": load_package_scripts(ctx.root),
        "yarn": load_package_scripts(ctx.root),
        "make": load_make_targets(ctx.root),
    }
    out = []
    for doc, i, line in ctx.iter_lines():
        for runner, pattern in RUNNERS.items():
            known = available[runner]
            if known is None:
                continue  # no manifest for this runner: nothing to compare against
            for match in pattern.finditer(line):
                name = next(g for g in match.groups() if g)
                if runner in ("pnpm", "yarn") and name in PM_BUILTINS:
                    continue
                if name not in known:
                    out.append(Finding(level_for(line), "scripts", ctx.rel(doc, i),
                                       f"`{match.group(0)}` is not defined"))
    return out


def check_stale_proposed(ctx: Context) -> list[Finding]:
    scripts = load_package_scripts(ctx.root) or set()
    out = []
    for doc, i, line in ctx.iter_lines():
        if not PLANNED.search(line):
            continue
        for match in RUNNERS["npm"].finditer(line):
            name = next(g for g in match.groups() if g)
            if name in scripts:
                out.append(Finding("warning", "proposed", ctx.rel(doc, i),
                                   f"`{match.group(0)}` exists now; verify it and remove the proposed tag"))
    return out


def check_ids(ctx: Context) -> list[Finding]:
    defined: dict[str, str] = {}
    out = []
    for doc, i, line in ctx.iter_lines():
        for pattern in (BUG_DEF, ADR_DEF):
            m = pattern.match(line)
            if m:
                ident = m.group(1)
                if ident in defined:
                    out.append(Finding("error", "ids", ctx.rel(doc, i), f"{ident} defined twice (also {defined[ident]})"))
                else:
                    defined[ident] = ctx.rel(doc, i)
    for doc, i, line in ctx.iter_lines():
        for ident in ID_REF.findall(line):
            if ident not in defined and not ident.endswith("-000"):
                out.append(Finding("warning", "ids", ctx.rel(doc, i), f"{ident} is referenced but never defined"))
    return out


def check_verified(ctx: Context) -> list[Finding]:
    out = []
    for doc, lines in ctx.lines.items():
        if doc.name.upper() != "BUGS.MD":
            continue
        in_fixed, current, start, has_verified = False, None, 0, False

        def close():
            if current and not has_verified:
                out.append(Finding("warning", "verified", ctx.rel(doc, start),
                                   f"{current} is under Fixed but doesn't say how the fix was verified"))

        for i, line in enumerate(lines, 1):
            if line.startswith("## "):
                close()
                current = None
                in_fixed = bool(FIXED_HEADING.match(line))
                continue
            m = BUG_DEF.match(line)
            if m and in_fixed:
                close()
                current, start, has_verified = m.group(1), i, False
            elif current and VERIFIED_FIELD.search(line):
                has_verified = True
        close()
    return out


CHECKS: list[Callable[[Context], list[Finding]]] = [
    check_paths, check_scripts, check_stale_proposed, check_ids, check_verified,
]


# ---------- runner ----------

def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("project_root", type=Path)
    parser.add_argument("--docs", default="docs/project")
    parser.add_argument("--strict", action="store_true", help="exit 1 on warnings too")
    args = parser.parse_args(argv)

    root = args.project_root.resolve()
    docs_dir = root / args.docs
    if not docs_dir.is_dir():
        print(f"No docs folder at {docs_dir}")
        return 2

    docs = sorted(docs_dir.glob("*.md"))
    ctx = Context(root=root, docs=docs)
    ctx.lines = {d: d.read_text(encoding="utf-8", errors="ignore").splitlines() for d in docs}

    findings = [f for check in CHECKS for f in check(ctx)]
    order = {"error": 0, "warning": 1, "info": 2}
    for f in sorted(findings, key=lambda f: (order[f.level], f.where)):
        print(f"{f.level.upper():7} [{f.check}] {f.where}: {f.message}")

    counts = {lvl: sum(f.level == lvl for f in findings) for lvl in order}
    print(f"\n{counts['error']} error(s), {counts['warning']} warning(s), {counts['info']} info")
    failed = counts["error"] or (args.strict and counts["warning"])
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
