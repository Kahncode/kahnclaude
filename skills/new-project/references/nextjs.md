# Create Project: Next.js

Scaffolding data for `new-project nextjs`. Values are literal; `<target>` is the project directory.

- **Init command:**

  ```bash
  npx create-next-app@latest <target> --ts --app --src-dir --tailwind --eslint --import-alias "@/*" --use-<pm> --skip-install --disable-git --yes
  ```

- **Template repo:** `https://github.com/kahncode/nextjs-template` (placeholder until the repo exists)
- **Template ref:** `main`
- **Default package manager:** `npm` (the Node default; offer only managers detected on PATH, never assume pnpm)
- **Post-init:** `<pm> install`, then `<pm> run build` as a smoke test

Notes:

- Flags were checked against the `create-next-app` reference. Init runs before the interview with these literal
  defaults; the template overlay overwrites the result, so the flags are not tailored to answers.
- `--yes` uses defaults for anything not given. Recent versions also add `AGENTS.md`.
- The template repo is a normal functional Next.js project. Its files overwrite the init output, so init flags need not
  match user preferences.
