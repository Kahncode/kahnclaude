---
name: ui-session
description: Interactive UI iteration in the default checkout. Make each requested change and commit it, with no tests until /land-ui-session.
argument-hint: "[first change, or the area of the UI]"
disable-model-invocation: true
---

# UI session

A fast loop with a person watching the UI live. The dev server hot-reloads from the default checkout, so every edit goes
there. Each request is one change or a batch: make it, commit it, report it. Tests, lint and docs wait for
`/kahnclaude:land-ui-session`.

This skill authorizes commits to the session's local branch after every request, not a push.

## Start

1. The default checkout is the first `worktree` line of `git worktree list --porcelain`. Work there with absolute paths
   and `git -C <checkout>`, even when the session started in another worktree.
2. `git -C <checkout> status --short` and `branch --show-current`: ask about uncommitted changes before touching
   anything. On the default branch, create `feat/ui-<topic>`; on another, ask whether to continue on it.
3. Read the project's design rules (`docs/design/`, or where the project keeps them) once. Every change uses its tokens
   and components, and reuses a
   component before making a new one.
4. Ask the user to confirm the UI is up. Never stop or restart a process you did not start.

Done when: the branch is checked out in the default checkout and the user sees the UI.

## Each request

1. When the feedback is ambiguous (which element, which state, how much), ask, offering your likeliest reading. A clear
   request gets no question. Discuss a larger design choice on a mockup: the project's master mockup when it has one,
   else an HTML mockup showing before and after.
2. Change only what was asked.
3. Commit at once: the changed files by name, one Conventional Commit. A hook failure is fixed, never skipped.
4. Report in one or two lines: what changed, where to look, the short SHA.

No tests, lint, typecheck or build between requests. A dev server error or a console error the user reports is fixed in
the next commit.

The session ends when the user types `/kahnclaude:land-ui-session`.
