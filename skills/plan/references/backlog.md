# Choosing what to plan

Read-only until the user has chosen.

## Gather

- `docs/spec/backlog.md` or the backlog file `docs/spec/` has, when there is one.
- `gh issue list --state open --label fact:idea --limit 200 --json number,title,labels`
- The same for `fact:planned`.
- The same for `type:human`: steps waiting on a person.
- Open issues with no `fact:*` label.

Read a body only when its title is not enough to place it.

## Sort

Group by theme. Rank: what blocks the current goal, items with no issue, ideas, then planned issues that need no more
design (a batch the user may mark `fact:ready`). Note stale backlog links and untriaged issues without acting. List open
human tasks apart, those blocking other work first: they need doing, not planning.

## Choose

Show at most three candidates per theme, one line each, your recommendation first with its reason. Ask which to plan,
and whether to fix stale links or mark the batch ready. Do only what the user approves, and never edit or
relabel an issue a run has started ([issues.md](issues.md)). After filing, link the new issues from the backlog file.
