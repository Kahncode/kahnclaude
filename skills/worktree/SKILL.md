---
name: worktree
description: Create a git worktree under .claude/worktrees/ and move this session's work into it, leaving others' changes where they are.
argument-hint: <name> [base]
---

# Worktree

Gives this session a worktree of its own and carries the work it already did there, so the checkout it started in goes
back to how its owner left it. Other sessions and the person share that checkout: move only what this session made.

The argument is a short name; the optional base defaults to `origin/<default branch>`.

## 1. Sort the changes

In the current checkout, `git status --short` and `git log --oneline origin/<default>..HEAD`. Sort every changed file,
untracked file and commit into:

- **Mine**: made by this session, which you know from your own edits and commits in this conversation.
- **Not mine**: everything else. It stays exactly where it is, unless the user explicitly asks to move it too.
- **Mixed**: a file where both your edits and someone else's sit. Ask the user which way it goes.

Done when: every entry of the status and the log is in one group, and the user answered for each mixed one.

## 2. Create the worktree

1. The root is the default checkout: the first `worktree` line of `git worktree list --porcelain`. Every worktree
   lives in its `.claude/worktrees/`, never a sibling folder. When `git check-ignore .claude/worktrees` says it is
   not ignored, add it to `.git/info/exclude`.
2. Branch name: the repository's convention, else `feat/`, `fix/`, `docs/` or `refactor/` + the name.
3. `git fetch origin`, then `git -C <root> worktree add -b <branch> <root>/.claude/worktrees/<name> <base>`. A name or
   branch already taken: ask.

## 3. Move the work

Carry each of yours over, check it arrived, then remove it from the old checkout, in that order:

- **Commits**: `git -C <new> cherry-pick <sha>...`, oldest first. Leave the old branch's history alone; if those
  commits should leave it too, ask.
- **Tracked changes**: `git diff HEAD -- <files> > <scratchpad>/move.patch`, `git -C <new> apply --3way
  <scratchpad>/move.patch`, then `git restore --staged --worktree -- <files>` in the old checkout.
- **Untracked files**: copy each to the same path in the new worktree, then delete the original.

Move with patches, commits and copies. The stash stack is shared by every worktree and session, so `git stash` could
hand your work to someone else or take theirs.

Done when: `git -C <new> status` and `log` show all of yours, and the old checkout's status lists only what is not
yours.

## 4. Switch

Work in the new worktree from here on: switch the session into it if the harness has a tool for that, else `cd` and
absolute paths. Install dependencies there as the project instructions say before running
anything.

Report: the worktree path, its branch and base, what moved (commits, files), and what stayed behind as not yours.
A finished worktree goes with `git worktree remove <path>`, or with `/kahnclaude:git-cleanup`.
