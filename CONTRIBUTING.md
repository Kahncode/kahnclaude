# Contributing to KahnClaude

---

## Reporting Issues

Use GitHub Issues. Include:

- Claude Code version (`claude --version`)
- OS and shell environment (Windows, WSL2, macOS, Linux)
- Steps to reproduce
- Expected vs actual behavior

---

## Submitting Changes

1. Create a branch from `main` (`git checkout -b feat/your-change`)
2. Make your changes
3. Run `/review` in Claude Code on every file you changed
4. Syntax-check Python and validate the plugin: `python -m py_compile hooks/*.py skills/*/scripts/*.py skills/*/assets/*.py` and `claude plugin validate .`
5. Try it live: `claude --plugin-dir .` loads this checkout as the plugin
6. Commit with conventional format: `feat(skills): add review skill`

---

## What's Welcome

- New skills and slash commands (`skills/<name>/SKILL.md`)
- New hooks (`hooks/`)
- Improvements to the templates (`skills/init/assets/AGENTS.md`, `skills/setup/assets/CLAUDE.md`)
- Documentation improvements

## What's NOT Welcome

- Bash or DOS scripts — Python only, always
- External library dependencies in hooks without documentation
- Removing existing rules without opening an issue first
- Stack-specific opinions baked into generic components (keep it language-agnostic where possible)
- Large refactors without prior discussion

---

## Code Style

- Python strict typing for all hook scripts. NO BASH OR DOS.
- No file > 300 lines, no function > 50 lines
- Hooks use stdlib only unless dependency is clearly documented
- Run `/review` before committing
- Use `@path/to/file` syntax for absolute file path references in `.md` files (e.g. `@src/main.py`); relative or fuzzy references (e.g. `file.ext`) are fine as-is
- See `AGENTS.md` for the full standards

---

## Adding a Skill (or Slash Command)

Skills follow the Agent Skills format, so Claude Code, Codex and Copilot read the same files. A slash command is a skill.

| Kind      | Location                           | Invocation           | Meaning                                            |
| --------- | ---------------------------------- | -------------------- | -------------------------------------------------- |
| Plugin    | `skills/<name>/SKILL.md`           | `/kahnclaude:<name>` | Shipped. Listed in `.claude-plugin/plugin.json`.   |
| Framework | `.claude/skills/kc-<name>/SKILL.md` | `/kc-<name>`        | Maintains this repo. Never shipped.                |

```markdown
---
name: skill-name
description: What this skill does and when to use it
disable-model-invocation: true
---

Instructions in imperative form. The user's argument, if any, follows the skill name.
```

- `name` must equal the folder name: lowercase letters, digits and hyphens (no `:`)
- Add `disable-model-invocation: true` for workflows with side effects that should only run when the user invokes them
- Claude-only frontmatter (`allowed-tools`, `argument-hint`) and `$ARGUMENTS` are allowed but ignored by other harnesses; the body must remain understandable without them
- Do not tell the agent to read `AGENTS.md`; harnesses load it automatically
- Description must be specific enough to avoid false activations
- Plugin skills have no prefix (the plugin namespaces them); framework skills use `kc-`
- Add every plugin skill to the `skills` array of `.claude-plugin/plugin.json`: only listed skills ship
- Bundled files (scripts, assets, references) live inside the skill folder and are referenced relative to it. No symlinks: Codex drops them on install
- Refer to other plugin skills by full name: `/kahnclaude:<skill>`
- `context: fork` runs the skill in an isolated subagent in Claude Code (other harnesses ignore it and run inline). Use it for read-heavy work whose conclusion is all the user needs (`review`, `document`); never for skills that ask the user questions or confirm before writing
- **Naming:** kebab-case, start with an action verb for workflows (`review`, `commit`, `refactor`)
- **Description limit:** must not exceed 400 characters
- **After adding:** update `README.md` (component listing) and this file if you introduced new conventions

---

## No Agents

KahnClaude ships no subagents. Codex and Copilot install the same plugin but do not run Claude Code agents, so a skill that delegated to one would break there, and Claude rarely picks custom agents on its own anyway. What an agent offered maps onto skills:

- **Instructions and expertise**: the skill body, or a `references/` file shared by several skills (e.g. `skills/document/references/documenter.md`, used by `document` and `learn`).
- **Context isolation**: `context: fork` in the skill's frontmatter.

---

## Adding a Hook

Hooks live in `hooks/<name>.py` and are wired in `hooks/hooks.json`. **Python only — no bash.** They run wherever the plugin is enabled.

Only add a hook for something Claude Code does not do natively. Safety rules go in `permissions.deny` in `skills/setup/assets/settings.json` (avoid `ask` rules: they force a prompt even in auto mode); linting, formatting, secret scanning and branch policy belong to each project's git hooks and CI, not KahnClaude.

**Naming:** kebab-case describing the behavior; prefix `block-` when the hook denies or asks.

**Exit codes and output (Claude Code semantics):**

| Code | Effect |
| ---- | ------ |
| `0`  | Proceed. Print JSON on stdout to steer Claude: PreToolUse `hookSpecificOutput.permissionDecision` (`allow`/`deny`/`ask`) with `permissionDecisionReason`; PostToolUse/Stop `{"decision": "block", "reason": ...}`; `hookSpecificOutput.additionalContext` to inject context |
| `2`  | Block; stderr is fed back to Claude. On Stop this forces Claude to continue: check `stop_hook_active` to avoid loops |
| other | Non-blocking error shown to the user only; Claude never sees it. Never use `1` to "warn" |

A missing hook script makes `python3` exit 2, which blocks every matching tool call. When removing a hook, remove it from `hooks/hooks.json` in the same commit, and add it to the retired-hooks list in `skills/setup/references/legacy.md`.

**Required structure:**

```python
#!/usr/bin/env python3
"""
hook-name.py — Brief description.

Event: PreToolUse | PostToolUse | Stop | Notification | SessionStart
Matcher: Edit|Write|Bash  (tool events only)

Exit codes:
  0 — Proceed (decision, if any, returned as JSON on stdout)
  2 — Block (reason on stderr, fed back to Claude)
"""
import json
import sys


def main() -> None:
    try:
        data = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        sys.exit(0)

    tool_input = data.get("tool_input", {})

    # Your logic here. To ask the user:
    # print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
    #     "permissionDecision": "ask", "permissionDecisionReason": "why"}}))
    # To block: print("BLOCKED: reason", file=sys.stderr); sys.exit(2)
    sys.exit(0)


if __name__ == "__main__":
    main()
```

**After adding a hook:**

1. Wire it in `@hooks/hooks.json`: `python3 "${CLAUDE_PLUGIN_ROOT}/hooks/your-hook.py"`
2. Syntax-check: `python -m py_compile hooks/your-hook.py`
3. Test with mock stdin: `echo '{"tool_name":"Write","tool_input":{"file_path":"/tmp/x"}}' | python3 hooks/your-hook.py`

---

## Adding a Tech Stack Guide

Stack guides live in `skills/init/tech-stacks/<name>.md`, next to the master template `skills/init/assets/AGENTS.md`. Read `unreal.md` for the expected structure: detection pattern, numbered questions with AGENTS.md section mappings, and rationale for each question. Guides are Markdown only and are read in place by `/kahnclaude:init`; they are never copied to projects. After adding a guide, update `README.md` to list it.

**Create Project section (optional):** a guide that adds a `## Create Project` section becomes available to `/kahnclaude:new-project`. It must list, as literal bold-labelled bullets: the init command per package manager (non-interactive, no install, no git, `<target>` placeholder; write `none` when the stack has no scaffolder and the template repo is the whole project), `Template repo` (git URL of a functional, opinionated project; it overlays the init output, and the guide's `Auto-detection` rules are run against the result to skip already-answered questions, so keep those rules accurate), `Template ref`, `Default package manager` (the language's own default, e.g. npm for Node; never assume an alternative) and `Post-init` steps. Verify init flags against current docs (Context7) when adding or changing one. Helper scripts live in the skill's own folder (`skills/new-project/scripts/`) (Python, stdlib only, type hints, cross-platform) and must pass `python -m py_compile`.

---

## Updating Templates

### `@skills/init/assets/AGENTS.md`

Starting point for a new project's `AGENTS.md` (`assets/CLAUDE.md` next to it is only the one-line `@AGENTS.md` shim). When editing:

- Keep rules numbered with clear labels
- Append new rules — never remove without discussion
- Each rule must explain **why**, not just what

### `@skills/setup/assets/CLAUDE.md`

Installed at `@~/.claude/CLAUDE.md`. Keep it:

- Security and cross-project standards only
- Free of project-specific rules (those belong in the project's `AGENTS.md`)
- Safe to merge into an existing global config without conflicts

---

## Checklist Before Committing

- [ ] Component in correct location (`skills/`, `hooks/` for the plugin; `.claude/skills/kc-*` for framework skills)
- [ ] New plugin skill listed in `.claude-plugin/plugin.json`; `claude plugin validate .` passes
- [ ] `README.md` updated with description
- [ ] This file updated if new conventions introduced
- [ ] If hook: syntax-checked (`python -m py_compile`)
- [ ] If hook: wired in `@hooks/hooks.json`
- [ ] No secrets, credentials, or personal data in any file

---

## License

By contributing, you agree your contributions will be licensed under the same license as this project (see [LICENSE](LICENSE)).
