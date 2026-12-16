---
name: setup-claude
description: Claude Code only. Configure what the KahnClaude plugin cannot ship itself - permission deny rules, status line, auto mode context and global instructions at user level, or permissions, gitignore and AGENTS.md in a project. Also removes old copy-based KahnClaude installs (v1/v2) from a project or ~/.claude.
argument-hint: "[user | project [<project-path>]]"
disable-model-invocation: true
---

# KahnClaude setup for Claude Code

Everything this skill writes is Claude Code configuration (`~/.claude/`, `.claude/settings.json`, `CLAUDE.md`). If you are running in another harness (Codex, Copilot, Cursor, ...), stop and tell the user this skill does not apply there; the other KahnClaude skills work without it.

The plugin itself brings the skills and hooks. Plugins cannot ship permissions, a status line or instruction files, so this skill writes those into settings, once per machine (`user`) or once per project (`project`). Nothing here needs re-running when the plugin updates.

**Usage:** `/kahnclaude:setup-claude [user | project [<project-path>]]`. With no argument, ask which scope.

Assets are in this skill's folder: `assets/settings.json` (permissions, `autoMode`, `statusLine`), `assets/CLAUDE.md` (global instructions), `assets/statusline.py`.

## Merge rules (both scopes)

- Back up a settings file before the first write (`<file>.bak-kc`), creating it if absent.
- Deep-merge: add only entries not already present; never remove or reorder the user's entries.
- Show what will be added and confirm before writing.

## Scope: user (`~/.claude/`)

1. **Legacy check.** If `~/.claude/.kahnclaude` exists, or `~/.claude/settings.json` wires `block-write-outside-repo.py` or `notify.py` from `~/.claude/hooks/`, run the user-level cleanup in `references/legacy.md` first. The plugin now runs both hooks; keeping the old wiring runs them twice.

2. **Ask what to set up** (multi-select, nothing preselected; show what already exists first):
   - **Permissions**: the `permissions` deny rules from `assets/settings.json` (secret files, credentials, destructive `rm -rf`)
   - **Status line**: copy `assets/statusline.py` to `~/.claude/statusline.py` and add the `statusLine` key
   - **Auto mode context**: the `autoMode` block. Ask for `<GITHUB_OWNER>` (trusted GitHub user or org) and `<WORKSPACE_PATH>` (folder holding their repositories) and substitute them. For `environment`, skip a template line whose `**Label**:` prefix an existing line already uses.
   - **Global instructions**: merge `assets/CLAUDE.md` into `~/.claude/CLAUDE.md`. If absent, copy it; otherwise append only the sections (separated by `---`) that are missing. Never overwrite existing sections.

   If nothing is picked, stop without writing.

3. Apply the picked parts to `~/.claude/settings.json` and files per the merge rules. Ask before overwriting an existing `statusline.py` that differs.

4. Report what was added, skipped, and already present.

## Scope: project

1. **Resolve `<target>`**: the argument, else `git rev-parse --show-toplevel`. If it is not a git repo, offer `git init`; abort if declined.

2. **Legacy check.** If `<target>/.agents/.kahnclaude` or `<target>/.claude/.kahnclaude` exists, or `<target>/.claude/hooks/link_skills.py` does, run the project cleanup in `references/legacy.md` first, then continue.

3. **Permissions.** Merge the `permissions` block of `assets/settings.json` into `<target>/.claude/settings.json`. Skip if the user already has these rules at user level and says project rules are not needed (teammates without the user-level rules are the reason to add them).

4. **Share the plugin with teammates** (ask, default no): add to `<target>/.claude/settings.json`
   ```json
   "extraKnownMarketplaces": { "kahnclaude": { "source": { "source": "github", "repo": "Kahncode/kahnclaude" } } },
   "enabledPlugins": { "kahnclaude@kahnclaude": true }
   ```
   so Claude Code offers to install it when someone trusts the folder.

5. **CLAUDE.local.md** (ask, default no): create `<target>/CLAUDE.local.md` with a heading and one line explaining it holds personal, gitignored instructions.

6. **.gitignore**: ensure `CLAUDE.local.md`, `.claude/settings.local.json` and `.env` are listed; add the missing ones.

7. **AGENTS.md**: if `<target>/AGENTS.md` is missing, or only a `CLAUDE.md` with content exists, offer to generate it: call the Skill tool with `init`, passing `<target>`. If it exists, offer the same in enhance mode.

8. Report what was written and what was skipped. Leave committing to the user.

## Notes

- Idempotent: safe to run again; it only adds what is missing.
- Never write hooks into settings: the plugin's `hooks/hooks.json` wires them.
