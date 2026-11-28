# docsplit

**Split your project's knowledge into focused, living markdown files.**

An agent skill that gives any software project a **living documentation set** — so Claude (or you) can pick a project back up in any session without re-discovering everything.

It creates and maintains `docs/project/`:

| File | What it holds |
|---|---|
| `ANALYSIS.md` | Stack, structure, current state, risks and tech debt |
| `ARCHITECTURE.md` | Components, main flows and data model, with Mermaid diagrams |
| `ENVIRONMENTS.md` | Setup, local and production commands, env var **names** (never values) |
| `BUGS.md` | Open and fixed bugs with severity, root cause, fix and prevention |
| `PROGRESS.md` | In progress / pending / blocked / done, with priorities |
| `DECISIONS.md` | Lightweight ADRs: why X over Y |

…plus a short index in `CLAUDE.md` (and `AGENTS.md` if present) telling future sessions **which file to read for each kind of task**, instead of loading everything every time.

## Modes

- **init** — scaffolds the files and fills them from evidence in the repo (manifests, Docker/CI/deploy configs, `.env.example`, source, `TODO`/`FIXME`, git log). Works on empty projects too, marking unknowns as `_TBD_`.
- **sync** — after a task, updates only the files that changed (bug fixed → moved to *Fixed*, new command → `ENVIRONMENTS.md`, …).
- **status** — summarizes pending work and open bugs in the chat without editing anything.
- **research** *(on demand)* — detects the project type (e-commerce, SaaS, marketplace, booking…), researches how established products of that kind work, and compares them with your plan. It writes `DOMAIN.md` with a gap analysis (✅ / ⚠️ / ❌, MVP / Later / Optional), asks you which gaps to adopt, and only then adds them to `PROGRESS.md`. Includes baseline checklists, so it works without web access too.

Just ask naturally: *"documenta este repo"*, *"document this project"*, *"what's pending?"*, *"update the docs, I just fixed the login bug"*, *"/docsplit research"*.

## Safety

- Never writes secret values. A bundled scanner (`scripts/check_secrets.py`) checks the docs for keys, tokens, passwords and credentialed URLs before finishing.
- Never overwrites existing doc files when scaffolding (`scripts/init_docs.py`).
- Docs are written in the user's language.

## Install

**Claude Code / Cursor / Codex (skills CLI):**
```bash
npx skills add git-72023/docsplit --skill docsplit --agent claude-code
```

**Manual (Claude Code):** copy this folder to `~/.claude/skills/docsplit/` (global) or `.claude/skills/docsplit/` (per project).

**Claude.ai:** zip the folder and upload it in *Settings → Capabilities → Skills*.

## Requirements

Python 3.8+ for the helper scripts (optional — the skill falls back to creating files by hand).

## Changelog

- **1.2.0** — always replies in the user's language (chat as well as docs); a bare `/docsplit` ends by listing the available modes.
- **1.1.0** — `research` mode with domain checklists (e-commerce, SaaS, marketplace, booking, generic) and `DOMAIN.md`; commands written for the user's OS (PowerShell on Windows).
- **1.0.0** — init, sync and status modes; six doc templates; secret scanner.

## License

MIT
