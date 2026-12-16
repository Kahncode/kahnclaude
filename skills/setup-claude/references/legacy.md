# Removing copy-based KahnClaude installs

Before the plugin, `/kc-install` and `/kc-install-global` copied skills, agents and hooks into projects and `~/.claude/`. Those copies now duplicate the plugin (`/commit` next to `/kahnclaude:commit`) and their hooks run twice. This cleanup removes them.

Make a dry-run list first, grouped as below, and wait for confirmation. Compare files after normalising CRLF to LF. **Never delete a file that differs from what KahnClaude shipped without asking**: a modified copy is the user's work. For each one, offer: delete, keep as a project skill/agent, or keep and run `/kahnclaude:contribute` (no argument) later to send the change upstream.

The plugin root is two folders up from this skill's folder; its `skills/` and `hooks/` are the current versions to compare against.

## What KahnClaude used to ship

- **Skills**: answer, commit, document, explain, github-issue, github-issue-plan, jira, jira-plan, learn, linear, linear-plan, pr, progress, refactor, review, security-check, test, worktree, kc-update, kc-create-agent-skill, kc-fix-agent-skill, link-skills. Renamed since: kc-fix-agent-skill is now `fix-skill`, kc-create-agent-skill is now `create-skill`.
- **Agents** (in `core/`, `backend/`, `frontend/`, `mobile/`, `python/` subfolders): code-reviewer, test-writer, documenter (now folded into the `review`, `test` and `document` skills), code-archaeologist, performance-optimizer, tech-lead-orchestrator, api-dev, backend-dev, supabase-dev, frontend-dev, react-component-dev, react-nextjs-dev, tailwind-css-dev, react-native-component-dev, react-native-expo-dev, devops-cicd-dev, fastapi-dev, python-dev, security-dev. None are shipped any more.
- **Hooks**: link_skills.py, block-write-outside-repo.py, notify.py, and the older after-edit.py, block-dangerous-commands.py, block-secrets.py, check-branch.py, check-env-sync.py, lint-on-stop.py, verify-no-secrets.py.

A skill or agent whose name is not in these lists is the project's own: never touch it.

## Project cleanup

Run in `<target>`. Require a clean working tree (`git status --porcelain`); otherwise ask the user to commit or stash first.

1. **Hook wiring first.** In `.claude/settings.json` and `.claude/settings.local.json`, remove every `hooks` entry whose command references one of the hooks above, dropping matcher groups and events left empty. Do this before deleting scripts: a hook pointing at a missing script makes `python3` fail on every matching tool call.
2. **Hook scripts.** Delete those hooks from `.claude/hooks/`; remove the folder if empty.
3. **Skill projection.** If `.claude/skills` is a symlink or junction to `.agents/skills`, remove the link only (never recurse into it; on Windows use `rmdir` on the junction, not a recursive delete). If it is a managed copy (contains `.kahnclaude-copy`), delete it. Delete leftover `.claude/skills.bak-*` folders after confirmation.
4. **Shipped skills.** For each shipped skill in `.agents/skills/` (or `.claude/skills/`, for v1 installs): identical to the plugin's version, or to the old shipped version recorded by the manifest's `commit` → delete. Different → ask (see above). `kc-update` and `link-skills` are deleted outright unless modified.
5. **Project skills left behind.** If `.agents/skills/` still holds the project's own skills, leave them; Codex and OpenCode read that folder and Claude Code needs `.claude/skills/` to see them. Ask whether to move them to `.claude/skills/` (Claude Code only) or keep `.agents/skills/` and commit a copy, never a symlink, in `.claude/skills/`.
6. **Agents.** KahnClaude agents in `.claude/agents/` (any subfolder): unmodified since the install (compare with the manifest's `commit` when there is one) → delete. Modified, or no way to tell → ask: keep as project agents, or delete. Remove empty subfolders.
7. **Gitignore.** Remove the `.claude/skills`, `.claude/skills.bak-*`, `.claude/skills.*`, `.claude/agents.*` entries KahnClaude added (only those lines).
8. **Manifest.** Delete `.agents/.kahnclaude` or `.claude/.kahnclaude`.
9. Commit as `chore: replace KahnClaude copies with the kahnclaude plugin` after showing `git status`.

## User-level cleanup (`~/.claude/`)

1. In `~/.claude/settings.json` (back it up first), remove `hooks` entries referencing `~/.claude/hooks/block-write-outside-repo.py`, `notify.py` or any retired hook above; then delete those scripts from `~/.claude/hooks/`.
2. Shipped skills in `~/.claude/skills/` and agents in `~/.claude/agents/`: same rules as project steps 4 and 6.
3. Keep `statusLine`, `permissions`, `autoMode` and `~/.claude/statusline.py`: setup manages them in place.
4. Delete `~/.claude/.kahnclaude`.
