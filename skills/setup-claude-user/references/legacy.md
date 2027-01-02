# Removing copy-based KahnClaude installs

Before the plugin, `/kc-install` and `/kc-install-global` copied skills, agents and hooks into projects and
`~/.claude/`. Those copies now duplicate the plugin (`/commit` next to `/kahnclaude:commit`) and their hooks run twice.
This cleanup removes them.

Make a dry-run list first, grouped as below, and wait for confirmation. Compare files after normalising CRLF to LF.
**Never delete a file that differs from what KahnClaude shipped without asking**: a modified copy is the user's work.
For each one, offer: delete, keep as a project skill/agent, or keep and run `/kahnclaude:contribute` (no argument) later
to send the change upstream.

The plugin root is two folders up from this skill's folder; its `skills/` and `hooks/` are the current versions to
compare against.

## What KahnClaude used to ship

- **Skills**: answer, commit, document, explain, github-issue, github-issue-plan, jira, jira-plan, learn, linear,
  linear-plan, pr, progress, refactor, review, security-check, test, worktree, kc-update, kc-create-agent-skill,
  kc-fix-agent-skill, link-skills. Renamed since: kc-fix-agent-skill is now `fix-skill`, kc-create-agent-skill is now
  `create-skill`.
- **Agents** (in `core/`, `backend/`, `frontend/`, `mobile/`, `python/` subfolders): code-reviewer, test-writer,
  documenter (now folded into the `review`, `test` and `document` skills), code-archaeologist, performance-optimizer,
  tech-lead-orchestrator, api-dev, backend-dev, supabase-dev, frontend-dev, react-component-dev, react-nextjs-dev,
  tailwind-css-dev, react-native-component-dev, react-native-expo-dev, devops-cicd-dev, fastapi-dev, python-dev,
  security-dev. None are shipped any more.
- **Hooks**: link_skills.py, block-write-outside-repo.py, notify.py, and the older after-edit.py,
  block-dangerous-commands.py, block-secrets.py, check-branch.py, check-env-sync.py, lint-on-stop.py,
  verify-no-secrets.py.

A skill or agent whose name is not in these lists is the project's own: never touch it.

## User-level cleanup (`~/.claude/`)

1. In `~/.claude/settings.json` (back it up first), remove `hooks` entries referencing
   `~/.claude/hooks/block-write-outside-repo.py`, `notify.py` or any retired hook above; then delete those scripts from
   `~/.claude/hooks/`.
2. Shipped skills in `~/.claude/skills/` and agents in `~/.claude/agents/`: same rules as for shipped skills and agents
   in a project: identical to what KahnClaude shipped → delete; modified → ask.
3. Keep `statusLine`, `permissions`, `autoMode` and `~/.claude/statusline.py`: this skill manages them in place.
4. Delete `~/.claude/.kahnclaude`.
