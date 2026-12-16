---
name: adr
description: Record an architecture decision record in docs/adr/ when a decision is hard to reverse, surprising without context and the result of a real trade-off. Use when a design or technical choice is settled, to supersede an earlier decision, or to check a change against recorded decisions.
argument-hint: "[decision and its context]"
---

# ADR

Record a decision that a future reader would otherwise "fix". Most decisions do not need one: their reason is one
sentence beside what it explains, in the `docs/spec/` or `docs/as-built/` page.

**Input:** the decision, its context and the alternatives, from the argument or the conversation.

## 1. Check the bar

Write an ADR only when all three are true:

1. **Hard to reverse**: changing your mind later costs meaningful work.
2. **Surprising without context**: a reader of the code would wonder "why did they do it this way?"
3. **A real trade-off**: there were genuine alternatives, and one was picked for specific reasons.

If any is missing, do not write one: put the reason beside what it explains instead, and say so.

What usually qualifies: architectural shape (monorepo, event sourcing), integration patterns between parts,
technology with lock-in (database, auth provider, deployment target, not every library), boundaries and scope (the
explicit no's too), deliberate deviations from the obvious path, constraints the code cannot show (compliance, a
partner's latency contract), and alternatives rejected for non-obvious reasons.

## 2. Check existing ADRs

Read `docs/adr/`. If this decision contradicts one, tell the user: "Contradicts ADR 2026-03-14 (event-sourced
orders), worth reopening because ...". Replace it only when the user agrees: the new ADR supersedes the old one.

## 3. Write

Path: `docs/adr/YYYY-MM-DD-slug.md`: the day the decision was made, then a short kebab-case title. An old decision
recorded late keeps its own date. The file name is the ADR's identity, with no sequence number: branches worked on in
parallel would pick the same one. A repository that already numbers its ADRs keeps its scheme. Create `docs/adr/` only
for the first ADR.

```md
# {Short title of the decision}

{1-3 sentences: the context, what was decided, and why.}
```

That is a complete ADR. Add only what earns its place:

- **Status** frontmatter (`proposed | accepted | deprecated | superseded by <file name>`), once decisions get revisited.
- **Considered Options**: when the rejected alternatives are worth remembering.
- **Consequences**: when downstream effects are not obvious.

Superseding: write the new ADR, then set the old one's status to `superseded by <file name>`. Never rewrite or delete
the old one's content; it is the history.

## 4. Link

Add a one-line link beside what the decision explains: the `docs/spec/<area>.md` page for a product or scope
decision, the `docs/as-built/<part>.md` page for how the code is built ("Why: see
[Postgres for orders](../adr/2026-03-14-postgres-for-orders.md)"). Report the path. Do not commit.
