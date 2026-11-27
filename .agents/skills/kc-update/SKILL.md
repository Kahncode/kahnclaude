---
name: kc-update
description: Update this project's KahnClaude components to the latest version from the public KahnClaude repository. Migrates Claude-only (v1) installs to the harness-neutral .agents/ layout first.
scope: project
---

Update KahnClaude components in this project, which was installed with `/kc-install` (or the older `/kc:install`). Run it from the project's repository; the latest KahnClaude is fetched from its public repository.

**Usage:** `/kc-update [project-path] [--source <git-url-or-path>]`

- `project-path`: the project to update. Defaults to the root of the current repository (`git rev-parse --show-toplevel`).
- `--source`: where to get KahnClaude from. Otherwise the manifest's `source` if it is a git URL (older manifests hold a local path, which is ignored), else `https://github.com/Kahncode/kahnclaude.git`. A local checkout path is accepted (useful when developing KahnClaude).

Below, `<target>` is the project and `<src>` is the KahnClaude clone.

## Steps

1. **Resolve `<target>`** from the argument or the current repository.

   **Git preflight:** run `git --version`; if it fails, abort with "git is required to update KahnClaude." If `<target>` is not a git repo (`git -C <target> rev-parse --git-dir`), abort and tell the user to install KahnClaude first. Require a clean working tree in `<target>` (`git status --porcelain`); if dirty, ask the user to commit or stash first, because migration makes one commit per phase.

2. **Fetch KahnClaude into `<src>`**: create a temporary directory outside `<target>` (`python -c "import tempfile; print(tempfile.mkdtemp(prefix='kahnclaude-'))"`) and run `git clone --filter=blob:none <source> <src>`. The full commit history is needed for the diff in step 5; `--filter=blob:none` keeps the download small. If the clone fails (offline, bad URL), abort and report the git error. Every KahnClaude path below (`.agents/skills/`, `.claude/agents/`, `.claude/hooks/`, `project/`) is relative to `<src>`, and every git command about KahnClaude runs with `git -C <src>`.

3. **Detect the layout:**
   - `<target>/.agents/.kahnclaude` exists (`version: 2`): current layout, continue to step 4.
   - `<target>/.claude/.kahnclaude` exists (`version: 1`, no `layout`): Claude-only layout. Run **Migration** (below), then continue to step 4 in **compare-all mode** (step 5 note).
   - Neither exists: tell the user to install KahnClaude first (`/kc-install <project-path>` from a KahnClaude checkout) and stop.

4. **Read the manifest** and validate the stored commit: `git -C <src> rev-parse --verify <manifest.commit>^{commit}`. A commit made in a local KahnClaude checkout that was never pushed will not be found.
   - If validation fails, attempt recovery:
     - Run `git -C <src> log --before="<manifest.updated_at>" --max-count=1 --format=%H` to find the closest commit at/before that timestamp
     - Ask the user: "Manifest commit `<stored>` is not in the KahnClaude repository. Last updated `<manifest.updated_at>`. Use closest commit `<inferred-hash>`? [Y/n]"
     - If no: use compare-all mode.

5. **Compute the diff scope**: `git -C <src> diff --name-only <manifest.commit>..HEAD`. Only files in this diff are candidates.
   - **Compare-all mode** (after migration, or if the commit is unusable and the user declines recovery): the layout changed, so commit diffs no longer map to target paths. Treat every installed component as a candidate and decide by content comparison only.

6. **Get the new commit hash**: `git -C <src> rev-parse --verify HEAD^{commit}`. If validation fails, error with "Could not resolve HEAD to a valid commit."

7. **Filter changed files by category:**
   - `.agents/skills/<name>/**` (excluding skills with `scope: framework`) → candidates for `<target>/.agents/skills/<name>/`. This includes `kc-update` itself.
   - `.claude/agents/` files **listed in `manifest.agents`** → candidates for `<target>/.claude/agents/`
   - `.claude/hooks/` files (except `notify.py`, global-only) → candidates for `<target>/.claude/hooks/`
   - `project/settings.json` → candidate for `<target>/.claude/settings.json` (**merge only** — never overwrite; add any `permissions.allow`, `permissions.deny`, and `hooks` entries not already present; a hook counts as present when an existing entry's command references the same script file name (quoting and path style differ between versions); in that case update the existing entry's `matcher` to the shipped one instead of adding a second entry; show diff and confirm before applying)
   - `project/AGENTS.md`, `project/CLAUDE.md` or `project/CLAUDE.local.md` → skip (never overwrite)

   Ignore changed files outside these categories (e.g. `global/`, `inspiration/`, `README.md`, `CONTRIBUTING.md`).

7a. **Remove retired hooks.** KahnClaude no longer ships these hooks: `after-edit.py`, `block-dangerous-commands.py`, `block-secrets.py`, `check-branch.py`, `check-env-sync.py`, `lint-on-stop.py`, `verify-no-secrets.py` (replaced by `permissions` deny rules, auto mode, and the project's own git hooks). For each one present in `<target>/.claude/settings.json` or `<target>/.claude/hooks/`:
   - Remove every `hooks` entry whose command references it from `<target>/.claude/settings.json` (and `settings.local.json`), dropping matcher groups and events left empty. Do this **before** deleting the script: a hook pointing at a missing script makes `python3` exit 2, which blocks every matching tool call.
   - Delete the script from `<target>/.claude/hooks/` if it is identical to the last version KahnClaude shipped (`git -C <src> show <manifest.commit>:.claude/hooks/<name>`, CRLF normalised); if the project modified it, or the commit is unusable, ask before deleting.
   - Mention that the project's linting, formatting and secret scanning should live in its own git hooks or CI.
   - Offer to remove the `mcp__filesystem__*` allow entry if present: MCP tools bypass `Read`/`Edit` deny rules, and `--add-dir` or `additionalDirectories` replace it.
   - `notify.py` moved to global-only: remove its `Notification` entry and the script the same way, and suggest `/kc-install-global` (run from a KahnClaude checkout) so notifications keep working.
   Show the list with the step 9 summary; this is the one exception to "never delete files".

8. **Check for new components** in the diff:
   - New `scope: project` skills not present in `<target>/.agents/skills/`: list them and ask which to add.
   - New agent files not in `manifest.agents`: group by subfolder, ask which to add (plain text for groups larger than a question tool allows), and add the selection to the candidates and to `manifest.agents`.

9. **Show a summary** of candidates (new, changed, not installed). Ask the user to confirm before applying.

10. **For each candidate that is installed**, compare the target and KahnClaude versions (normalise CRLF to LF first):
    - **Identical**: note "No changes" and skip
    - **Differ**: show a full diff and ask: update, skip, or merge
    - **Never assume files are unchanged** — always compare before skipping
    - Offer a "confirm all" shortcut if there are many changes

11. **Apply updates**: copy confirmed files, preserving subfolder structure. Create needed subdirectories.

12. **Re-project skills** (skip if `manifest.projection` is `none`): run `python <target>/.claude/hooks/link_skills.py <target> --mode <manifest.projection is "copy" ? copy : auto>`.

13. **Update the manifest** at `<target>/.agents/.kahnclaude`:
    - Set `commit` to the hash from step 6, keep `installed_at`, set `updated_at` to now
    - Set `source` to the source used in step 2 (replaces the local path older installs recorded)
    - Update `agents` and `projection`
    - Append to `notes` a one-line entry (e.g. `"2026-03-10: updated 3 skills, added react agent"`)

14. **Clean up**: delete `<src>`. On Windows, git marks pack files read-only, so remove with a retry that clears the read-only bit (e.g. `python -c "import shutil,os,stat,sys; shutil.rmtree(sys.argv[1], onexc=lambda f,p,e: (os.chmod(p, stat.S_IWRITE), f(p)))" <src>`; Python before 3.12 uses `onerror`). Do this also when aborting after step 2.

15. Report what was updated, skipped, and added, and the KahnClaude commit now installed. Leave committing the changes to the user.

## Migration (v1 Claude-only layout to v2 `.agents/` layout)

Make a dry-run summary first and wait for confirmation. Then run each phase as its own commit in `<target>`; skip phases that have nothing to do (idempotent). Never overwrite without a diff and a question.

1. **Instructions** — `git mv CLAUDE.md AGENTS.md`, then write `CLAUDE.md` containing the single line `@AGENTS.md`. If `AGENTS.md` already exists, show a diff and ask how to merge. If `CLAUDE.md` is already only `@AGENTS.md`, skip. Replace "Claude Code" wording in the file only if the user agrees. Leave `CLAUDE.local.md` alone.
2. **Skills and commands** — classify every item in `<target>/.claude/skills/` and `<target>/.claude/commands/`, then handle each class. Command names convert as `.claude/commands/<n>.md` → `<n>`, `.claude/commands/<ns>/<n>.md` → `<ns>-<n>`.
   - **Shipped by KahnClaude** (the name matches a `scope: project` skill in `<src>/.agents/skills/`): the source is `<src>/.agents/skills/<name>/`, not the target's old copy. Compare the old copy with it (normalise CRLF). Identical: `git rm` the old copy. Different: show the diff and ask, replace with KahnClaude's version or keep the local version as the project's own (moved unchanged into `.agents/skills/`, and later updates will diff it as usual). Then copy KahnClaude's version into `<target>/.agents/skills/<name>/` unless the local version was kept.
   - **Anything else** (custom, including a renamed KahnClaude skill): the project's own. Ask once, then move it with `git mv`: `.claude/skills/<name>/` → `.agents/skills/<name>/` unchanged; `.claude/commands/...md` → `.agents/skills/<converted>/SKILL.md`, where the only edit is setting `name:` in the frontmatter to the folder name. Never add `disable-model-invocation`. On a name collision with an existing `.agents/skills/` folder, touch neither: ask for a new folder name, or leave the item in place. If the user declines, leave these in place; phase 3 skips the projection.
   - Nothing is rewritten or deleted other than the replaced KahnClaude copies above.
3. **Projection** — ensure `<target>/.claude/hooks/link_skills.py` is present (copy it from `<src>/.claude/hooks/` if missing), ask how Claude Code should see the skills (link `.claude/skills` to `.agents/skills`, falling back to a copy, or always copy). Remove `.claude/skills` and `.claude/commands` if now empty, then run `python <target>/.claude/hooks/link_skills.py <target> --mode <auto|copy>` and record its `PROJECTION=` value. If phase 2 left custom items behind, skip the projection and warn that Claude Code will not see `.agents/skills/` until they are moved.
4. **Settings and ignore** — merge the `SessionStart` hook from `<src>/project/settings.json` into `<target>/.claude/settings.json` (merge rules as in step 7). If the target has the older wiring that points at `.agents/skills/link-skills/scripts/link_skills.py`, replace that command with `.claude/hooks/link_skills.py` and remove the leftover `.agents/skills/link-skills/` folder (a KahnClaude-shipped skill that no longer exists). Add `.claude/skills` and `.claude/skills.bak-*` to `.gitignore`.
5. **Manifest** — write `<target>/.agents/.kahnclaude` as `version: 2`, `layout: "agents"`, with the existing fields carried over plus `projection` (`"none"` if the projection was skipped). Delete `.claude/.kahnclaude`. Keep the old `commit` for now.

## Notes

- Never delete files that exist in the target but not in KahnClaude (the project may have custom components), except the retired hooks in step 7a
- Skills in `<target>/.agents/skills/` that KahnClaude does not ship, including renamed or removed KahnClaude skills, are the project's own: never modify, delete or flag them as stale
- Never overwrite `AGENTS.md`, `CLAUDE.md` or `CLAUDE.local.md` (project-specific), except for the migration steps above
- Only update files that changed since `manifest.commit` — keeps updates minimal and reviewable (except compare-all mode)
- **Always verify differences by actual comparison**; never conclude "no changes" from skimming
- Never write into `<src>`; it is a throwaway clone
- Projects installed before `kc-update` became a project skill do not have it yet: run `/kc-update <project-path>` once from a KahnClaude checkout, which installs it as a new skill
