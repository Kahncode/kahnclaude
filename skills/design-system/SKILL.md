---
name: design-system
description: "Generate a design system from an existing codebase or audit one for visual consistency: extract tokens (colors, typography, spacing, shadows) into design-tokens.json and CSS custom properties with DESIGN.md rationale and an interactive HTML preview, score the UI across 10 dimensions, and flag AI-slop patterns. Use when starting a design system, auditing visual consistency before a redesign, or reviewing a PR that touches styling."
metadata:
  origin: ECC, https://github.com/affaan-m/ECC (MIT, see LICENSE)
---

# Design System — Generate & Audit Visual Systems

## When to Use

- Starting a new project that needs a design system
- Auditing an existing codebase for visual consistency
- Before a redesign — understand what you have
- When the UI looks "off" but you can't pinpoint why
- Reviewing PRs that touch styling

## How It Works

### Mode 1: Generate Design System

```
1. Scan the existing styles (CSS, Tailwind, component libraries) and docs/brand/ when the project has one
2. Extract colours, typography, spacing, radius, shadows and breakpoints
3. Look at 3 comparable sites for reference, when a browser tool is available
4. Propose the values and the shared components, on an HTML mockup the user approves
5. Write the rules and their reasons to docs/design/DESIGN.md
6. Make one self-contained HTML preview page of every value and component, in each theme
```

Each value has one source. When code and the preview both need it, generate both from that source with a script that
also has a `--check` for CI, and keep files that a build reads out of `docs/`.

Rules that `DESIGN.md` always states:

- One component per meaning. Reuse before adding; a new variant goes into the component and the preview, never a
  one-off in a page.
- Only the named values in code, no raw colours or off-scale spacing.

### Mode 2: Visual Audit

Scores your UI across 10 dimensions (0-10 each):

```
1. Color consistency — are you using your palette or random hex values?
2. Typography hierarchy — clear h1 > h2 > h3 > body > caption?
3. Spacing rhythm — consistent scale (4px/8px/16px) or arbitrary?
4. Component consistency — do similar elements look similar?
5. Responsive behavior — fluid or broken at breakpoints?
6. Dark mode — complete or half-done?
7. Animation — purposeful or gratuitous?
8. Accessibility — contrast ratios, focus states, touch targets
9. Information density — cluttered or clean?
10. Polish — hover states, transitions, loading states, empty states
```

Each dimension gets a score, specific examples, and a fix with exact file:line.

### Mode 3: AI Slop Detection

Identifies generic AI-generated design patterns:

```
- Gratuitous gradients on everything
- Purple-to-blue defaults
- "Glass morphism" cards with no purpose
- Rounded corners on things that shouldn't be rounded
- Excessive animations on scroll
- Generic hero with centered text over stock gradient
- Sans-serif font stack with no personality
```

## Examples

**Generate for a SaaS app:**
```
/kahnclaude:design-system generate --style minimal --palette earth-tones
```

**Audit existing UI:**
```
/kahnclaude:design-system audit --url http://localhost:3000 --pages / /pricing /docs
```

**Check for AI slop:**
```
/kahnclaude:design-system slop-check
```
