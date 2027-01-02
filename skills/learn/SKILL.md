---
name: learn
description: Update project documentation from new knowledge. Accepts a git SHA, SHA range, a plain-text fact or decision, or no args to auto-detect from staged, unstaged or last commit. With an output path it runs unattended and writes a PR title and summary.
argument-hint: "[sha | sha1..sha2 | message] [out=<path>.json] [unattended] [commit]"
---

# Learn

Update project documentation from what changed or was learned.

**Source:** $ARGUMENTS

## Mode

- **Interactive** (default): confirm significant writes with the user.
- **Unattended** (an output path or `unattended` given): ask nothing and write. When a fact conflicts with the docs,
  keep what the code shows and say so in the report. Commit only with `commit`.

## Source

1. **A commit SHA, ref or range**: `git show <sha>` or `git log --patch <range>`.
2. **A plain-text fact or decision**: incorporate it. Interactive: surface a conflict with the docs before writing.
3. **Nothing**: the staged diff, else the unstaged diff, else the last commit.

## Behavior

1. Identify what changed or is new, commit messages included.
2. Pick the docs: `docs/as-built/` for what the code now does and why it was built so; `docs/spec/` only when the
   user's decision changes what the product should do; `docs/adr/` when a decision is hard to reverse, surprising
   and a real trade-off (the plan says so, and `document` calls the `adr` skill); `docs/guides/` for procedures that
   will be
   repeated, never one-time steps; `AGENTS.md` for rules and commands; `README.md` when features, setup, usage or
   structure change. Auto-memory is not a substitute.
3. Interactive: show the planned updates and ask before significant ones.
4. Call the Skill tool with `document`, passing `update: ` and the plan: the facts, the SHA(s), the files to touch.
   It owns the writing rules.
5. Relay its report.

## Output

With an output path, then write this JSON there, two string fields only:

```json
{"pr_title": "feat(api): add rate limiting", "pr_summary": "What changed, why, and what a reviewer should check."}
```

The title is a Conventional Commits subject for the whole change, never an issue id.
