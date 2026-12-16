# KahnClaude

> A personal Claude Code plugin: workflow skills, safety hooks and AGENTS.md templates. Install it once; it updates itself. Codex and Copilot CLI can install the same skills.

---

## What Is This?

KahnClaude is a **plugin**, not a project scaffold. Once installed, every project gets structured workflows (commit, PR, issue trackers, review, tests, docs), a write guard and desktop notifications, plus `/kahnclaude:init` to generate a tailored `AGENTS.md`.

Nothing is copied into your projects, so there is nothing to update per project.

---

## Install (Claude Code)

Three steps: the plugin, then the global rules once per machine, then optionally each project.

### 1. Install the plugin

```
/plugin marketplace add Kahncode/kahnclaude
/plugin install kahnclaude@kahnclaude
```

On Claude Code 2.1.275 or later, one line does both: `/plugin install kahnclaude --marketplace Kahncode/kahnclaude`.

Install at **user scope** (the default) so every project gets it. This brings all skills and both hooks; nothing else is needed for them to work.

**Updating:** `/plugin marketplace update kahnclaude`, or turn on auto-update for the `kahnclaude` marketplace in `/plugin`. Every commit to `main` is a new version.

### 2. Install the global rules (once per machine)

```
/kahnclaude:setup user
```

A plugin cannot ship permissions, a status line or instruction files, so this skill writes them into `~/.claude/` for you. It shows what you already have, lets you pick each part, backs up `settings.json` first and only adds what is missing:

| Part                  | Written to                                      | What it does                                                                                  |
| --------------------- | ----------------------------------------------- | --------------------------------------------------------------------------------------------- |
| **Permissions**       | `~/.claude/settings.json` `permissions.deny`    | Blocks reading or editing secrets (`.env`, keys, credentials, cloud configs) in every mode, see [Permissions](#permissions) |
| **Status line**       | `~/.claude/statusline.py` + `statusLine`        | `cwd \| branch \| model \| ctx% \| $cost \| rate-limit %`                                       |
| **Auto mode context** | `~/.claude/settings.json` `autoMode`            | Describes a solo developer machine to the auto mode classifier; asks for your GitHub owner and workspace folder |
| **Global rules**      | `~/.claude/CLAUDE.md`                           | Cross-project rules (security, coding standards), appended section by section, never overwriting yours |

Run it again any time: it is idempotent.

### 3. Set up a project (optional)

```
/kahnclaude:init           # generate or enhance AGENTS.md + the one-line CLAUDE.md shim
/kahnclaude:setup project  # permissions for teammates, .gitignore entries, optionally share the plugin
/kahnclaude:document       # build docs/ARCHITECTURE.md so the agent knows the codebase
```

`setup project` can also add the KahnClaude marketplace to the project's `.claude/settings.json`, so teammates are offered the plugin when they open the repo. New projects: `/kahnclaude:new-project <astro|nextjs|fastapi> <path>` does all of this after scaffolding.

### Coming from a copy-based install

If a project was set up with the old `/kc-install` (it has `.agents/.kahnclaude` or `.claude/.kahnclaude`), install the plugin, then run `/kahnclaude:setup user` once and `/kahnclaude:setup project` in each such project. They detect the old install and remove the copied skills, agents, hooks and their settings wiring, asking before deleting anything you modified. To keep a modification, send it upstream first with `/kahnclaude:contribute`.

---

## Other Harnesses

Skills only: hooks and `setup user` are Claude Code features.

| Harness              | Install                                                                                     | Updates            |
| -------------------- | ------------------------------------------------------------------------------------------- | ------------------ |
| **Codex**            | `codex plugin marketplace add Kahncode/kahnclaude` then `codex plugin add kahnclaude@kahnclaude` | at startup         |
| **Copilot CLI**      | `copilot plugin marketplace add Kahncode/kahnclaude` then `copilot plugin install kahnclaude@kahnclaude` | with the marketplace |
| **OpenCode, pi, ...** | `npx skills add Kahncode/kahnclaude` copies the skills into a project ([skills.sh](https://skills.sh)) | manual: copies |

Codex and Copilot read `.claude-plugin/` when there is no manifest of their own.

---

## Skills

Invoked as `/kahnclaude:<name>`; when no other skill has the same name, `/<name>` works too.

### Workflow

| Skill               | What It Does                                                                                   |
| ------------------- | ---------------------------------------------------------------------------------------------- |
| `commit`            | Conventional commit of staged changes; re-stages pre-commit auto-fixes once                    |
| `pr`                | PR title and description from the branch diff, push, `gh pr create`                            |
| `worktree`          | Create a git worktree + branch for isolated task work                                          |
| `review`            | Review the current diff: security, correctness, error handling, performance (isolated context) |
| `test`              | Generate tests: explicit assertions, happy path, error and edge cases, project's framework     |
| `refactor`          | Refactor a file against the project's AGENTS.md rules                                          |
| `security-check`    | Scan for exposed secrets, missing .gitignore entries, unsafe patterns                          |
| `progress`          | File counts, test status, recent git activity, next actions                                    |

### Issue trackers

| Skill               | What It Does                                                                     |
| ------------------- | -------------------------------------------------------------------------------- |
| `github-issue`      | Implement a GitHub issue via `gh`: assign, branch, plan, code, test, PR          |
| `linear`            | Implement a Linear issue: In Progress, branch, plan, code, test, PR              |
| `jira`              | Implement a Jira issue: In Progress, branch, plan, code, test, PR                |
| `github-issue-plan` | Brainstorm and create or update GitHub issues (planning only)                    |
| `linear-plan`       | Brainstorm and create or update Linear issues (planning only)                    |
| `jira-plan`         | Brainstorm and create or update Jira issues (planning only)                      |

### Knowledge

| Skill      | What It Does                                                                                   |
| ---------- | ---------------------------------------------------------------------------------------------- |
| `document` | No args: `docs/ARCHITECTURE.md` index; with args: subsystem deep-dive (isolated context)       |
| `learn`    | Update docs from a git SHA, SHA range, a plain-text fact, or auto-detected changes             |
| `explain`  | Explain code: overview, components, control flow, dependencies, gotchas                        |
| `answer`   | Research a question: codebase, Context7 docs, web, or a given URL                              |

### Project and plugin management

| Skill         | What It Does                                                                                            |
| ------------- | ------------------------------------------------------------------------------------------------------- |
| `setup`       | `user`: permissions, status line, auto mode context, global CLAUDE.md. `project`: permissions, .gitignore, plugin sharing. Removes old copy-based installs |
| `init`        | Detect the stack and generate or enhance `AGENTS.md` (+ one-line `CLAUDE.md` shim)                      |
| `new-project` | Create a project from a stack template (astro, nextjs, fastapi): init CLI, template overlay, interview, setup, AGENTS.md |
| `create-skill` | Create a skill, agent or hook in the project, or in KahnClaude when run from its repository            |
| `fix-skill`   | Debug a misbehaving skill or agent from the session, audit and fix it                                    |
| `contribute`  | PRs against this repository from any project: one change, or a scan of the project for improved copies and skills worth sharing (harvest) |

---

## No Agents

The plugin ships skills and hooks only, so every skill works the same in Claude Code, Codex and Copilot. Skills that benefit from a clean context (`review`, `document`) set `context: fork`: Claude Code runs them in an isolated subagent and returns only the result; other harnesses run them inline.

---

## Hooks and Permissions

Safety comes from `permissions` deny rules, auto mode and the sandbox. Linting, formatting, secret scanning and branch policy belong to each project's own git hooks and CI.

| Hook                       | Event        | Behavior                                                                                                                              |
| -------------------------- | ------------ | ------------------------------------------------------------------------------------------------------------------------------------- |
| `block-write-outside-repo` | PreToolUse   | Asks before Edit/Write/NotebookEdit outside the project, `~/.claude/`, the temp dir or `permissions.additionalDirectories`, or into `.git/` |
| `notify`                   | Notification | Desktop notification when Claude needs attention (Windows toast, macOS, Linux, WSL, bell fallback)                                     |

`block-write-outside-repo` only sees the file tools: Bash redirections and `cp`/`mv` bypass it (the sandbox covers those). Directories added with `--add-dir` or `/add-dir` are invisible to hooks, so writes there still ask; put permanent ones in `permissions.additionalDirectories`.

### Permissions

Plugins cannot ship permissions, so `setup` merges them into settings:

- **`deny`** (holds in every mode, including auto and `bypassPermissions`):
  - Read: `.env` variants (`.env.example` stays readable; Write stays allowed so setup can create `.env`)
  - Read and Edit: `secrets/` and `.secrets/` folders, `*credential*`, `service-account*.json`, `.npmrc`, `.pypirc`, `.pgpass`, `.my.cnf`, `.git-credentials`, `.netrc`, `*.pem`, `*.key`, `*.p12`, `*.pfx`, `*.jks`, `*.keystore`, SSH private keys, `~/.ssh/`, `~/.aws/`, `~/.azure/`, `~/.config/gcloud/`, `~/.docker/config.json`
  - Bash: `rm -rf` on `/`, `~` or `$HOME`, as a backstop for `bypassPermissions`
- **`allow`**: only routine writes (`git add`, `git commit`, `git tag`, `mkdir`) and Context7. Read-only commands never prompt anyway.
- **No `ask` rules**: they force a prompt in every mode, including auto.
- **No filesystem MCP**: MCP tools are not covered by `Read`/`Edit` deny rules; use `--add-dir` or `additionalDirectories`.

Read deny rules also apply to Bash commands Claude Code can analyze (`cat`, `head`, `sed`, redirections), not to `grep -r` over a folder or scripts that open files themselves. For OS-level enforcement, enable the sandbox (`/sandbox`); it merges these deny rules into its filesystem policy.


---

## Templates and Stack Guides

- **`AGENTS.md` template** (`skills/init/assets/AGENTS.md`): every section carries `<!-- GUIDE -->` comments; `init` fills it from detection and a short interview and keeps it under 300 lines.
- **Stack guides** (`skills/init/tech-stacks/`): Unreal, Astro, Next.js, FastAPI. Detection rules and guided questions for `init`; the `## Create Project` section drives `new-project` (init command, template repo, post-init steps).
- **Global instructions** (`skills/setup/assets/CLAUDE.md`): merged section by section into `~/.claude/CLAUDE.md`.

---

## MCP Servers

Add them globally with `claude mcp add --scope user ...` or per project with `claude mcp add ...`.

| MCP          | What It Adds                                                       | Install                                                                                                                                       |
| ------------ | ------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------- |
| **Context7** | Version-specific library docs pulled at query time. Free tier is rate-limited; add an API key header (never committed) for heavy use | `claude mcp add --scope user --transport http context7 https://mcp.context7.com/mcp` |
| **GitHub**   | Issues, PRs and code from any repo                                 | `claude mcp add-json github '{"type":"http","url":"https://api.githubcopilot.com/mcp","headers":{"Authorization":"Bearer YOUR_GITHUB_PAT"}}'` |

Per project type: Playwright, Figma, Notion, Linear or Jira for web; Unreal Engine and Perforce MCPs for game dev; a PostgreSQL or SQLite MCP for data; Docker and cloud MCPs for DevOps. Catalogs: https://code.claude.com/docs/en/mcp, https://mcpservers.org/.

## Other Plugins

| Plugin         | What It Adds                                                                | Install                                                                                   |
| -------------- | --------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| **impeccable** | Frontend design: critique, audit, polish and harden web UI                  | `/plugin marketplace add pbakaus/impeccable` then `/plugin install impeccable@impeccable` |

---

## Key Concepts

- **Enforcement layers**, strongest first: `.gitignore`, then permissions and hooks (guaranteed to run), then `AGENTS.md` rules (suggestions the model can drop under context pressure).
- **One task, one chat.** `/clear` between unrelated tasks.
- **Plan first, code second** for anything non-trivial.
- **AGENTS.md is team memory.** When the agent makes a mistake, add a rule; it is in git, so everyone benefits.
- **Hooks are Python**, stdlib only: cross-platform, no shell quoting issues.

---

## Repository Layout

```
kahnclaude/
├── .claude-plugin/
│   ├── plugin.json        - Plugin manifest (lists shipped skills)
│   └── marketplace.json   - Makes this repo its own marketplace
├── skills/                - Shipped skills (Agent Skills format, bundled assets inside each)
├── hooks/                 - Shipped hooks + hooks.json (Claude Code)
├── .claude/
│   ├── settings.json      - This repo's own permissions
│   └── skills/            - Framework-only kc- skills (kc-import), never shipped
├── AGENTS.md              - Rules for agents working on this repo
└── CONTRIBUTING.md
```

## Contributing

From any project: `/kahnclaude:contribute` sends one change, or with no argument scans the project and offers everything worth upstreaming, as pull requests. In this repository, see [CONTRIBUTING.md](CONTRIBUTING.md); `/kc-import` (framework-only) pulls components from other repositories.
