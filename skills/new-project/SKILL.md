---
name: new-project
description: Create a new project from a stack template (astro, nextjs, fastapi) - init CLI, template overlay, then a tailored AGENTS.md and README
argument-hint: <stack> <target-path> [description]
---

# New project

Create a new project: official init CLI, then the template repo overlay, then project basics, a generated `AGENTS.md`
(its interview is limited to what the template leaves open), and an updated `README.md`. Each phase is its own git
commit so the overlay diffs stay reviewable.

**Usage:** `new-project <stack> <target-path> [description]`

- `<stack>` must match a file in this skill's `references/` folder (currently `astro`, `nextjs`, `fastapi`). If omitted
  or unknown, list the available stacks and ask.
- `<target-path>` is the new project directory. If omitted, ask.
- `[description]` is what the project will contain. If omitted, ask in step 3.

The stack files and the bundled script (`scripts/apply_template.py` in this skill's folder) are read from the plugin,
never copied to the target.

## Steps

1. **Preflight**
   - Run `git --version`. If it fails, abort: "git is required."
   - Resolve `<target>`. If it exists and is non-empty (ignoring `.git/`), stop and ask the user; never overwrite
     without confirmation.
   - If `<target>` is not a git repo, create the directory if needed and run `git init`.

2. **Load the stack file**: read `references/<stack>.md`: init command per package manager, template repo, template ref,
   default package manager, post-init steps. Ask nothing yet.

3. **Run the init command** (skip entirely if the stack file says `Init command: none`; then step 4 is the first
   commit).
   - Use the stack file's default package manager (check `<pm> --version`; if missing, follow the stack file's
     `Package manager detection` bullet or pick the first installed manager it lists; never assume one it does not
     name).
   - Run the stack file's init command for that manager with its literal flags. Always skip install and git. The
     template overwrites the result, so do not tailor flags to preferences.
   - If the init refuses the directory because of `.git/`, run it in a temp sibling directory and move the contents into
     `<target>`.
   - Commit: `chore: initial <stack> scaffold`.

4. **Apply the template repo**:
   ```
   python3 <this-skill-folder>/scripts/apply_template.py <template-repo> <template-ref> <target>
   ```
   - Template files overwrite init output (including `package.json`). Show the user the `OVERWROTE` and `ADDED` lists.
   - If the template repo is unreachable (placeholder URL, no network), report it and ask: continue with the init output
     only (the interview then runs in full), or abort. Do not fail silently.
   - Commit: `chore: apply <stack> template`.

5. **Description and project basics**.
   - Description: use the argument, otherwise ask "What will this project contain? (purpose, main features, users)". Do
     not continue without one.
   - Project name (default: target folder name): set it in the manifest if the template carries a placeholder, plus any
     rename the stack file's notes list.
   - Package manager: the template lockfile wins over the one used for init; if they differ, tell the user and use the
     lockfile's.
   - Ensure `.gitignore` lists `.env`, `CLAUDE.local.md` and `.claude/settings.local.json`; add the missing ones.
   - Commit: `chore: project basics`.

6. **Install dependencies and smoke test**: run the stack file's post-init steps (install, then build) with the resolved
   package manager. Report failures; do not hide them. Commit lockfile changes if any (`chore: add lockfile`).

7. **Generate AGENTS.md**: call the Skill tool with `init`, passing `<target>` and the description. It resolves what it
   can from the template's files and asks only what is still open.
   - If the template repo shipped an `AGENTS.md` (or a `CLAUDE.md`, which the generator renames to `AGENTS.md`), treat
     it as the existing file and run enhance mode (append missing sections, fill project name, description and tech
     rows; never overwrite template rules).
   - Otherwise generate from init's `assets/AGENTS.md` as usual (the generator also writes the one-line `CLAUDE.md`
     shim).
   - Commit: `docs: add project AGENTS.md`.

8. **Update README.md**: the template's `README.md` still describes the template, so rewrite it for this project.
   - Replace the title with the project name and the template blurb with the project description plus a one-line stack
     summary from the new `AGENTS.md`.
   - Replace template-usage instructions ("create a repo from this template", "follow the checklist") with project
     setup: prerequisites (runtime version, package manager from the lockfile) and install steps.
   - Keep sections that stay accurate (commands table, structure); correct any that no longer match
     `package.json`/`pyproject.toml` scripts. Link to `AGENTS.md` and `docs/README.md` rather than duplicating them.
   - If the template shipped no `README.md` (or only the init stub), generate a short one: title, description, stack,
     prerequisites, install, commands, links.
   - Show the user a summary of changes; never invent features or URLs not present in the description or `AGENTS.md`.
   - Commit: `docs: update README`.

9. **Report**: commit list (`git log --oneline`), files overwritten by the template, any failed steps, and next steps
   (`<pm> run dev`, review `AGENTS.md`). In Claude Code, tell the user to run `/kahnclaude:setup-claude-project` for
   project permissions and plugin sharing.

## Notes

- Never push or create remotes.
- Never commit secrets; verify `.env` is gitignored before the first commit (step 5 adds it, but check when the template
  has none).
- Created projects are one-shot: template files are never updated afterwards; plugin updates do not touch the project.
- If any phase fails, stop, report the failing command and output, and leave the commits made so far in place.
