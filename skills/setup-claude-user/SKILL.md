---
name: setup-claude-user
description: Claude Code only. Once per machine, configure what the KahnClaude plugin cannot ship - permission deny rules, status line, auto mode context, and the global CLAUDE.md when one exists, in ~/.claude. Also removes an old copy-based KahnClaude install from ~/.claude.
disable-model-invocation: true
---

# KahnClaude user setup for Claude Code

Everything this skill writes is Claude Code configuration. If you are running in another harness (Codex, Copilot,
Cursor, ...), stop and tell the user this skill does not apply there; the other KahnClaude skills work without it.

The plugin brings the skills and hooks. Plugins cannot ship permissions, a status line or instruction files, so this
skill writes them into `~/.claude/`, once per machine. Nothing here needs re-running when the plugin updates. For a
project, the user runs `/kahnclaude:setup-claude-project` instead.

Assets are in this skill's folder: `assets/settings.json` (permissions, `autoMode`, `statusLine`), `assets/CLAUDE.md`
(global instructions), `assets/statusline.py`.

## Merge rules

- Back up a settings file before the first write (`<file>.bak-kc`), creating it if absent.
- Deep-merge: add only entries not already present; never remove or reorder the user's entries.
- Show what will be added and confirm before writing.

## Steps

1. **Legacy check.** If `~/.claude/.kahnclaude` exists, or `~/.claude/settings.json` wires `block-write-outside-repo.py`
   or `notify.py` from `~/.claude/hooks/`, run the cleanup in `references/legacy.md` first. The plugin now runs both
   hooks; keeping the old wiring runs them twice.

2. **Ask what to set up** (multi-select, nothing preselected; show what already exists first):
   - **Permissions**: the `permissions` deny rules from `assets/settings.json` (secret files, credentials, destructive
     `rm -rf`)
   - **Status line**: copy `assets/statusline.py` to `~/.claude/statusline.py` and add the `statusLine` key
   - **Auto mode context**: the `autoMode` block. Ask for `<GITHUB_OWNER>` (trusted GitHub user or org) and
     `<WORKSPACE_PATH>` (folder holding their repositories) and substitute them. For `environment`, skip a template line
     whose `**Label**:` prefix an existing line already uses.
   - **Global instructions**: only when `~/.claude/CLAUDE.md` already exists: append the sections of `assets/CLAUDE.md`
     (separated by `---`) that it lacks. Never overwrite existing sections. When the file is absent, do not offer this
     part and never create the file.

   If nothing is picked, stop without writing.

3. Apply the picked parts to `~/.claude/settings.json` and files per the merge rules. Ask before overwriting an existing
   `statusline.py` that differs.

4. Report what was added, skipped, and already present.

## Notes

- Idempotent: safe to run again; it only adds what is missing.
- Never write hooks into settings: the plugin's `hooks/hooks.json` wires them.
