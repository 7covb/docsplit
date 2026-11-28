#!/usr/bin/env python3
"""Flag lines in markdown docs that look like real secret values.

Usage:
    python check_secrets.py <file-or-dir> [<file-or-dir> ...]

Exit code 0 = clean, 1 = possible secrets found (printed as path:line: reason).
Variable *names* (e.g. `DATABASE_URL`) are fine; *values* are not.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

# (reason, pattern) — patterns target values, not variable names
PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("private key block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b")),
    ("Slack token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}\b")),
    ("Stripe / OpenAI / Anthropic style key", re.compile(r"\b(sk|rk|pk)_(live|test)_[A-Za-z0-9]{16,}\b|\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("JWT", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b")),
    ("credentials in URL", re.compile(r"[a-z][a-z0-9+.-]*://[^\s:/@]+:[^\s@/]{3,}@", re.I)),
    # NAME=value or NAME: value where NAME suggests a secret and value is not a placeholder
    ("secret assignment", re.compile(
        r"\b[A-Z0-9_]*(SECRET|TOKEN|PASSWORD|PASSWD|API_KEY|PRIVATE_KEY|ACCESS_KEY)[A-Z0-9_]*\s*[=:]\s*['\"]?([^\s'\"`|<>]{8,})",
    )),
]

# Values that are clearly placeholders, not secrets
PLACEHOLDER = re.compile(r"^(x+|\*+|\.+|changeme|change_me|your[_-].*|example.*|placeholder|todo|tbd|_tbd_|<.*>|\$\{?.*\}?)$", re.I)


# Local-dev hosts: credentials in these URLs are throwaway defaults, not secrets
LOCAL_HOST = re.compile(r"@(localhost|127\.0\.0\.1|0\.0\.0\.0|host\.docker\.internal|db|postgres|mysql|redis)(?=[:/\s`'\"]|$)", re.I)


def iter_files(paths: list[str]):
    for raw in paths:
        p = Path(raw)
        if p.is_dir():
            yield from sorted(p.rglob("*.md"))
        elif p.is_file():
            yield p


def scan(path: Path) -> list[str]:
    hits = []
    for lineno, line in enumerate(path.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
        for reason, pattern in PATTERNS:
            match = pattern.search(line)
            if not match:
                continue
            if reason == "secret assignment" and PLACEHOLDER.match(match.group(2)):
                continue
            if reason == "credentials in URL" and LOCAL_HOST.search(line, match.start()):
                continue
            hits.append(f"{path}:{lineno}: {reason}")
            break  # one reason per line is enough
    return hits


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    hits = [hit for f in iter_files(argv) for hit in scan(f)]
    for hit in hits:
        print(hit)
    print("clean" if not hits else f"{len(hits)} possible secret(s) found")
    return 1 if hits else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
