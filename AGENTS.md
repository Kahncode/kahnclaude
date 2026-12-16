# AGENTS.md — KahnClaude Framework

Instructions for coding agents (Claude Code, Codex, OpenCode, pi) working on the KahnClaude framework itself. `CLAUDE.md` is a one-line shim that imports this file.

---

## Absolute Rules

### NEVER Modify the Inspiration Folder

`inspiration/` contains third-party reference projects. It is read-only.

- NEVER edit, delete, or create files in `inspiration/`
- NEVER commit changes inside `inspiration/`
- Read inspiration projects for reference only — extract ideas, never copy verbatim

### NEVER Commit Secrets

- NEVER commit `.env`, credentials, API keys, or tokens
- `.env` and `CLAUDE.local.md` must always be in `.gitignore`

---

## Framework Structure

| Folder | Purpose |
|--------|---------|
| `.claude-plugin/` | `plugin.json` (manifest; its `skills` array decides which skills ship) and `marketplace.json` (the repo is its own marketplace) |
| `skills/` | Plugin skills, including slash-command workflows (Agent Skills format, read by Claude Code, Codex, Copilot). Templates and scripts a skill needs live in its folder |
| `hooks/` | Plugin hook scripts and `hooks.json` wiring (Claude Code only) |
| `.claude/skills/` | Framework-only `kc-` skills that maintain this repo; never shipped |
| `.claude/settings.json` | This repo's own permissions |
| `inspiration/` | Read-only third-party references |

---

## Adding a New Component

When adding any component (skill or slash command, agent, hook), update ALL of:

1. The component file itself in `skills/<name>/SKILL.md` (plus its entry in `@.claude-plugin/plugin.json`), `hooks/`, or `.claude/skills/kc-<name>/` for a framework-only skill
2. `README.md` — component listing and description
3. `CONTRIBUTING.md` — any new conventions introduced

If adding a hook: wire it in `@hooks/hooks.json` with a `${CLAUDE_PLUGIN_ROOT}` path. If removing one: remove it from `hooks.json` and add it to the retired-hooks list in `@skills/setup/references/legacy.md`, which cleans old copy-based installs.

---

## Hooks (Python Only)

All hooks in `.claude/hooks/` must be written in Python. No bash. Reasons:
- Cross-platform (Windows, macOS, Linux, WSL)
- No shell quoting edge cases
- Easier to test and maintain

Hooks must use only Python stdlib unless the dependency is explicitly documented and widely available.

---

## Code Style

This repo primarily contains Markdown and Python. Follow these conventions:

### Markdown (skills, agents, templates)
- Use YAML frontmatter for metadata fields (name, description)
- Skills must not depend on Claude-only features; Claude-specific frontmatter (`allowed-tools`, `argument-hint`) is allowed but optional to the body's meaning
- Do not tell agents to read `AGENTS.md`; harnesses load it automatically
- Skill `name` must equal its folder name (lowercase, digits, hyphens; no `:`)
- Keep skill prompts actionable and specific
- No emojis unless the user explicitly requested them
- No file > 300 lines
- `description` fields must not exceed 400 characters
- Use `@path/to/file` syntax for absolute file path references in `.md` files (e.g. `@src/main.py`, `@.claude/settings.json`); relative or fuzzy references (e.g. `file.ext`, `skills/`) are fine as-is
- The plugin ships no agents, so every skill works in every harness. For context isolation, give a skill `context: fork` (Claude Code runs it in a subagent, other harnesses inline); never on a skill that must ask the user questions

### Python (hooks and skill scripts)
- Scripts a skill needs live in that skill's `scripts/` folder (e.g. `skills/new-project/scripts/`), never in a top-level `scripts/`; reference them relative to the skill folder. No symlinks anywhere in the plugin: Codex drops them on install
- Type hints on all functions
- Hook exit codes (Claude Code semantics): `0` = proceed, optionally with a JSON decision on stdout (`permissionDecision`: `allow`/`deny`/`ask`, or `decision: "block"`); `2` = block, reason on `stderr` (fed back to Claude). Never exit `1` to warn: Claude never sees it
- Prefer `permissions` deny rules over a hook when they can express the rule; avoid `ask` rules, which force a prompt even in auto mode
- No external dependencies without documentation

---

## Workflow

- Work on feature branches — `feat/<name>`, `fix/<name>`, `docs/<name>`
- Keep commits focused: one logical change per commit
- Run `python -m py_compile hooks/*.py skills/*/scripts/*.py skills/*/assets/*.py` and `claude plugin validate .` before committing
- Run `claude --plugin-dir .` to test this checkout as the plugin
