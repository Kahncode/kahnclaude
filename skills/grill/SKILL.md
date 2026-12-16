---
name: grill
description: Stress-test an idea, plan or design by questioning the user, grounded in the project's docs and code, recording each decision in docs/ as it is made. Use when the user wants to be grilled, to challenge a design, or to think a feature through before planning it. It ends at agreed decisions, with no tasks, issues or code.
argument-hint: "[idea, problem or design]"
---

# Grill

Question the user until you both hold the same design, and write it down as you go.

**Input:** the user's argument, or the idea under discussion.

## 1. Read before asking

Read what the idea touches: `docs/` (`docs/spec/` is the design, `docs/research/` holds findings, the decisions file in
`docs/spec/` records what was settled), then the code it affects. With no docs, work from the code, the project
instructions and what the user says.

Looking up facts is your job: never ask what the docs, the code or a search can answer. Delegate a long lookup to a
subagent and keep asking the questions that do not depend on it.

Done when: your first question is about the design, not about what is already written.

## 2. Question

Decisions form a tree: some can only be asked once others are settled. Each round, ask every question that can be
asked now, numbered, each with your recommended answer worded so "yes" accepts it. Wait for the answers, then ask the
next round. The decisions are the user's.

While asking:

- A term that conflicts with the docs' vocabulary, or is vague or overloaded: name the conflict and propose one term.
- Test ideas against concrete scenarios and edge cases.
- Compare what the user says with the code, and surface contradictions.
- A choice that contradicts a recorded decision: say so before going on.

## 3. Record

Write each decision into `docs/` as soon as it is made, not at the end:

- The design goes in the `docs/spec/` section it affects, a new one when none fits. It describes the target.
- The decision and its reason go in the decisions file of `docs/spec/` (the one there, else `docs/spec/decisions.md`).
  An unsettled question goes there under "Still open".
- A term goes where the spec defines its vocabulary.
- Facts you researched that outlive the session go in `docs/research/<topic>.md`.

Create folders only when there is something to write. Do not commit.

## Stop here

The session ends when no question is left and the user confirms the design is agreed. Then report the decisions, the
files written and what is still open. Do not propose tasks, file issues or write code, even when asked "what next":
tell the user to run `/kahnclaude:plan`.
