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
│   └── mockups/      <name>/index.html, deleted once built
├── as-built/       what the code does today
│   ├── README.md     system overview and component map
│   └── <part>.md     how it works, and why it was built that way
├── brand/          identity and voice, when the project has a brand
├── design/         UI rules and components, when it has a UI
├── guides/         how to work on it and run it: testing, deploying, naming
└── research/       <topic>.md, dated findings
```

Create a folder only when there is something to put in it.

## What goes where

- **spec/** is the target, including what is not built yet. It never records progress.
- **brand/** is who the project is and how it sounds. **design/** is how its screens are built.
- **as-built/** is derived from the code and states only what is there.
- **A reason sits beside what it explains**, not in a decisions log. The user chose it, or it changes what the product
  should do: the spec page. It is about how the code was built: the as-built page. A changed design rewrites the
  reason; git keeps the old one. An existing decision log is folded into those pages, and entries that no longer
  explain anything are dropped.
- **guides/** is for procedures and project rules too long for `AGENTS.md`.
- **research/** findings carry their date and sources, and are not kept current.
- **Plans and task lists** belong in the issue tracker, not in docs.

## AGENTS.md

- Orientation, then commands, then conventions, then critical rules. Aim under 200 lines, never over 300.
- One `AGENTS.md`, with other agents' instruction files folded into it.
- Hard rules are written in it, since agents often do not follow a pointer. Longer guidance is a link with one line
  saying when to read it.
- Rules agents must follow live in the repository, not only in a skill or plugin that another runner may not have.
- No decisions, history or progress.

## Writing

One owner per fact, linked from elsewhere. Plain statements, no filler. Every doc is reachable from `AGENTS.md` through
an index.
