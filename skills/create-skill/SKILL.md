---
name: create-skill
description: Create a new skill (including slash commands), agent or hook - in the current project, or in the KahnClaude plugin when run from its repository or when the user wants it shared. Follows Agent Skills conventions so other harnesses can read the result.
argument-hint: "[describe what to create: skill for X, agent for Y, hook for Z]"
disable-model-invocation: true
---

# Create a skill, agent or hook

## Target

The user's argument describes what to create. If empty, ask.

## Step 1: Where does it go?

- **This repository is KahnClaude** (`.claude-plugin/plugin.json` has `"name": "kahnclaude"`): create it in the plugin
  (table below, "KahnClaude" column).
- **The user wants it in KahnClaude** ("for kahnclaude", "share it", "upstream"): tell the user to run
  `/kahnclaude:contribute` (it opens a PR against KahnClaude). Stop here.
- **Otherwise**: create it in the current project ("Project" column).

| Type | Project | KahnClaude |
|------|---------|------------|
| Skill (incl. slash commands) | `.claude/skills/<name>/SKILL.md`, or `.agents/skills/<name>/` if the project already uses it for Codex/OpenCode | `skills/<name>/SKILL.md` + entry in the `skills` array of `.claude-plugin/plugin.json` |
| Agent (Claude Code only) | `.claude/agents/<name>.md` | not shipped: make it a skill with `context: fork` |
| Hook (Claude Code only) | `.claude/hooks/<name>.py`, wired in `.claude/settings.json` with `"$CLAUDE_PROJECT_DIR/.claude/hooks/<name>.py"` | `hooks/<name>.py`, wired in `hooks/hooks.json` with `"${CLAUDE_PLUGIN_ROOT}/hooks/<name>.py"` |
| Framework skill (maintains KahnClaude itself) | — | `.claude/skills/kc-<name>/SKILL.md`, never shipped |

If the type is unclear, ask. Prefer a skill: an agent only earns its place for context isolation (read-heavy work whose
conclusion is all the caller needs) or a tool restriction, and a hook only for something permissions and the harness
cannot do.

## Step 2: Check for overlap

List the existing skills, agents and hooks at the chosen location, and the installed KahnClaude skills. If something
similar exists, ask whether to extend it instead.

## Step 3: Create the file

### Skill

```markdown
---
name: <kebab-case-name>
description: "<What it does and when to use it>"
[argument-hint: "[optional argument description]"]
[disable-model-invocation: true]
[allowed-tools: Bash(git *), Read, ...]
---

# <Skill Title>

<Process, patterns, and expertise to apply>
```

- `name` equals the folder name: lowercase letters, digits, hyphens. KahnClaude plugin skills have no prefix (Claude
  Code namespaces them as `/kahnclaude:<name>`); KahnClaude framework skills use `kc-`.
- `description` ≤ 400 characters, specific enough to avoid false activations.
- `disable-model-invocation: true` for skills with side effects or that only run when the user invokes them.
- `context: fork` runs the skill in an isolated subagent in Claude Code: use it for read-heavy work whose conclusion is
  all the user needs, never for skills that ask questions.
- `argument-hint`, `allowed-tools`, `context` and `$ARGUMENTS` are Claude Code extensions: the body must still make
  sense without them ("the user's argument, if any").
- Bundled files (scripts, templates, references) live in the skill's folder and are referenced relative to it. No
  symlinks.
- Do not tell the agent to read `AGENTS.md`; harnesses load it automatically.

### Agent

```markdown
---
name: <kebab-case-name>
description: "<What it does>. Use when <specific trigger condition>."
model: inherit
tools: Read, Grep, Glob[, ...]
---

# <Role Title>

<Core instructions: what the agent does, how it thinks, what it produces>
```

- `description` ≤ 400 characters with "Use when..."; add "Use PROACTIVELY when ..." only for agents users would
  otherwise skip.
- Minimum tools: reviewers get `Read, Grep, Glob` only.

### Hook

Python, stdlib only, type hints. Exit `0` to proceed (optionally with a JSON decision on stdout: `permissionDecision`
`allow`/`deny`/`ask`), `2` to block with the reason on stderr. Never exit `1` to warn: Claude never sees it.

## Step 4: Check and document

1. `python3 -m py_compile` on any new Python file. In KahnClaude, also `claude plugin validate .`.
2. In KahnClaude: add the component to `README.md`, and to `CONTRIBUTING.md` if it introduces a convention. In a
   project: mention it in `AGENTS.md` if other contributors should know about it.
