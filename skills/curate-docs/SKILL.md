---
name: curate-docs
description: Curate a repository's docs, AGENTS.md and other markdown written for agents into the standard layout (spec, as-built, adr, guides, research, mockups), fixing stale, duplicated or misplaced content without losing any. Use to tidy or restructure project documentation, or when initialising a project.
argument-hint: "[path or area] [--report]"
---

# Curate docs

Bring a repository's documentation to the conventions in [references/layout.md](references/layout.md). Read it first.
This moves and rewrites documents only: never code, configuration or behaviour.

**Target:** the user's argument (a path or an area), else the whole repository. With `--report`, stop after step 3.

## 1. Inventory

List the markdown that guides people or agents: `AGENTS.md`, `CLAUDE.md` and `README.md` at any depth, other agent
instruction files (`.cursorrules`, `.github/copilot-instructions.md`, `GEMINI.md`) and everything in `docs/`. Leave out
vendored and generated files, skills, agents and prompts. For each, note what it holds, who reads it, and every path
that points at it from code, configuration, CI or other docs (`git grep`).

Done when: every file is listed with its content and its inbound references.

## 2. Check

- **Place**: which folder of the layout each part belongs to. One file may hold several. A decisions log, or a
  decisions table in `AGENTS.md`, is split per entry: those meeting the ADR bar become ADRs (call the Skill tool with
  `adr` for each, dated by its original decision), the rest become reasons beside what they explain or are
  dropped.
- **Truth**: compare claims about current behaviour, paths and commands with the code. The code wins for `as-built/`.
  A difference between spec and code is not an error: the spec is the target.
- **Duplication and contradiction**: two places saying the same or opposite things.
- **Length**: every Markdown file over 36,000 characters or with lines over 120, and every file that pads, repeats
  itself or narrates what the code shows. Cut first, split only what is still too long.
- **AGENTS.md**: a part stays only if an agent needs it in most sessions and cannot see it from the code. Move the rest
  to `docs/` (behaviour to `spec/`, how it works to `as-built/`, procedures to `guides/`) and leave a one-line pointer
  saying when to read it. Flag wrong or repeated rules, and hard rules an agent only finds by opening another file.
- **README.md**: judge it as a person arriving for the first time, by the README rules in the layout.

Done when: every finding names its file and the evidence.

## 3. Propose

Show a table of moves, merges, splits, rewrites and deletions: from, to, why. List separately the contradictions only
the user can settle, and the references that will need updating. Ask before changing anything. A path that CI, a script
or a tool reads stays unless the user approves updating that reader too.

Done when: the user approved what to do.

## 4. Apply

On a branch, never the default branch. Move with `git mv` so history follows, and commit moves before rewrites. Move
facts, never drop them: delete only what is duplicated, obsolete against the code, or approved. Update every reference.

## 5. Verify

Every relative link and referenced path resolves (check them with a script), every heading removed has a new home or an
approved reason, each file is within 36,000 characters and 120 a line, and each doc is reachable from `AGENTS.md`.
Report what moved, what was deleted and why, and what is still unsettled. Do not push.
