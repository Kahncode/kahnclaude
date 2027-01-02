---
name: contribute
description: Send improvements from the current project back to the KahnClaude plugin as a pull request against Kahncode/kahnclaude. With an argument, makes that one change (fix a skill, upstream a project skill). Without, harvests - scans the project for modified copies of plugin skills and project skills worth sharing.
argument-hint: "[what to change, a component name, or a path to a project skill; empty to scan the project]"
disable-model-invocation: true
---

# Contribute to KahnClaude

Open a pull request against `Kahncode/kahnclaude` from any project. The installed plugin under `~/.claude/plugins/` is a
cache replaced on every update: never edit it.

## Mode

- **Single change** (the user gave an argument, or the session holds a `/kahnclaude:fix-skill` report or a misbehaving
  KahnClaude component): make that change.
- **Harvest** (no argument, nothing in the session): scan the current project with `references/harvest.md` and let the
  user pick what to send.

## Steps

1. **Preflight.** `gh auth status` must succeed; otherwise tell the user to run `! gh auth login` and stop. Note the
   login (`gh api user --jq .login`). Note the project root (`git rev-parse --show-toplevel`) as `<project>`.

2. **Get a working copy** outside the project, in `<tmp>` from
   `python3 -c "import tempfile; print(tempfile.mkdtemp(prefix='kahnclaude-'))"`:
   - Push access (`gh api repos/Kahncode/kahnclaude --jq .permissions.push` is `true`):
     `gh repo clone Kahncode/kahnclaude <tmp> -- --filter=blob:none`.
   - Otherwise: `gh repo fork Kahncode/kahnclaude --clone=false`, then
     `gh repo clone <login>/kahnclaude <tmp> -- --filter=blob:none` (it adds `upstream`).
   - The full history is kept (blobs fetched on demand) because harvest may diff against an old commit.

3. **Decide the changes.**
   - Single change: write it in `<tmp>`.
   - Harvest: follow `references/harvest.md` against `<project>` and `<tmp>`; it ends with the approved changes written
     in `<tmp>`.

   Conventions, from `<tmp>/CONTRIBUTING.md`:
   - Skills: `skills/<name>/SKILL.md` plus bundled files; a new skill also gets an entry in the `skills` array of
     `.claude-plugin/plugin.json`.
   - Hooks: `hooks/<name>.py`, wired in `hooks/hooks.json`. KahnClaude ships no agents: a project agent becomes a skill
     (add `context: fork` for isolation).
   - Upstreaming a project component: strip anything specific to the project (names, paths, stack assumptions) and show
     the user what was removed. If part of a change only makes sense for this project, leave it out and say so.

4. **Check.** `python3 -m py_compile` on any changed Python file; `claude plugin validate <tmp>` if the `claude` CLI is
   available. Update `README.md` for a new or renamed component.

5. **Group into PRs.** One logical change per PR. With several approved changes, propose a grouping (e.g. one PR per
   component, or one for related fixes) and let the user adjust. For each group: a branch from `main` (`fix/<component>`
   or `feat/<component>`), the commits, nothing else.

6. **Review and open.** Show each group's diff (`git -C <tmp> diff main...<branch>`) and wait for the user's go-ahead.
   Then push and `gh pr create --repo Kahncode/kahnclaude --head <owner>:<branch>`: title from the commit, body with
   what misbehaved or what the change adds, where it came from (generic description, no project names), and how it was
   checked.

7. **Clean up** `<tmp>`. On Windows, clear read-only bits while removing:

   ```bash
   python3 -c "import shutil,os,stat,sys; shutil.rmtree(sys.argv[1], onexc=lambda f,p,e: (os.chmod(p, stat.S_IWRITE), f(p)))" <tmp>
   ```

   (Python before 3.12: `onerror`).

8. **Report** the PR URLs. The changes reach this machine after merge and a plugin update
   (`/plugin marketplace update kahnclaude`). Then offer to remove the project copies that are now upstream (a project
   copy of a plugin skill shadows nothing, but it is a second version to maintain).

## Notes

- Never push to `main`; always a branch and a PR.
- Never include secrets, project code or project names in a change or PR body.
- Never modify the project during this skill, except the optional cleanup in step 8 after confirmation.
