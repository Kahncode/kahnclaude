---
name: land-ui-session
description: End a /ui-session. Write its tests and docs, run the UI checks in full, then open the PR, watch CI and squash-merge.
argument-hint: "[PR title]"
disable-model-invocation: true
---

# Land a UI session

A `ui-session` committed many small UI changes with no tests. This lands the whole session. The user typing
`/kahnclaude:land-ui-session` authorizes the push and the merge. Work in the default checkout (the first `worktree`
line of `git worktree list --porcelain`) with `git -C <checkout>` and absolute paths.

## 1. Read the whole change

The log and diff of the session's branch against the default branch. Ask whether uncommitted changes belong to it.

Done when: you can list every component, page and style the session changed.

## 2. Tests

Call the Skill tool with `testing` and write or update the tests the whole change needs: component tests, and the
end-to-end scenarios whose expectations moved.

Done when: every changed behaviour is covered or deliberately left out.

## 3. Docs

Bring the project's design rules and docs up to date with every new component, variant or page behaviour.

## 4. Check in full

Run all of the UI's checks as the project instructions give them: lint, type check, tests, end-to-end tests and build.
Fix in the code until all pass.

## 5. Land

1. Commit the tests and docs by name, as Conventional Commits.
2. `git push -u origin HEAD`, never forced, then `gh pr create --base <default branch>`, or update the open PR. Title it
   for the whole session (the argument, if given), since the squash keeps only that. Body: what changed and why, how it
   was verified, what is left.
3. `gh pr checks <n> --watch --interval 30` in the background. Fix failures from `gh run view <run id> --log-failed`;
   merge the default branch in on a conflict. Ask after three fix rounds on the same failure.
4. Once required checks are green:
   `gh pr merge <n> --squash --delete-branch --match-head-commit <head sha>`.
5. Check out the default branch, `git pull --ff-only`, delete the local branch. Report the PR URL and merge commit.
