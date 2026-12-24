---
name: plan
description: Take an idea to GitHub issues. Grill the design, mock up UI, agree the task breakdown, push the spec, then file the issues with fact labels, sub-issues and blockers. With no argument, survey the backlog and choose what to plan.
argument-hint: "[idea, problem or issue number]"
disable-model-invocation: true
---

# Plan

From an idea to issues an agent can run. Read [references/issues.md](references/issues.md) before step 1: it holds
how tasks are labeled, written, sized, linked and created. Requires `gh`, authenticated.

**Input:** the user's argument: an idea, or an issue number to plan from. With none, follow
[references/backlog.md](references/backlog.md) to choose one, then continue here.

## 1. Set up

- Labels: `gh label list --limit 200`. Show the missing ones from `references/issues.md` and create them once the user
  agrees.
- `git fetch origin`, then `git worktree add --detach .claude/worktrees/plan-<topic> origin/<default branch>`. Every
  docs edit of the session goes there, never in the checkout you started in.

Done when: the labels exist and the worktree is at the latest default branch.

## 2. Grill

Call the Skill tool with `grill`, reading and writing `docs/` in the worktree. Its "Stop here" hands back to this
skill: continue with step 3 instead of telling the user to run `plan`.

UI work is decided on an HTML mockup, following the design rules in `docs/design/`. Where the project says how it
mocks up (`AGENTS.md`, `docs/design/`, a master mockup), follow that. With no such rule, use a throwaway mockup in
`docs/spec/mockups/<name>/index.html`, self-contained, showing before and after, and suggest a master mockup once: one
page that draws every screen in every state, which each UI change updates, so the whole app can be reviewed at any
time. Mark what the user approves with `data-approved="<what>"`.

Done when: the user says the design is agreed and `docs/` in the worktree says all of it.

## 3. Break down

Propose the tasks in the conversation before creating any: title, `type:*`, `complexity:*`, optional `priority:*`,
what it builds, what to read first and what blocks it. Size and split by `references/issues.md`. Show the longest
chain. When a `high` or `urgent` task waits on lower ones, offer to raise those too.

List every step only a person can take as its own human task (`references/issues.md`), with what it blocks or what
blocks it, or say there is none. No other task's text may ask a person to do something.

Offer to do trivial work now instead of filing it. Ask before making any parent issue.

Done when: the user confirmed the list, the human tasks, the dependencies and any parent.

## 4. Push the docs

In the worktree: commit (`docs(spec): ...`), `git fetch origin`, `git rebase origin/<default branch>`,
`git push origin HEAD:<default branch>`; on a rejected push, fetch, rebase and push again. Never force-push. When the
branch is protected, push a `docs/<topic>` branch, open a PR and wait until the user merges it.

Done when: the default branch holds the docs. No issue is created before this.

## 5. Create the issues

Write each body to a temporary file and create the issues by `references/issues.md`: issues, sub-issues, blocked-by
links, statuses, then the input issue (edited or closed as agreed in step 3, unless a run has started on it: then leave
it and tell the user). Create every issue `fact:planned`, the parent first,
add every link, and only then flip the approved children to `fact:ready`: a child created ready can start before its
parent or blockers exist to hold it.

Done when: every confirmed task exists with its labels and links, and every "Read first" path is on the default branch.

## 6. Clean up

Remove the worktree and temporary files without asking, unless the worktree holds work that is not pushed.

Report: the docs commit, then each issue with its number, title, URL, labels and blockers, the human tasks apart with
when each is due.
