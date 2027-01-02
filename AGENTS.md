# AGENTS.md — KahnClaude Framework

Instructions for coding agents (Claude Code, Codex, OpenCode, pi) working on the KahnClaude framework itself.
`CLAUDE.md` is a one-line shim that imports this file.

## Objective

KahnClaude is a personal, harness-neutral skill pack, distributed straight from this GitHub repository (not a public
marketplace):

- **Claude Code first**: the repo root is a Claude Code plugin (`.claude-plugin/`), with hooks and the
  `setup-claude-user` / `setup-claude-project` skills on top of the skills.
- **Every other harness gets the same skills**: Codex and Copilot install the plugin through the `.claude-plugin/`
  fallback, Gemini CLI with `gemini skills install`, everything else through skills.sh (`npx skills add`). Skills must
  therefore work without Claude-only features.
- **Nothing is copied into projects**: harnesses install and update the plugin themselves. Project-level setup is
  limited to what plugins cannot ship (permissions, settings, instruction files).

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
| `skills/` | Plugin skills, including slash-command workflows (Agent Skills format, read by every harness). Each folder is self-contained: `SKILL.md`, `agents/openai.yaml` (Codex metadata), and any `references/`, `assets/`, `scripts/` |
| `hooks/` | Plugin hook scripts and `hooks.json` wiring (Claude Code only) |
| `.claude/skills/` | Framework-only `kc-` skills that maintain this repo; never shipped (`metadata.internal: true` hides them from skills.sh) |
| `.claude/settings.json` | This repo's own permissions |
| `inspiration/` | Read-only third-party references |

---

## Adding a New Component

When adding any component (skill or slash command, agent, hook), update ALL of:

1. The component file itself in `skills/<name>/SKILL.md` (plus `skills/<name>/agents/openai.yaml` and its entry in
   `@.claude-plugin/plugin.json`), `hooks/`, or `.claude/skills/kc-<name>/` for a framework-only skill (with
   `metadata.internal: true`)
2. `README.md` — component listing and description
3. `CONTRIBUTING.md` — any new conventions introduced

If adding a hook: wire it in `@hooks/hooks.json` with a `${CLAUDE_PLUGIN_ROOT}` path. If removing one: remove it from
`hooks.json` and add it to the retired-hooks list in both `@skills/setup-claude-user/references/legacy.md` and
`@skills/setup-claude-project/references/legacy.md`, which clean old copy-based installs.

Permission rules exist twice, because skills are self-contained: `skills/setup-claude-user/assets/settings.json`
(`permissions` block) and `skills/setup-claude-project/assets/permissions.json`. Change both in the same commit.

---

## Hooks (Python Only)

All hooks in `hooks/` must be written in Python. No bash. Reasons:
- Cross-platform (Windows, macOS, Linux, WSL)
- No shell quoting edge cases
- Easier to test and maintain

Hooks must use only Python stdlib unless the dependency is explicitly documented and widely available.

Commands in hooks, skills and docs call `python3`, never `python`: stock macOS and many Linux distributions have no
`python`.

---

## Code Style

This repo primarily contains Markdown and Python. Follow these conventions:

### Markdown (skills, agents, templates)
- Use YAML frontmatter for metadata fields (name, description)
- Skills must not depend on Claude-only features; Claude-specific frontmatter (`allowed-tools`, `argument-hint`) is
  allowed but optional to the body's meaning
- Do not tell agents to read `AGENTS.md`; harnesses load it automatically
- Skill `name` must equal its folder name (lowercase, digits, hyphens; no `:`)
- Keep skill prompts actionable and specific
- No emojis unless the user explicitly requested them
- Lines of at most 120 characters, files of at most 36,000. Exempt: table rows (600 at most), code blocks, front matter,
  a single link or word. Break only the lines you change
- `description` fields must not exceed 400 characters
- Use `@path/to/file` syntax for absolute file path references in `.md` files (e.g. `@src/main.py`,
  `@.claude/settings.json`); relative or fuzzy references (e.g. `file.ext`, `skills/`) are fine as-is
- The plugin ships no agents, so every skill works in every harness. For context isolation, give a skill `context: fork`
  (Claude Code runs it in a subagent, other harnesses inline); never on a skill that must ask the user questions

### Harness neutrality (skills)
- **Self-contained folders**: a skill never reads files from another skill's folder (no `../other-skill/`). skills.sh
  installs skills one by one, so the other folder may be missing. Shared material lives in the skill that owns it; other
  skills reach it by calling that skill
- **Calling another skill**: write "Call the Skill tool with `<name>`" (bare name, no `/`, no `kahnclaude:` namespace),
  one skill per call. `/kahnclaude:<name>` is Claude Code syntax: use it only in text shown to a human
- **User-invoked skills** (`disable-model-invocation: true`, paired with `policy.allow_implicit_invocation: false` in
  `agents/openai.yaml`) can only be started by a human, never by another skill. To chain into one, tell the user to run
  it
- **`agents/openai.yaml`**: every skill has one with `interface.display_name` and `interface.short_description`; keep
  its invocation policy in sync with `disable-model-invocation`
- **Claude Code only** features are fine when isolated: hooks, `setup-claude-user` and `setup-claude-project` (named for
  their harness; a future `setup-codex-*` would sit next to them), `context: fork`, `allowed-tools`, `argument-hint`,
  `$ARGUMENTS`. A skill body must still make sense without them

### Python (hooks and skill scripts)
- Scripts a skill needs live in that skill's `scripts/` folder (e.g. `skills/new-project/scripts/`), never in a
  top-level `scripts/`; reference them relative to the skill folder. No symlinks anywhere in the plugin: Codex drops
  them on install
- Type hints on all functions
- Hook exit codes (Claude Code semantics): `0` = proceed, optionally with a JSON decision on stdout
  (`permissionDecision`: `allow`/`deny`/`ask`, or `decision: "block"`); `2` = block, reason on `stderr` (fed back to
  Claude). Never exit `1` to warn: Claude never sees it
- Prefer `permissions` deny rules over a hook when they can express the rule; avoid `ask` rules, which force a prompt
  even in auto mode
- No external dependencies without documentation

---

## Workflow

- Work on feature branches — `feat/<name>`, `fix/<name>`, `docs/<name>`
- Keep commits focused: one logical change per commit
- Run `python3 -m py_compile hooks/*.py skills/*/scripts/*.py skills/*/assets/*.py` and `claude plugin validate .`
  before committing
- CI checks the Markdown limits (`.github/workflows/markdown.yml`). Run the check before committing; `--fix` breaks long
  lines and reports what is left to fix by hand:

  ```sh
  uvx --python 3.15 --from "fact-sdk @ git+https://github.com/Kahncode/fact@main#subdirectory=sdk" fact-markdown --fix
  ```

- `npx skills@latest add . --list` shows what skills.sh would install (should list the plugin skills only)
- Run `claude --plugin-dir .` to test this checkout as the plugin
