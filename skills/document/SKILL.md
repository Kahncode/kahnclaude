---
name: document
description: Build or update project documentation. No args: high-level ARCHITECTURE.md index only. With args: deep-dive into the named subsystem and link it from ARCHITECTURE.md. `update: <plan>` applies a targeted update planned by the learn skill.
argument-hint: [subsystem or topic]
context: fork
---

# Document

Build or update project documentation for the current codebase, following `references/documenter.md` (read it first; it defines structure, diagrams, Decisions and README rules).

**Target:** $ARGUMENTS

## Behavior

### No arguments — High-Level Pass

Do the **High-Level Pass** from `references/documenter.md`:

> High-level pass only. Write or update `docs/ARCHITECTURE.md` as the system index: system overview diagram, component map with one-line responsibilities, technology choices and rationale, and links to any existing subsystem docs. Also update `README.md` (human-facing overview, setup, usage, component list) so it matches the code. Do not create subsystem files. Do not recurse.

### `update: <plan>` — Targeted Update

Sent by the `learn` skill after the user confirmed the plan. Apply exactly the planned changes:

- Update only the listed docs; do not rewrite unrelated sections.
- Append a Decisions entry for non-trivial changes, facts or tech choices, with the SHA(s) when given.
- Review `README.md` for staleness; keep it concise and link to `docs/` rather than duplicating.
- Respect the 300-line limit and the "Auto-Memory Is Not Enough" rule.

### With other arguments — Deep-Dive Pass

Do the **Deep-Dive Pass** from `references/documenter.md`:

> Deep-dive into the `$ARGUMENTS` subsystem. Write `docs/<subsystem>.md` covering key concepts, entry points, data flow, Does/Does NOT table, and key file references. Generate Mermaid diagrams appropriate to what exists in the code — no speculation. Then update `docs/ARCHITECTURE.md` to link to the new or updated subsystem file. Also check `README.md` and update it if the subsystem affects what a human reader sees (features, commands, components, structure).

Read the code and decide which diagram types apply. No magic keywords are needed.

End with a short report: files created or updated, and whether `README.md` needed changes.
