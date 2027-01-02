# Documentation conventions

## Layout

```
AGENTS.md           rules and commands for agents, links to docs/README.md
CLAUDE.md           one line: @AGENTS.md
README.md           for people: what it is, setup, use
docs/
├── README.md       the index: what is where, read first
├── spec/           what it should be
│   ├── README.md     index of areas
│   ├── <area>.md     behaviour, and why it was chosen
│   ├── glossary.md   terms
│   ├── backlog.md    what is not planned yet
│   └── mockups/      <name>/index.html, throwaway, deleted once built
├── as-built/       what the code does today
│   ├── README.md     system overview and component map
│   └── <part>.md     how it works, and why it was built that way
├── adr/            YYYY-MM-DD-slug.md, decisions that are hard to reverse
├── brand/          identity and voice, when the project has a brand
├── design/         UI rules and components, when it has a UI
├── guides/         how to work on it and run it: testing, deploying, naming
└── research/       <topic>.md, dated findings
```

Create a folder only when there is something to put in it.

## What goes where

- **spec/** is the target, including what is not built yet. It never records progress.
- **brand/** is who the project is and how it sounds. **design/** is how its screens are built.
- **Mockups** follow the project's own rule. Without one, a mockup is throwaway, in `spec/mockups/`, deleted once
  built. A master mockup, drawing every screen in every state and kept in step by each UI change, is kept: it lives
  beside the UI code, out of `docs/`, once a test or a build reads it.
- **as-built/** is derived from the code and states only what is there.
- **A reason sits beside what it explains.** The user chose it, or it changes what the product should do: the spec
  page. It is about how the code was built: the as-built page. A changed design rewrites the reason; git keeps the old
  one.
- **adr/** holds the decisions that are hard to reverse, surprising without context and the result of a real
  trade-off: one short file each, written with the `adr` skill, linked in one line from the page it explains. An ADR
  is never rewritten: a new one supersedes it. An existing decisions log becomes ADRs for the entries that meet that
  bar; the rest become reasons beside what they explain, or are dropped when they no longer explain anything.
- **guides/** is permanent: procedures people or agents will repeat, and project rules too long for `AGENTS.md`. Steps
  done once, such as a repository setting or an account to create, go in full in the issue of the person who does them.
- **research/** findings carry their date and sources, and are not kept current.
- **Plans and task lists** belong in the issue tracker, not in docs.

## AGENTS.md

- Orientation, then commands, then conventions, then critical rules. Aim under 200 lines, never over 300.
- One `AGENTS.md`, with other agents' instruction files folded into it.
- Hard rules are written in it, since agents often do not follow a pointer. Longer guidance is a link with one line
  saying when to read it.
- Rules agents must follow live in the repository, not only in a skill or plugin that another runner may not have.
- No decisions, history or progress. One rule points agents at `docs/adr/` before they change an area.

## README.md

Written for a person, in this order: what the project is and who it is for, in two sentences; how to install and run
it, with commands you have checked; the first thing to do with it; where to learn more.

- Plain sentences in the project's voice (`docs/brand/voice.md` when there is one). Short enough to read in a minute or
  two.
- Cut what reads as generated: walls of feature bullets, emoji headings, praise words, "comprehensive" overviews, file
  trees nobody needs, the same thing said twice, instructions meant for agents.
- Keep the author's own wording where it is accurate, and show the new README before replacing the old one.

## Writing

One owner per fact, linked from elsewhere. Plain statements, no filler. Every doc is reachable from `AGENTS.md` through
an index.

A Markdown file has lines of at most 120 characters and at most 36,000 characters in all (300 full lines). Git merges
by line, so two changes to one long line always conflict.

- Break a longer line at a space, a list item's next lines indented under its text. Leave the lines you did not change
  as they are: never rewrap a whole paragraph or file for a small edit.
- A line that cannot break is exempt: a table row (600 characters at most), a code block, front matter, a single link
  or word. A table row that needs more is a list.
- A list many tasks add to has one entry per line, each in its place, never several joined in one paragraph.
- A file near its size: cut first, then split at a topic boundary.

Wrap files only. In the text of an issue, a pull request or a comment GitHub shows each line break, so a paragraph
there stays on one line.
