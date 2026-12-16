---
name: land
description: Commit the local work, push it, open or update its PR, watch CI, fix what fails, and squash-merge once green. Only when the user types /land.
argument-hint: "[PR title or commit message]"
disable-model-invocation: true
---

# Land

Takes local work all the way to the default branch. The user typing `/kahnclaude:land` authorizes the merge; nothing
else does. Check commands, CI job names and conventions come from the project instructions.

## 1. Branch

- On the default branch, create a branch first (`feat/`, `fix/`, `docs/`, `refactor/` + a short name), carrying the
  working tree over.
- `gh pr view --json number,state,title,body,url`: a merged or closed PR means this is new work, so branch again.

## 2. Complete

Read the whole change (`git log` and `git diff` against the default branch). Changes committed without tests or docs,
such as a `ui-session`'s: call the Skill tool with `testing` and write the tests the whole change needs, and update the
docs it makes wrong.

Done when: every changed behaviour is tested or deliberately left out, and no doc contradicts the change.

## 3. Check locally

With CI, run only what the change touches (its linters, type check and the relevant tests, named one by one) and let CI
run the rest. Without CI, run the full checks. Fix failures in the code, never by loosening a rule. A failure already on
the default branch is reported, not silently fixed.

## 4. Commit

Stage this work's files by name, never secrets or scratch files; ask when unsure a file belongs. Conventional Commits,
scope as `git log` uses them. A hook failure: fix, stage, commit again, never `--amend` a pushed commit.

## 5. Push and open the PR

- `git push -u origin HEAD`. Never force-push.
- No PR: `gh pr create --base <default branch>`, the title as a commit subject since it becomes the squash commit's.
  Body: what and why, a bullet per change, how it was verified, what is left, `Fixes #n` when there is an issue.
- PR exists: update its title and body when the new commits change what it says.

## 6. Watch CI

- `gh pr checks <n> --watch --interval 30` in the background.
- Failure: `gh run view <run id> --log-failed`, fix, check, commit, push, watch again. A failure that looks flaky gets
  one `gh run rerun <run id> --failed`; a second one is real.
- Conflict or behind: `git fetch origin`, merge the default branch, resolve, check, push. Merge, never rebase.
- Stop and ask after three fix rounds on the same failure, or when a fix needs a decision.

## 7. Merge

Once every required check is green on the PR's head:

```
gh pr merge <n> --squash --delete-branch --match-head-commit <head sha>
```

Then check out the default branch, `git pull --ff-only`, and delete the local branch. Report the PR URL and the merge
commit, and any step the project needs to pick the change up (a deploy, a re-pin) without running it.
