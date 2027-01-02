---
name: setup-claude-project
description: Claude Code only. Set up a project for KahnClaude - permission deny rules for teammates, optional plugin sharing, CLAUDE.local.md, .gitignore entries and AGENTS.md. Also removes an old copy-based KahnClaude install from the project.
argument-hint: "[<project-path>]"
disable-model-invocation: true
---

# KahnClaude project setup for Claude Code

Everything this skill writes is Claude Code configuration. If you are running in another harness (Codex, Copilot,
Cursor, ...), stop and tell the user this skill does not apply there; the other KahnClaude skills work without it.

The plugin brings the skills and hooks. Plugins cannot ship permissions or instruction files, so this skill writes them
into the project, once. Nothing here needs re-running when the plugin updates. For machine-wide settings, the user runs
`/kahnclaude:setup-claude-user` instead.

**Usage:** `/kahnclaude:setup-claude-project [<project-path>]`

Assets are in this skill's folder: `assets/permissions.json` (the same `permissions` block `setup-claude-user` ships).

## Merge rules

- Back up a settings file before the first write (`<file>.bak-kc`), creating it if absent.
- Deep-merge: add only entries not already present; never remove or reorder the user's entries.
- Show what will be added and confirm before writing.

## Steps

1. **Resolve `<target>`**: the argument, else `git rev-parse --show-toplevel`. If it is not a git repo, offer
   `git init`; abort if declined.

2. **Legacy check.** If `<target>/.agents/.kahnclaude` or `<target>/.claude/.kahnclaude` exists, or
   `<target>/.claude/hooks/link_skills.py` does, run the cleanup in `references/legacy.md` first, then continue.

3. **Permissions.** Merge `assets/permissions.json` into `<target>/.claude/settings.json`. Skip if the user already has
   these rules at user level and says project rules are not needed (teammates without the user-level rules are the
   reason to add them).

4. **Share the plugin with teammates** (ask, default no): add to `<target>/.claude/settings.json`
   ```json
   "extraKnownMarketplaces": { "kahnclaude": { "source": { "source": "github", "repo": "Kahncode/kahnclaude" } } },
   "enabledPlugins": { "kahnclaude@kahnclaude": true }
   ```
   so Claude Code offers to install it when someone trusts the folder.

5. **CLAUDE.local.md** (ask, default no): create `<target>/CLAUDE.local.md` with a heading and one line explaining it
   holds personal, gitignored instructions.

6. **.gitignore**: ensure `CLAUDE.local.md`, `.claude/settings.local.json` and `.env` are listed; add the missing ones.

7. **AGENTS.md**: if `<target>/AGENTS.md` is missing, or only a `CLAUDE.md` with content exists, offer to generate it:
   call the Skill tool with `init`, passing `<target>`. If it exists, offer the same in enhance mode.

8. Report what was written and what was skipped. Leave committing to the user.

## Notes

- Idempotent: safe to run again; it only adds what is missing.
- Never write hooks into settings: the plugin's `hooks/hooks.json` wires them.
