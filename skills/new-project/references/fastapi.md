# Create Project: FastAPI

Scaffolding data for `new-project fastapi`. Values are literal; `<target>` is the project directory.

- **Init command:** none (FastAPI has no official scaffolder; the template repo is the whole project)
- **Template repo:** `https://github.com/Kahncode/py-fastapi-template.git`
- **Template ref:** `main`
- **Default package manager:** `uv` (the template is built on it: `pyproject.toml` + `uv.lock`)
- **Package manager detection:** run `uv --version`. If missing, install it with `python3 -m pip install --upgrade uv`
  (same bootstrap as the template's `scripts/setup_dev_env.sh`) after asking the user.
- **Post-init:** `uv sync`, then `uv run pre-commit install --install-hooks`, then smoke test
  `uv run python -c "import api.main"`

Notes:

- With no init command, `new-project` skips the init phase and the template is the first commit.
- The template requires Python 3.14+ (`requires-python`). Check `python3 --version` before `uv sync`; uv can fetch a
  matching interpreter.
- The template ships no `AGENTS.md`, so the `init` skill generates one.
- `uv run pytest` needs PostgreSQL (pytest-postgresql); do not use it as the smoke test.
- After scaffolding, rename the project in `pyproject.toml` (`name`, `description`) and in `tests/config.yaml`
  (`app_name`).
- The template README still shows `uvicorn src.main:app`; the real entry point is `api.main:app`.
