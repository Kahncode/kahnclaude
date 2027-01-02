# Issues for fact

The factory starts open issues labeled `fact:ready`, so the body and labels are what a run reads.

## Labels

- One state: `fact:idea` (not planned yet, never runs), `fact:planned` (not approved), `fact:ready` (may run).
- `fact:needs-human`: holds the issue. The factory sets it and only a person removes it; add it only to a human task.
- `type:human`: a human task (below), always with `fact:needs-human`, and with no `fact:ready`, other `type:*` or
  `complexity:*`.
- One `type:feature`, `type:bug`, `type:chore` or `type:incident`, and one `complexity:trivial`, `complexity:standard`
  or `complexity:complex`, on anything that runs.
- `type:epic`: parents that hold a plan. For people; fact ignores it.
- Optional `priority:urgent`, `high`, `medium`, `low`. None means medium. The factory orders each issue by its own
  label alone: a priority never passes to sub-issues or blockers.
  - Give a sub-issue its parent's priority, unless the user says otherwise.
  - When an issue is `high` or `urgent` and waits on open issues of a lower priority, name them and offer to raise them
    to the same level. Raise them only once the user agrees: otherwise they run in their own turn and the issue waits.

## Body

Sections in this order:

- `## Goal`
- `## Read first`: exact files and spec sections.
- `## Do`: numbered in build order, stable foundation first, each step leaving the repository green.
- `## Approved mockup`, when one applies: the file (or the master mockup's address) and, per `data-approved` element,
  the literal HTML in a fenced block. Never a description in its place. The plan's last task deletes a throwaway
  mockup; a master mockup is kept, and the tasks keep it in step with what they build.
- `## Out of scope`
- `## Acceptance criteria`: a `- [ ]` list, each item confirmable by a test, a `file:line` or a command.
  - The reviewer confirms each one from the change itself, a green CI run or one quick command. A criterion nobody can
    confirm that way is marked not met and holds the PR for a person.
  - Never ask for repeated or loaded runs ("passes 10 times in a row", "20 out of 20 with the CPUs busy"): the result
    depends on the machine, CI runs the suite once, and no number of passes proves a race is gone. For a flaky or
    timing-dependent test, ask for the cause and its removal: "the PR names the cause", "the test passes with the
    handler's answer delayed by 400 ms", "the clock is fixed". Repeating a test to reproduce the failure belongs in
    `## Do`.

The body is the spec of the task: until a run starts on it, edit it when the plan changes, rather than commenting.

## Human tasks

Every step only a person can take (a repository setting, an account, a secret, a manual check in another service) is
its own issue. Never leave it as a line in the docs, under another issue's `## Out of scope` or in a PR body: nothing
tracks it there, so the work merges and fails in use.

- Find them: for each task, ask what a person must do before it can be done, and what a person must do after it merged
  for it to work.
- Labels: `type:human` and `fact:needs-human`, never `fact:ready`, which would start an agent on it once released.
- Body: `## Goal` (what it unlocks, what fails without it), `## Do` (numbered steps with the exact page, setting, value
  or command) and `## Acceptance criteria` (how the person checks it worked), for someone who did not follow the
  session. Never a secret's value.
- The body holds every detail, with a direct link to each page the person opens. No `## Read first`, and no step that
  says to follow a file in `docs/`. A link to background is fine when the steps work without opening it.
- Never have another task write a guide for a human task's one-time steps. A detail that only exists once a blocker
  merges is named in the step ("the command #12 adds") and filled in when it merges, before the person starts.
- Links: it blocks a task that cannot be done without it. A step that only makes sense after a merge is blocked by the
  task that merges.
- A step the session can take now, with the user's agreement, is done instead of filed.

The person closes it as completed once done, which unblocks what depends on it.

## Never edit an issue a run has started

Once work on an issue has started (status In progress or later, a comment linking its run, or an open PR for it), its
title, body, labels and links are frozen, even for a small fix. The agent works from the text it was given at the
start: an edit does not reach it, and leaves the issue saying something other than what is being built. New or
different work is a new issue; a correction the running work needs goes to the user, who decides whether to instruct
or stop the run.

A `fact:ready` issue can start at any second, so checking and then editing it is a race. To edit one that has not
started: set it `fact:planned`, check again that no run started (if one did, restore `fact:ready` and stop), edit it,
then set it `fact:ready` again.

## Sizing

The scarce thing is agent time and context. Every task costs a run (about 30 minutes for `standard`, one to two hours
for `complex`) plus CI and a wait for its blockers. File as few tasks as the work allows, as parallel as it allows,
none larger than one agent can hold.

- `trivial`: minutes, a few files. `standard`: one concern. `complex`: one coherent area built end to end.
- Pack what shares context. Never split only for a cleaner history.
- Split independent parts that are each worth a run, parts needing different context, parts waiting on a person or a
  risky decision, and a small foundation others need first.
- Too large: more than about eight "Read first" entries, two unrelated packages, three spec sections or twelve
  criteria.
- Each task ends green with its tests in the same PR, doable from its body, the project instructions and "Read first".

## Dependencies

- Add one only when a task cannot be done before the other has merged. Touching the same files is not a dependency.
- At most three runs in sequence. Give the start of the longest chain `priority:high`.
- Keep what may wait on a person off the critical path.
- No parent by default. A parent is made only after asking, and whether it goes out `fact:planned` or `fact:ready`; its
  sub-issues run only once it is ready. A parent with its own work also has a work type, a complexity and criteria.

**`fact:ready` goes on last, never at creation.** A run can start the second the label appears, before the issue's
parent or blockers exist, and neither holds a run that has already started. File in this order:

1. The parent, if any, `fact:planned` unless the user chose otherwise. Never mark a parent `fact:ready` yourself.
2. Every child, `fact:planned`, its text final.
3. The sub-issue and blocked-by links, then check they are all there.
4. Only then flip the children the user approved to `fact:ready`. One still being discussed stays `fact:planned`.

## Commands

- Create:

  ```bash
  gh issue create --title "..." --body-file <file> --label fact:planned --label type:feature --label complexity:standard
  ```

- Human task: `gh issue create --title "..." --body-file <file> --label type:human --label fact:needs-human`
- Sub-issue: `gh issue create --parent <parent> ...` or `gh issue edit <parent> --add-sub-issue <child>`
- Ready, last, once its links exist: `gh issue edit <n> --remove-label fact:planned --add-label fact:ready`
- Blocked by: `gh api --method POST repos/{owner}/{repo}/issues/<n>/dependencies/blocked_by -F issue_id=<id>`, the id
  from `gh api repos/{owner}/{repo}/issues/<blocker> --jq .id`. If it fails, write `Depends on #<n>` in the body.
- Status, only where the repository has statuses: Backlog with `fact:planned`, Todo with `fact:ready` or `type:human`;
  never move an issue already further along. List them with
  `gh api graphql -f query='{repository(owner:"<owner>",name:"<repo>"){planningStatuses(first:20){nodes{id name}}}}'`
  and set one with the `setIssueStatus` mutation.
