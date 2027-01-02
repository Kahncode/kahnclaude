---
name: init
description: Auto-generate or enhance AGENTS.md (plus a one-line CLAUDE.md shim) by detecting tech stack and asking guided questions
---

# Init

Auto-detect your project's tech stack and generate a complete, annotated `AGENTS.md`, the harness-neutral instruction
file read by Codex, OpenCode, pi and Claude Code. A one-line `CLAUDE.md` containing `@AGENTS.md` is written alongside so
Claude Code loads it regardless of version.

**Usage:** `init [<project-path>] [description]`

If no path is given, the current directory is the target. Other skills (`setup-claude-project`, `new-project`) pass the
target path, and `new-project` also passes the project description.

**Mode is determined automatically:**

- Target has no `AGENTS.md` → generate new file
- Target has existing `AGENTS.md` → ask whether to enhance it with missing sections
- Target has only a `CLAUDE.md` with real content → `git mv CLAUDE.md AGENTS.md` first, then enhance

---

## How It Works

### Phase 1: Tech Stack Detection

Scan the **target project root** for manifest files. Check in this priority order:

1. `.uproject` → **Unreal Engine**
2. `astro.config.*` or `package.json` with `astro` → **Astro** (guide: `astro.md`)
3. `next.config.*` or `package.json` with `next` → **Next.js** (guide: `nextjs.md`)
4. `package.json` → **Node.js** (inspect `dependencies` for react/express/etc.)
5. `pyproject.toml` or `setup.py` → **Python** (inspect for django/fastapi/flask; `fastapi` → guide `fastapi.md`)
6. `Cargo.toml` → **Rust**
7. `*.csproj` or `*.sln` → **C#/.NET**
8. `go.mod` → **Go**
9. `CMakeLists.txt` → **C++**
10. `Gemfile` → **Ruby**
11. `pom.xml` or `build.gradle` → **Java**
12. None found → **Unknown** (use generic questions)

If multiple primary stacks are detected (e.g., Unreal + Python tooling), ask the user which is primary.

### Phase 2: Load Guide & Discover Stack Details

**With a guide (e.g., Unreal):**

- Read `tech-stacks/<tech-stack>.md` from this skill's folder
- Use its guided questions tailored to this type of projects

**Without a guide (other stacks):**

- Use code discovery: scan source files, `README.md`, `package.json`, `.toml` files, etc. to infer:
  - Language and version (e.g., Python 3.11, Node 20)
  - Key frameworks and libraries (e.g., Express, FastAPI, React)
  - Database and infrastructure choices (infer from imports, config files, or comments)
- Delegate to `/explore` agent (or equivalent code-scanning capability) to quickly analyze the codebase
- Ask the user clarifying questions about aspects the code analysis couldn't determine unambiguously
- Build a tech-stack summary from discovered + user-supplied information

### Phase 3: Ask Questions

Present questions one by one. All questions are optional — user can skip any.

**Resolve from the files first:** for each question with an `Auto-detection` rule in the guide, apply it to the target
(config, manifests, lockfiles, `.nvmrc`, `engines`, scripts). A detected answer is final: do not ask it, and never ask a
question whose answer would contradict what the files already ship. Print a short "Resolved from files" list (question:
value). If a description was passed in, do not ask for one. Ask only what is still open.

Auto-detect project name from: `package.json` name field, `.uproject` DisplayName, git remote `origin` URL, or folder
name. Offer the detected value and let the user confirm or override.

### Phase 4: Instantiate Template

Read `assets/AGENTS.md` from this skill's folder. Replace placeholders with answers and auto-detected values.

AGENTS.md records what the stack is, not why. When an answer comes with a reason that is hard to reverse, surprising
without context and a real trade-off (database, auth provider, engine version, source control), call the Skill tool
with `adr` for it after writing AGENTS.md. Other reasons are left out.

**Size constraint:** AGENTS.md should ideally be **under 200 lines**. Keep it strictly **under 300 lines**. If the
generated file exceeds 300 lines:

- Extract long sections into `docs/guides/`
- Reference them from AGENTS.md with links (e.g., "See [docs/guides/tech-stack.md](docs/guides/tech-stack.md)")
- The goal is a concise, scannable AGENTS.md that points to detailed docs for reference

**Non-negotiable:** The generated file must include in Project Overview:

```markdown
**Documentation:** [See docs/README.md](docs/README.md): the spec, what is built (kept by the `document` and `learn` skills) and the guides.
```

If this line is absent after substitution, insert it after the `## Project Overview` heading.

### Phase 5: Write

**New file:** Write instantiated content to `<target>/AGENTS.md`. Report: "Generated AGENTS.md: N sections."

**Enhance existing:**

1. Parse existing `AGENTS.md` for `## Heading` sections and compare against the template's `##` headings. A template
   section is missing unless a heading with the same purpose exists (e.g. "Build & Test" for Development Commands). Do
   NOT treat a section as covered because its content appears inside another section (e.g. a folder list under "Where
   things are" does not cover Project Structure). Never drop a missing section from the list on your own judgment.
2. Offer EVERY missing section to the user, in batches that fit the question tool (multi-select, max 4 options per
   question; use several questions or plain text if more). For a section whose content overlaps existing text, still
   offer it and note the overlap in its description; the user decides.
3. Generate the content of each accepted section from code discovery (Phase 2) and the stack guide, never leave template
   placeholders. Project Structure is an ASCII tree of real folders; Key Patterns come from the codebase and existing
   rules.
4. Insert accepted sections at the position given by the template's `ORDER` comment (orientation first, ALWAYS DO /
   NEVER DO last), not at the end. When an accepted section supersedes an existing one (e.g. Project Structure vs "Where
   things are"), tell the user and offer to merge them so no two sections compete; move facts, never drop them.
   Otherwise never edit or remove existing content. Report: "Enhanced AGENTS.md: added N sections", and list the
   sections offered but skipped.
5. **Ordering suggestion.** Compare the order of existing sections with the template's `ORDER` comment. If they differ
   (e.g. rules before structure, ALWAYS DO / NEVER DO outside Critical Rules, diagnostics not last), suggest the
   template order and show the proposed sequence as a list. Reorder only if the user accepts; moving sections changes
   layout, never content.
6. **Formatting upgrade.** Readability matters as much as content. Apply the `FORMATTING` rules at the top of
   `assets/AGENTS.md` to the new sections, then check the existing ones: unaligned table pipes, trees without `├── └──`
   connectors or with ragged descriptions, long run-on bullets, unfenced commands. If any fall short, show a short
   before/after of the worst offender and ask: "Reformat N sections to match? (content unchanged)". On yes, change
   layout only (alignment, connectors, bullet splitting, code fences); never reword, add or drop facts. Report which
   sections were reformatted.

**Shim:** if `<target>/CLAUDE.md` does not exist, write it with the single line `@AGENTS.md` (copy `assets/CLAUDE.md`).
If it exists with other content, do not touch it; tell the user to merge it into AGENTS.md.

### Phase 6: Curate

Call the Skill tool with `curate-docs` on the target. It proposes where existing docs and instruction files belong and
changes nothing without approval. In an empty project it only adds `docs/README.md`.

---

## Generic Questions (Non-Unreal Stacks)

1. **Project Name** — auto-detected; confirm or override
2. **Description** — "Describe the project in one sentence"
3. **Tech Stack Summary** — "Summarize your stack (language, framework, database, etc.)"
4. **Key Architectural Patterns** — "MVC? Event-driven? Monolith? Microservices?"
5. **Critical Coding Rules** — "Any rules the coding agent must follow? (optional)"
6. **Service Ports** — "List local dev services and ports (optional)"

---

## File Paths

All source files are read from this skill's folder, never copied to the target project:

- `assets/AGENTS.md` — master template
- `assets/CLAUDE.md` — one-line shim template
- `tech-stacks/unreal.md`, `astro.md`, `nextjs.md`, `fastapi.md` — stack Q&A guides
- `tech-stacks/<stack>.md` — future guides (load if file exists)

Output is written to `<target>/AGENTS.md` and `<target>/CLAUDE.md`.

---

## Notes

- Skip any question by leaving the answer empty
- If manifest parsing fails, fall back to generic questions
- Existing sections are never overwritten in enhance mode — only new sections are appended
- Verify no secrets in generated output before writing
