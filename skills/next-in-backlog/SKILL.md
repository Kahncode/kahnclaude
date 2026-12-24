---
name: next-in-backlog
description: Work through a project's backlog theme by theme, by milestone where it has them. Surveys idea and planned issues and backlog files, merges duplicate problems, offers themes, then triages and plans the one you choose, and moves to the next.
argument-hint: "[theme or milestone to narrow the survey]"
disable-model-invocation: true
---

# Next in backlog

Choose what to do next and get it planned, one theme at a time, until the user stops. A theme may be one large feature
or many small follow-ups on the same problem.

Requires `gh`, authenticated. The project's instructions and its issue and planning guides win over this skill. The
user's argument, if any, narrows every step to that theme or milestone.

Read-only until the user has decided on a theme.

## 1. Gather

- Backlog files in the docs (`docs/spec/backlog.md` or the like), whole, and the "Still open" or "Open questions"
  sections of the specs.
- Open issues with their bodies: labeled `fact:idea`, labeled `fact:planned`, labeled `type:human`, and with no
  `fact:*` label (only untriaged when the project uses those labels, otherwise every open issue).
  `gh issue list --state open --limit 500 --json number,title,labels,milestone,body,createdAt`, written to a
  temporary file.
- Milestones, wherever the project names them: its backlog file (a "road to 1.0" section), its instructions, or
  GitHub (`gh api repos/{owner}/{repo}/milestones`).

This is a lot of text: where the harness has subagents, have them read it and return one line per problem.

Done when: every source is read.

## 2. Sort

Sort **problems, not issues**. An issue or a backlog line may hold several unrelated ones, and follow-ups filed by
runs often report the same one many times. Split, then merge what has one cause or one fix, keeping every source
(`#n`, file line) with its problem.

Group the problems by theme, using the backlog file's headings where they fit. Order the themes:

1. By milestone, when the project has them: what the current milestone needs, blockers first; then later ones.
2. Then by importance: what breaks or blocks users or other work, what keeps coming back (count of sources), what has
   waited on no plan at all, then polish.

Done when: every problem sits in one theme with its sources.

## 3. Offer themes

Show, under each milestone, one line per theme: its name, what hurts, how many problems from how many issues, rough
size. Lead with your recommendation and why.

Apart, one line each: `fact:planned` issues that need no more design (a batch the user may mark `fact:ready`), open
human tasks (they need doing, not planning, blocking ones first), and stale backlog links.

Ask which theme to take.

Done when: the user chose a theme.

## 4. Triage the theme

Check each of its problems against the latest default branch and open PRs: still true, already fixed, or unverified.

Explain each in plain words (what happens, who notices, its sources), with a recommendation:

- **Plan**: needs work.
- **Check**: a static or CI check could catch every instance. Plan the check, not hand fixes.
- **Now**: trivial, do it in this session instead of filing it.
- **Later**: stays where it is.
- **Drop**: fixed already, or not worth doing.

Never ask the user to approve items they have not seen explained.

Done when: the user decided each problem.

## 5. Plan it

For what is to be planned, call the Skill tool with `plan`, giving it the theme, the decided problems with their
sources, and that this skill closes the source issues afterwards. It grills the design, breaks the work down and
files the tasks. A theme with nothing to design and nothing to file skips this step.

Done when: every "plan" and "check" problem is in a filed task or the user put it off.

## 6. Settle the sources

Do what the user's decisions imply, and say what you did:

- A source issue whose every problem is now planned, done or dropped: comment where each one went, then close it as
  not planned, or as duplicate. Never as completed, which would release what waits on it. Move its blocked-by links
  to the replacement first.
- One with problems left over: comment which were handled and leave it open.
- Backlog files and "Still open" entries: link the new issues, remove what is done or dropped, update a "last
  checked" date. Push this as the planning docs were pushed.
- Mark the approved `fact:planned` batch `fact:ready`, only once its text and links are final: a run may start at
  once.

Never edit, relabel or close an issue a run has started (status In progress or later, a comment linking its run, or an
open PR).

Done when: no settled problem is left to be found again by the next survey.

## 7. Next theme

Show the remaining themes again, updated with what was just filed and anything new on the tracker, and ask for the
next one. Stop when the user does, with a report: themes treated, tasks filed, issues closed, what is left.
