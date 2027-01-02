---
name: fix-skill
description: Debug a misbehaving agent or skill by analyzing the current session, then audit and fix the component file.
argument-hint: "[agent name, skill name, or path — leave blank to diagnose from session]"
allowed-tools: Read, Edit, Glob, Grep
---

# Fix Agent / Skill

## Target

$ARGUMENTS

**Resolve the target:**

- Agent name → find `.claude/agents/**/<name>.md`, then `~/.claude/agents/`
- Skill name → find `.claude/skills/<name>/SKILL.md` or `.agents/skills/<name>/SKILL.md`, then `~/.claude/skills/`
- `kahnclaude:<name>` → a KahnClaude plugin component (see below)
- Path → use directly
- Empty → diagnose from session (see Phase 0)

**KahnClaude plugin components** (`kahnclaude:<name>`, or a path under `~/.claude/plugins/`) are read-only here: the
installed copy is replaced on every plugin update. Run Phases 0–2 against it, then:

- If the current repository is the KahnClaude repository (`.claude-plugin/plugin.json` has `"name": "kahnclaude"`),
  apply the fix to `skills/<name>/` in it.
- Otherwise do not edit it: tell the user to run `/kahnclaude:contribute` with this report; it opens a pull request
  against KahnClaude. For a fix only this project needs, offer a project-level copy instead: copy the skill to
  `.claude/skills/<name>/` (`.agents/skills/<name>/` outside Claude Code) and fix the copy. It is invoked as `/<name>`,
  next to the unchanged `/kahnclaude:<name>`; `/kahnclaude:contribute` can later send the fix back to KahnClaude.

## Phase 0: Session Diagnosis (no target given)

Look at the current conversation to understand what went wrong:

1. What was the agent or skill supposed to do?
2. What did it actually do instead?
3. Which instruction was missing, wrong, or ambiguous?
4. Which component file is responsible?

Identify the file. If ambiguous, ask: "Which agent or skill misbehaved?"

## Phase 1: Audit

Read the file and check against KahnClaude conventions.

**Agent checklist:**

- [ ] `name` field — lowercase-with-hyphens
- [ ] `description` ≤ 400 chars, includes "Use when..." trigger
- [ ] `model: inherit` present
- [ ] No `scope` field
- [ ] Instructions are clear and actionable

**Skill checklist:**

- [ ] `name` matches directory name, lowercase-with-hyphens
- [ ] `description` ≤ 400 chars, describes what + when
- [ ] `disable-model-invocation: true` if it has side effects
- [ ] `allowed-tools` set if specific tools are needed
- [ ] File ≤ 500 lines
- [ ] Instructions are clear and actionable

## Phase 2: Report

```
Component: [name]  ([agent|skill])
Path: [path]

Session Issue:
- [What went wrong and why]
  Fix: [instruction change needed]

Convention Issues:
- [issue] → Fix: [change]
```

## Phase 3: Apply Fixes

Ask:

```
Found [N] issues. How to proceed?
1. Fix all automatically
2. Review each fix
3. Show diff only
4. Cancel
```

Apply with Edit. Read back changed sections to verify.

## Phase 4: Confirm

After fixes, summarize what was changed and ask the user if they want to commit.
DO NOT COMMIT without user confirmation.

> Fixed [N] issues:
>
> - [issue 1]
> - [issue 2]
>
> Commit these changes? (Provide the command, do NOT commit automatically)
>
> ```
> git add [file] && git commit -m "fix: [name] — [summary]"
> ```
