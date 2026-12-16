# Tech Stack Guide: Astro

Used by the `init` skill when an Astro project is detected. New projects are scaffolded by the `new-project` skill, which keeps its own create-project data.

---

## Detection Pattern

**Files:** `astro.config.mjs` / `astro.config.ts` (root) or `astro` in `package.json` dependencies.

When detected, this guide is loaded and the user is asked all questions below (optional to skip any).

---

## Questions & Mappings

### 1. Project Description

**Question:** What will this site contain? (purpose, main pages, content types)

**Expected Answer:** Free text. Skip if a description was passed in (by `new-project`).

**Instructions Mapping:** Project Overview → Description; seeds Key Patterns & Conventions.

**Rationale:** Drives every later suggestion (rendering mode, content model, integrations).

### 2. Rendering Mode

**Question:** Static (SSG), server-rendered (SSR), or hybrid?

**Expected Answer:** `static`, `server`, or hybrid (per-page `prerender`).

**Auto-detection:** `output` in `astro.config.*` and presence of an `adapter`.

**Instructions Mapping:** Tech Stack Details → `Rendering` row; Project-Specific Rules (adapter, prerender rules).

### 3. Content Source

**Question:** Where does content come from? (Markdown/MDX content collections, headless CMS, database, none)

**Auto-detection:** `src/content/`, `src/content.config.ts`, CMS SDKs in dependencies.

**Instructions Mapping:** Tech Stack Details → `Content` row; Key Patterns (collection schemas, content location).

### 4. UI Framework Islands

**Question:** Do you need interactive islands? Which framework? (none, React, Svelte, Vue, Solid, Preact)

**Auto-detection:** `@astrojs/*` integrations in `package.json`.

**Instructions Mapping:** Tech Stack Details → `UI islands` row; Key Patterns (client directive conventions: prefer `client:visible`/`client:idle`).

### 5. Styling

**Question:** Styling approach? (Tailwind, plain CSS/scoped styles, CSS modules, other)

**Auto-detection:** `tailwindcss` / `@tailwindcss/vite` in dependencies.

**Instructions Mapping:** Code Style → styling row.

### 6. Deployment Target

**Question:** Where will it be deployed? (Netlify, Vercel, Cloudflare, static host, Node server, other)

**Auto-detection:** `@astrojs/{netlify,vercel,cloudflare,node}` adapter.

**Instructions Mapping:** Tech Stack Details → `Hosting` row; Critical Rule 1 (never auto-deploy) names the target.

### 7. Package Manager & Node Version

**Question:** Package manager and Node version?

**Auto-detection:** lockfile (`pnpm-lock.yaml`, `package-lock.json`, `yarn.lock`), `engines`, `.nvmrc`.

**Instructions Mapping:** Development Commands (all rows) and Prerequisites.

### 8. Testing & Quality

**Question:** Testing and checks? (Vitest, Playwright, `astro check`, ESLint, Prettier)

**Auto-detection:** devDependencies and `package.json` scripts.

**Instructions Mapping:** Development Commands → test/lint/format/type-check rows; Code Style table.

### 9. SEO & Performance

**Question:** SEO needs? (sitemap, RSS, i18n, image optimization)

**Auto-detection:** `@astrojs/sitemap`, `@astrojs/rss`, `i18n` in config.

**Instructions Mapping:** Project-Specific Rules (use `astro:assets` for images, page metadata conventions).
