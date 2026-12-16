# KahnClaude

> A personal skill pack for coding agents: workflow skills, safety hooks and AGENTS.md templates. Built as a Claude Code plugin first; Codex, Copilot, Gemini CLI and anything supported by skills.sh install the same skills.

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

This installs straight from this GitHub repository: `.claude-plugin/marketplace.json` makes the repo its own one-plugin catalog. It is not listed in any public marketplace.

Install at **user scope** (the default) so every project gets it. This brings all skills and both hooks; nothing else is needed for them to work.

**Updating:** `/plugin marketplace update kahnclaude`, or turn on auto-update for the `kahnclaude` marketplace in `/plugin`. Every commit to `main` is a new version.

### 2. Install the global rules (once per machine)

```
/kahnclaude:setup-claude user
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
/kahnclaude:setup-claude project  # permissions for teammates, .gitignore entries, optionally share the plugin
/kahnclaude:document       # build docs/ARCHITECTURE.md so the agent knows the codebase
```

`setup-claude project` can also add the KahnClaude marketplace to the project's `.claude/settings.json`, so teammates are offered the plugin when they open the repo. New projects: `/kahnclaude:new-project <astro|nextjs|fastapi> <path>` scaffolds the project and runs `init`; run `setup-claude project` afterwards.

### Coming from a copy-based install

If a project was set up with the old `/kc-install` (it has `.agents/.kahnclaude` or `.claude/.kahnclaude`), install the plugin, then run `/kahnclaude:setup-claude user` once and `/kahnclaude:setup-claude project` in each such project. They detect the old install and remove the copied skills, agents, hooks and their settings wiring, asking before deleting anything you modified. To keep a modification, send it upstream first with `/kahnclaude:contribute`.

---

## Other Harnesses

The skills are written to work in any harness that supports [Agent Skills](https://agentskills.io): skills call each other through the Skill tool by bare name, each skill folder is self-contained, and each carries Codex metadata (`agents/openai.yaml`). What stays Claude Code only: the hooks, `setup-claude`, and `context: fork` (other harnesses run `review` and `document` inline).

Install one way per harness; installing both a plugin and skills.sh copies gives every skill twice.

<details>
<summary><strong>Codex</strong></summary>

```bash
codex plugin marketplace add Kahncode/kahnclaude
codex plugin add kahnclaude@kahnclaude
```

Updates itself at startup. Codex reads `.claude-plugin/` because the repo has no Codex manifest of its own.

</details>

<details>
<summary><strong>GitHub Copilot</strong> (CLI and VS Code)</summary>

```bash
copilot plugin marketplace add Kahncode/kahnclaude
copilot plugin install kahnclaude@kahnclaude
```

For updates, add once to `~/.copilot/settings.json`:

```json
{
  "extraKnownMarketplaces": {
    "kahnclaude": { "source": { "source": "github", "repo": "Kahncode/kahnclaude" }, "autoUpdate": true }
  }
}
```

In VS Code, run **Chat: Install Plugin From Source** and enter `https://github.com/Kahncode/kahnclaude`.

</details>

<details>
<summary><strong>Gemini CLI</strong> (manual updates)</summary>

```bash
gemini skills install https://github.com/Kahncode/kahnclaude.git --path skills
```

Re-run to update.

</details>

<details>
<summary><strong>Cursor, OpenCode, pi, Windsurf, any other agent</strong> (manual updates)</summary>

```bash
npx skills@latest add Kahncode/kahnclaude -a <agent>   # omit -a to choose
```

[skills.sh](https://skills.sh) copies editable skill folders into the project. Update with `npx skills@latest update`; re-run `add` to pick up new skills.

</details>

---

## Skills

In Claude Code, invoked as `/kahnclaude:<name>`; when no other skill has the same name, `/<name>` works too. Other harnesses use their own syntax for the same names.

### Workflow

| Skill               | What It Does                                                                                   |
| ------------------- | ---------------------------------------------------------------------------------------------- |
| `commit`            | Conventional commit of staged changes; re-stages pre-commit auto-fixes once                    |
| `pr`                | PR title and description from the branch diff, push, `gh pr create`                            |
| `worktree`          | Create a git worktree + branch for isolated task work                                          |
| `git-cleanup` | Remove done worktrees and branches |
| `land` | Commit, PR, CI, fix and squash-merge |
| `ui-session` | Live UI iteration, one commit per request, finished by `land-ui-session` |
| `land-ui-session` | Tests, docs and full checks for a UI session, then merge |
| `review`            | Review the current diff: security, correctness, error handling, performance (isolated context) |
| `test` | Write or trim tests for a change by the testing rules (isolated context) |
| `testing` | Which tests earn their place, and how to keep them independent and deterministic |
| `refactor`          | Refactor a file against the project's AGENTS.md rules                                          |
| `security-check`    | Scan for exposed secrets, missing .gitignore entries, unsafe patterns                          |
| `security-audit` | Vulnerability review and full audits ([Cloudflare's skill](https://github.com/cloudflare/security-audit-skill), MIT) |
| `progress`          | File counts, test status, recent git activity, next actions                                    |

### Issue trackers

| Skill               | What It Does                                                                     |
| ------------------- | -------------------------------------------------------------------------------- |
| `github-issue`      | Implement a GitHub issue via `gh`: assign, branch, plan, code, test, PR          |
| `linear`            | Implement a Linear issue: In Progress, branch, plan, code, test, PR              |
| `jira`              | Implement a Jira issue: In Progress, branch, plan, code, test, PR                |
| `plan`              | Idea to spec and fact-labeled GitHub issues; no argument surveys the backlog     |
| `grill`             | Stress-test a design and record the decisions in `docs/`                         |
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
| `setup-claude` | Claude Code only. `user`: permissions, status line, auto mode context, global CLAUDE.md. `project`: permissions, .gitignore, plugin sharing. Removes old copy-based installs |
| `init`        | Detect the stack and generate or enhance `AGENTS.md` (+ one-line `CLAUDE.md` shim)                      |
| `new-project` | Create a project from a stack template (astro, nextjs, fastapi): init CLI, template overlay, AGENTS.md, README |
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

Plugins cannot ship permissions, so `setup-claude` merges them into settings:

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
- **Stack guides** (`skills/init/tech-stacks/`): Unreal, Astro, Next.js, FastAPI. Detection rules and guided questions for `init`.
- **Stack templates** (`skills/new-project/references/`): Astro, Next.js, FastAPI. Init command, template repo and post-init steps for `new-project`.
- **Global instructions** (`skills/setup-claude/assets/CLAUDE.md`): merged section by section into `~/.claude/CLAUDE.md`.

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
├── skills/                - Shipped skills (Agent Skills format; assets and agents/openai.yaml inside each)
├── hooks/                 - Shipped hooks + hooks.json (Claude Code)
├── .claude/
│   ├── settings.json      - This repo's own permissions
│   └── skills/            - Framework-only kc- skills (kc-import), never shipped (hidden from skills.sh)
├── AGENTS.md              - Rules for agents working on this repo
└── CONTRIBUTING.md
```

## Contributing

From any project: `/kahnclaude:contribute` sends one change, or with no argument scans the project and offers everything worth upstreaming, as pull requests. In this repository, see [CONTRIBUTING.md](CONTRIBUTING.md); `/kc-import` (framework-only) pulls components from other repositories.
