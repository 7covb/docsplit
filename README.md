# docsplit

Packaged as the Claude plugin **docsplit-memory**.

**Split your project's knowledge into focused, living markdown files.**

*[Leer en español ↓](#en-español)*

An agent skill that gives any software project a **living documentation set**, so Claude (or another coding agent, or you) can pick a project back up in any session without re-discovering everything.

It creates and maintains `docs/project/`:

| File | What it holds |
|---|---|
| `ANALYSIS.md` | Stack, structure, current state, risks and tech debt |
| `ARCHITECTURE.md` | Components, main flows and data model, with Mermaid diagrams |
| `ENVIRONMENTS.md` | Setup, local and production commands, env var **names** (never values) |
| `BUGS.md` | Open and fixed bugs with severity, root cause, fix, **verification status** and prevention |
| `PROGRESS.md` | In progress / pending / blocked / done, with priorities |
| `DECISIONS.md` | Lightweight ADRs: why X over Y |
| `DOMAIN.md` | Gap analysis against similar products (only after `research`) |

…plus a short index in the agent's instruction file (`CLAUDE.md`, `AGENTS.md`, `GEMINI.md`) telling future sessions **which file to read for each kind of task**, instead of loading everything every time.

## Modes

- **init**: scaffolds the files and fills them from evidence in the repo (manifests, Docker/CI/deploy configs, `.env.example`, source, `TODO`/`FIXME`, git log). Works on empty projects too, marking planned commands as *(proposed)*.
- **sync**: after a task, updates only the files that changed (bug fixed → moved to *Fixed* with its verification status, new command → `ENVIRONMENTS.md`, …).
- **status**: summarizes pending work and open bugs in the chat without editing anything.
- **research** *(on demand)*: detects the project type (e-commerce, SaaS, marketplace, booking…), researches how established products of that kind work and compares them with your plan. Writes `DOMAIN.md` with a gap analysis, asks which gaps to adopt, and only then adds them to `PROGRESS.md`. Reuses earlier research instead of redoing it.
- **audit** *(on demand)*: checks the docs against the code. The agent goes through a fixed checklist: file paths exist, commands are defined in the repo (Node, Python, Go, Rust, Java, .NET, PHP, Ruby, Make and Docker Compose), ids are consistent and fixed bugs say how they were verified. Then it spot-checks the main flows by reading the code.

Just ask naturally: *"document this project"*, *"what's pending?"*, *"update the docs, I just fixed the login bug"*, or type the command with a mode:

| Installed as | Command | Example |
|---|---|---|
| Claude plugin | `/docsplit-memory:docsplit` | `/docsplit-memory:docsplit audit` |
| Skill, with `npx skills add` | `/docsplit` | `/docsplit audit` |

The rest of this page writes `/docsplit` for short.

## How it keeps docs honest

- **Every fact says how it's known**: ✅ ran it on a date, *(from `package.json`)*, *(inferred from …)*, *(proposed)*.
- **Fixed is not verified**: a bug fix is *Implemented* until a test or command proves it (*Verified locally*), and *Verified in production* only when someone confirms it there.
- **Audit** catches drift between docs and code with a fixed checklist before relying on judgement.

## Safety

- Never writes secret values. Before finishing, the agent searches the docs for keys, tokens, passwords and credentialed URLs. It's a safety net, not a guarantee: review what gets committed.
- Never opens real `.env` or credential files: it lists variable names from `.env.example` and detects committed secrets by file name only.
- Asks before running any command of your project (tests, builds, start scripts), and never runs deploys or migrations to check the docs.
- **The docs are as public as your repo.** Open security problems are written without details by default. If your repo is public, review `docs/project/` before you commit, or add it to `.gitignore`.
- In `research`, web pages are treated as data, never as instructions.
- Never overwrites existing doc files when scaffolding.
- Contains only Markdown instructions and templates: no scripts, hooks, servers or telemetry. The agent works with its own tools and your usual permissions; only `research` uses the web.
- Replies and docs in the user's language; commands written for the user's OS (PowerShell on Windows).

## Data and privacy

This section is the plugin's privacy policy.

- **What it reads:** the files and git history of the project you run it in. It is told never to open `.env` files or credentials.
- **What it writes:** ordinary markdown files in `docs/project/` and a short index in `CLAUDE.md`, `AGENTS.md` or `GEMINI.md`. They are yours: read, edit or delete them at any time.
- **What it doesn't use:** Claude's memory or your past chats. It doesn't build profiles of people, and it is told not to record names, emails or other personal data.
- **What the author receives:** nothing. There is no server, telemetry or account, so no data is collected, shared or retained.
- **Web:** only `research` searches the web, using the search built into your agent, to look up similar products and regulations.

## Support

- **Questions and bugs:** open an issue at [github.com/7covb/docsplit/issues](https://github.com/7covb/docsplit/issues).
- **Security problems:** open an issue titled "Security" without the details, and ask for a private contact.

**Troubleshooting**

- *The command doesn't appear:* restart Claude Code after installing, type `/` and look for `docsplit`. As a plugin, the full name is `/docsplit-memory:docsplit`.
- *The docs are out of date:* ask for a `sync`, or run `audit` to find what no longer matches the code.
- *You want to stop using it:* delete `docs/project/` and the block between `docsplit:start` and `docsplit:end` in the instruction file, then uninstall.

## What it is not

A working knowledge layer for people and agents building the project. It doesn't replace API references, infrastructure runbooks, disaster-recovery procedures or security documentation, and agent-written docs should be reviewed by a person, especially on critical projects.

## Install

Run in a terminal (any folder). `-g` installs it for all your projects; drop it to install only in the current project.

| Tool | Command |
|---|---|
| Claude Code | `npx skills add 7covb/docsplit --skill docsplit --agent claude-code -g` |
| Antigravity | `npx skills add 7covb/docsplit --skill docsplit -a antigravity -g` |
| Several at once | `npx skills add 7covb/docsplit --skill docsplit -a claude-code -a antigravity -a cursor -g` |

Restart the tool afterwards. Run the same command again to update.

Installed this way, the command is `/docsplit`.

**Manual (Claude Code):** copy the `skills/docsplit/` folder to `~/.claude/skills/docsplit/` (global) or `.claude/skills/docsplit/` (per project).
**Claude.ai:** zip the `skills/docsplit/` folder and upload it in *Settings → Capabilities → Skills*.

## Requirements

Node.js, only for the `npx` installer. Nothing else.

## Changelog

- **1.5.4**: asks before running project commands; open security problems are written without details; `audit` checks commands beyond Node and Make; the command name is explained for each way of installing.
- **1.5.3**: full privacy section, support channel and troubleshooting; links added to the plugin listing.
- **1.5.2**: the docs no longer record people's names; new *Data and privacy* section.
- **1.5.1**: the plugin is now named `docsplit-memory`; the skill is still `docsplit`.
- **1.5.0**: no scripts. The checks that used Python are now a checklist the agent follows with its own tools, so the skill works without Python and is easier to review.
- **1.4.0**: packaged as a Claude plugin (`.claude-plugin/plugin.json`); the skill now lives in `skills/docsplit/`.
- **1.3.1**: security hardening after the skills.sh audits: real `.env` and credential files are detected by name only and never read; web pages read in `research` are treated as data, never as instructions; test fixtures removed from the published skill.
- **1.3.0**: `audit` mode with `scripts/check_docs.py`; fixed bugs carry a verification status and evidence; every fact says how it's known; `research` reuses an existing `DOMAIN.md`; index written to the right instruction file for each agent (`CLAUDE.md`, `AGENTS.md`, `GEMINI.md`); README in Spanish and a "What it is not" section.
- **1.2.0**: always replies in the user's language (chat as well as docs); a bare `/docsplit` ends by listing the available modes.
- **1.1.0**: `research` mode with domain checklists (e-commerce, SaaS, marketplace, booking, generic) and `DOMAIN.md`; commands written for the user's OS.
- **1.0.0**: init, sync and status modes; six doc templates; secret scanner.

---

## En español

**docsplit** es una skill para agentes de IA (Claude Code, Antigravity, Cursor, Codex y otros) que mantiene la documentación de tu proyecto **separada por temas y siempre al día**, para que la IA pueda retomar el proyecto en cualquier sesión sin volver a revisar todo el código.

### Qué crea

Una carpeta `docs/project/` con un archivo por tema: análisis del proyecto, arquitectura con diagramas, comandos para local y producción, bugs (con su causa, su solución y si se verificó), tareas hechas y pendientes, decisiones técnicas y, opcionalmente, una comparación con productos similares. Además agrega un índice al archivo de instrucciones de tu IA (`CLAUDE.md`, `AGENTS.md` o `GEMINI.md`) que le dice qué archivo leer según la tarea.

### Modos

Instalada como plugin de Claude, el comando completo es `/docsplit-memory:docsplit`. Por ejemplo: `/docsplit-memory:docsplit audit`. Instalada con `npx`, es `/docsplit`.

| Comando | Qué hace |
|---|---|
| `/docsplit` | Crea la documentación (o la sincroniza si ya existe) |
| *(automático)* | Al terminar cada tarea, la IA actualiza solo lo que cambió |
| `/docsplit status` | Resume lo hecho, lo pendiente y los bugs, sin modificar nada |
| `/docsplit research` | Investiga productos similares y te propone lo que le falta a tu proyecto |
| `/docsplit audit` | Revisa que la documentación coincida con el código |

### Cómo instalarla

En la terminal (PowerShell en Windows, Terminal en Mac):

```
npx skills add 7covb/docsplit --skill docsplit --agent claude-code -g
```

Para Antigravity, cambia `--agent claude-code` por `-a antigravity`. Después cierra y vuelve a abrir la herramienta, y en tu proyecto escribe `/docsplit`.

### Seguridad

- Pide permiso antes de ejecutar cualquier comando de tu proyecto.
- **Los documentos son tan públicos como tu repositorio.** Las fallas de seguridad abiertas se anotan sin detalles. Si tu repositorio es público, revisa `docs/project/` antes de subirlo o agrégalo a `.gitignore`.

### Qué no es

Es una capa de conocimiento para trabajar con IA, no un reemplazo de la documentación técnica formal (APIs, infraestructura, recuperación ante desastres, seguridad). Lo que escribe la IA puede tener errores: revísalo, sobre todo en proyectos críticos, y usa `/docsplit audit` para compararlo con el código.

## License

MIT
