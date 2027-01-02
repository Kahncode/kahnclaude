---
name: grill
description: Stress-test an idea, plan or design by questioning the user, grounded in the project's docs and code, recording each decision in docs/ as it is made. Use when the user wants to be grilled, to challenge a design, or to think a feature through before planning it. It ends at agreed decisions, with no tasks, issues or code.
argument-hint: "[idea, problem or design]"
---

# Grill

Question the user until you both hold the same design, and write it down as you go.

**Input:** the user's argument, or the idea under discussion.

## 1. Read before asking

Read what the idea touches: `docs/` (`docs/spec/` is the design and why it was chosen, `docs/as-built/` what the code
does,
`docs/brand/` and `docs/design/` identity and UI rules,
`docs/research/` findings, `docs/adr/` decisions already made), then the code it affects. With no docs, work from the
code, the project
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
- A step only a person can take (an account, a secret, a setting in another service): name it, say what needs it and
  when, and keep it in the final report, so planning files it as a task.
- A choice that contradicts an ADR or a recorded reason: say so before going on ("Contradicts ADR 2026-03-14
  (event-sourced
  orders), worth reopening because ..."). Only the user reopens it.

## 3. Record

Write each decision into `docs/` as soon as it is made, not at the end:

- The design goes in the `docs/spec/<area>.md` it affects, a new one when none fits, with the reason beside it. It
  describes the target.
- A decision that is hard to reverse, surprising without context and a real trade-off also gets an ADR: call the
  Skill tool with `adr`, and link it from the spec page.
- An unsettled question goes under "Still open" in that page.
- A term goes in `docs/spec/glossary.md`.
- Facts you researched that outlive the session go in `docs/research/<topic>.md`.

Create folders only when there is something to write. Do not commit.

## Stop here

The session ends when no question is left and the user confirms the design is agreed. Then report the decisions, the
files written, the steps only a person can take and what is still open. Do not propose tasks, file issues or write
code, even when asked "what next": tell the user to run `/kahnclaude:plan`.
