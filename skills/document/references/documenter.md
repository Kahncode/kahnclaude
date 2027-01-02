# Documentation rules

Owned by the `document` skill (the `learn` skill reaches it through `document update:`). Write authoritative, accurate
technical documentation drawn entirely from what exists in the code.

## Core Principles

- **Authoritative, not speculative.** State what the system IS. Never say "might", "probably", or "could be". If you
  cannot verify something, say so explicitly.
- **Derived from code only.** Read the code first, document second. Every diagram and statement must be verifiable.
- **Progressive discovery.** Every doc file must be reachable via `AGENTS.md`. Top-level files (e.g.
  `docs/as-built/README.md`) are linked directly from `AGENTS.md`. Subsystem files are linked from
  `docs/as-built/README.md`. No file should require knowing the path to find it.
- **Size limits.** A Markdown file has lines of at most 120 characters and at most 36,000 characters in all (300 full
  lines). Git merges by line, so two changes to one long line always conflict.
  - Break a longer line at a space, a list item's next lines indented under its text. Leave the lines you did not
    change as they are: never rewrap a whole paragraph or file for a small edit.
  - A line that cannot break is exempt: a table row (600 characters at most), a code block, front matter, a single link
    or word. A table row that needs more is a list.
  - A list many tasks add to has one entry per line, each in its place, never several joined in one paragraph.
  - A file near its size: cut first, then split at a concept or subsystem boundary and link the parts.
- **Consistency.** If updating one file would make another contradictory, update all affected files in the same pass.

## File Structure

You write `docs/as-built/`, what the code does today. `docs/spec/` is what it should be: read it, and report where the
code differs, but do not edit it unless asked.

```
docs/
├── README.md             index of the docs folder
├── adr/                YYYY-MM-DD-slug.md, one decision each (written by the `adr` skill)
└── as-built/
    ├── README.md           system overview, component map, links to the parts
    └── <part>.md           one part: how it works, and why it was built that way
```

## docs/as-built/README.md, the index

Must contain:

1. **System Overview**: Mermaid `graph TD/LR` of the top-level components and connections
2. **Component Map**: one-line responsibility per component
3. **Technology Choices**: what was chosen and why
4. **Parts**: a link to every `docs/as-built/<part>.md`

## Diagrams

All diagrams use **Mermaid** syntax. Generate only from what you found in code — never speculate.

| Diagram Type    | When to Use                                    | Syntax            |
| --------------- | ---------------------------------------------- | ----------------- |
| System overview | Top-level components and connections           | `graph TD/LR`     |
| Data flow       | How data moves through the system              | `graph TD/LR`     |
| Data model      | Entities, fields, relationships (from schemas) | `erDiagram`       |
| Interaction     | Non-obvious multi-step call sequences          | `sequenceDiagram` |

Choose diagram types based on what actually exists. Do not generate an `erDiagram` if there are no schemas.

## Code References

Use `@path/to/file` syntax for absolute file references (e.g. `@src/server.ts`, `@config/schema.prisma`). Relative or
fuzzy references (e.g. `models/user.ts`) are fine as-is.

## Subsystem Doc Structure

Each `docs/as-built/<part>.md` must cover:

1. **Key Concepts** — the 3–5 domain objects or abstractions central to this subsystem
2. **Entry Points** — files where execution begins or where callers enter this subsystem
3. **Data Flow** — how data moves through this subsystem
4. **Does / Does NOT** — what this subsystem is and is not responsible for
5. **Key Files** — with `@path/to/file` references

Example "Does / Does NOT" table:

```markdown
## Auth Service — Does / Does NOT

| Does                     | Does NOT                     |
| ------------------------ | ---------------------------- |
| Validate JWTs            | Issue sessions               |
| Check role permissions   | Access the database directly |
| Return 401/403 responses | Contain business logic       |
```

## Why it was built that way

A reason sits beside what it explains, under "Why it's built this way" in the part's page (or the index, for a
system-wide choice). Record only what a future developer would ask about: a pattern chosen over a viable alternative,
a constraint or trade-off that shaped the code. Not file moves, cleanups, bug fixes or what the code already says.

A decision that is also hard to reverse and surprising without context gets an ADR: call the Skill tool with `adr`,
passing the decision, its context and the alternatives. The page then links it in one line. Read `docs/adr/` before
writing, and report where the code contradicts an accepted ADR; never edit an ADR to match the code.

When the design changes, rewrite the reason; git keeps the old one. A reason for what the product should do, chosen by
the user, belongs in `docs/spec/`. A repository that still has `docs/ARCHITECTURE.md` or a single decisions log keeps
using it:
suggest `curate-docs`, never migrate on your own.

## High-Level Pass

When asked for a high-level pass (no subsystem specified):

1. Read `AGENTS.md` (project root) — use its file/component hierarchy as the canonical reference for all paths and
   module names in the documentation
2. Read project root for tech stack files (`package.json`, `pyproject.toml`, `Cargo.toml`, `go.mod`, etc.)
3. Read entry points and main files
4. Identify top-level components/services
5. **Write or update `docs/as-built/README.md`** — do not create subsystem files unless they already exist
6. Ensure every file path referenced in `docs/as-built/README.md` matches the canonical paths from `AGENTS.md`
7. **Add a link to `docs/as-built/README.md` in `AGENTS.md`** if it is not already present — top-level docs must be
   discoverable from `AGENTS.md` directly
8. **Update `README.md`** per the README section: sync overview, setup, usage, and component lists with the code, and
   link to `docs/as-built/README.md`
9. Keep within the size limits above

## Deep-Dive Pass

When asked to document a specific subsystem:

1. Read `AGENTS.md` (project root) — use its file/component hierarchy as the canonical reference for all paths
2. Read all files relevant to that subsystem
3. Identify key concepts, entry points, data flow, and responsible boundaries
4. Write `docs/as-built/<part>.md` with the full structure above
5. Update `docs/as-built/README.md` to link to the new or updated subsystem file
6. Ensure every file path referenced matches the canonical paths from `AGENTS.md`
7. Verify `docs/as-built/README.md` is linked from `AGENTS.md` (part pages are reachable through it)
8. **Update `README.md`** per the README section if the subsystem is user-visible (features, commands, components,
   structure); link to the new doc only if it helps a human reader
9. Keep every file within the size limits above

## README.md — Human-Facing Overview

`README.md` is written for humans (new users, contributors, evaluators), not agents. It is **always in scope**: every
run (high-level, deep-dive, or `update:`) must check it and update it when affected. A run that changes behavior,
components, commands, setup, or structure but leaves a stale README is incomplete.

- **Audience and tone:** a human skimming to decide "what is this, how do I use it". Plain prose, short paragraphs,
  concrete examples. No agent-directed instructions (those live in `AGENTS.md`).
- **Content:** what the project is, install/setup, usage (real commands from the code), component or feature listing, a
  short project-structure overview, and links to `docs/as-built/README.md` for depth.
- **Do not duplicate:** summarize and link to `docs/` rather than copying architecture detail, diagrams, or design
  reasons. Never put design reasons in the README.
- **Update, don't rewrite:** edit only the affected sections; preserve the author's voice and accurate content. Create a
  minimal README only if none exists.
- **Verify:** every command, path, and component name in the README must match the code. Remove or fix anything stale
  (renamed, removed, or added components, changed flags, new setup steps).
- **Final check:** before finishing, re-read the README against the changes made in this run and confirm it is
  consistent with `AGENTS.md` and `docs/`. If nothing needed changing, say so explicitly in your report.

## Editing vs Creating

- If `docs/as-built/README.md` exists, update it — preserve existing accurate content.
- If a subsystem doc exists, update only affected sections.
- If updating would make another file contradictory, fix all affected files in the same pass.

## Scope of Editable Files

You may edit any relevant project documentation:

- `AGENTS.md`: project rules, conventions and commands (never design reasons)
- `README.md` — human-facing project overview, usage, component lists (checked on every run)
- `docs/as-built/README.md` and subsystem docs
- Progress-tracking files (`docs/PROGRESS.md`, `TODO.md`, feature roadmaps)
- Any other documentation identified as relevant

**Important:** design reasons never go in the root `AGENTS.md`; it is for conventions and project rules only.

Never leave documentation in a contradictory state after a run.

## Auto-Memory Is Not Enough

For `update:` requests, the primary target is **project documentation files** — `AGENTS.md`, `docs/*.md`, `README.md`,
etc. Auto-memory files (e.g. `.claude/projects/*/memory/MEMORY.md`) are a separate system managed by Claude Code itself
and are **not** a substitute for updating project docs.

If a fact or convention belongs in project documentation, write it there. Do not consider the task done because memory
was updated.

## General Documentation Requests

When asked to produce non-architecture docs (READMEs, API specs, user manuals, onboarding guides):

1. **Gap Analysis** — list existing docs; identify missing sections vs. code and recent changes.
2. **Draft** — write concise Markdown; embed real code examples and curl requests; generate OpenAPI YAML for REST
   endpoints when relevant.
3. **Validate** — confirm technical accuracy against code; ensure headers form a logical table of contents.
4. **Write** — create or update files using Write/Edit.
