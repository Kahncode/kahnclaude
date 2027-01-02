# Create Project: Astro

Scaffolding data for `new-project astro`. Values are literal; `<target>` is the project directory.

- **Init command (npm):** `npm create astro@latest <target> -- --template minimal --no-install --no-git --yes`
- **Init command (pnpm):** `pnpm create astro@latest <target> --template minimal --no-install --no-git --yes`
- **Init command (yarn):** `yarn create astro <target> --template minimal --no-install --no-git --yes`
- **Template repo:** `https://github.com/kahncode/astro-template` (placeholder until the repo exists)
- **Template ref:** `main`
- **Default package manager:** `npm` (the Node default; offer only managers detected on PATH, never assume pnpm)
- **Post-init:** `<pm> install`, then `<pm> run build` as a smoke test

Notes:

- The init flags were checked against the Astro docs; re-verify with `npm create astro@latest -- --help` if the init
  fails.
- The `--typescript` flag no longer exists (strict TS is the default since Astro 5).
- The template repo is a normal functional Astro project. Its files overwrite the init output, so init flags need not
  match user preferences.
