# {{cookiecutter.project_name}}

> {{cookiecutter.description}}

## Rules for agents

1. **Every task you do should be a CLI command.** If you write code to do something
   (import data, run a migration, compute a report, fix records...) expose it as an
   argklass command so the user can run exactly what you ran:
   `{{cookiecutter.project_name}} <command> [--options]`. Do not leave one-off scripts or inline `python -c`
   snippets as the only way to do a task. Then run it through the CLI yourself.
   See *Adding a CLI command* below.
2. **Run ruff before you finish:** `make format` then `make lint` must pass.
3. **Line endings are always LF (`\n`)**, on every OS and for every file type.
   Never write CRLF. `.gitattributes`, `.editorconfig` and ruff (`line-ending = "lf"`)
   enforce it; do not change those settings.
4. **The virtual environment is `./.venv`** (at the project root). Use it if it exists,
   otherwise create it with `uv sync --all-groups` (Python version from `.python-version`).
   Never create another venv (`venv/`, `.uv/`, `env/`...) or use the system / conda Python.
   Run things through `uv run ...` (which always targets `./.venv`) or `.venv/bin/<tool>`.
5. Use `uv` for everything Python: `uv run ...`, `uv add <pkg>`, `uv add --dev <pkg>`.
   Never `pip install` into the environment and never edit `uv.lock` by hand.
6. **Tests mirror the source tree** (see *Testing*). Add or update the matching test file
   for every module you change. While iterating run `make test-changed`; run the full
   `make test` before you finish (CI always runs everything).

## Testing

`tests/unit/` mirrors the package, one test file per source module:

| Source | Test |
|--------|------|
| `{{cookiecutter.project_name}}/cli/version.py` | `tests/unit/cli/test_version.py` |
| `{{cookiecutter.project_name}}/server/routes/health.py` | `tests/unit/server/routes/test_health.py` |
| `{{cookiecutter.project_name}}/cli/db/__init__.py` | `tests/unit/cli/db/test_init.py` |

- `tests/integration/`: several components together (DB + API, CLI + DB...).
- `tests/end2end/`: the built app as a user sees it.
- Shared fixtures go in `tests/conftest.py` (e.g. `client`, a FastAPI `TestClient`).
- `make test-changed` runs only the tests mapped from files changed vs `HEAD`
  (uncommitted + untracked), plus changed test files, and lists source files that have
  no test yet. `make test-changed BASE=origin/master` compares against a branch instead.
  The mapping lives in `scripts/changed_tests.py`.

## Commands

| Task | Command |
|------|---------|
| Install everything | `make install` (`uv sync --all-groups` + `npm install`) |
| Run backend + frontend (one terminal) | `make dev` / `uv run {{cookiecutter.project_name}} dev` |
| Run backend (:5001, reload) | `make back` / `uv run {{cookiecutter.project_name}} serve --reload` |
| Run frontend (:3000) | `make front` |
| Tests (all) | `make test` |
| Tests (changed files only) | `make test-changed` |
| Lint / format | `make lint` / `make format` |
| Docs | `make docs` |
| Build wheel (with UI) | `make build` |
| DB migrate | `uv run {{cookiecutter.project_name}} db upgrade` |
| New migration | `uv run {{cookiecutter.project_name}} db revision "add users" --autogenerate` |
| List all commands | `uv run {{cookiecutter.project_name}} --help` |

Prerequisites: [uv](https://docs.astral.sh/uv/), Node.js LTS (see `{{cookiecutter.project_name}}/ui/.nvmrc`).
Python environment: `./.venv`, created by `make install` (`uv sync`) if missing.

## Adding a CLI command

Commands are discovered automatically: any module in `{{cookiecutter.project_name}}/cli/` (or in
`{{cookiecutter.project_name}}/plugins/`) that defines `COMMANDS` is registered. One command per module.

```python
# {{cookiecutter.project_name}}/cli/import_data.py
from dataclasses import dataclass

from argklass.command import Command


class ImportData(Command):
    """Import records from a CSV file."""  # shown in --help

    name: str = "import-data"

    @dataclass
    class Arguments:
        path: str  # CSV file to import (no default -> positional argument)
        dry_run: bool = False  # Only print what would be imported

    def execute(self, args):
        from {{cookiecutter.project_name}}.tasks.import_data import run  # keep imports lazy: fast CLI startup

        return run(args.path, dry_run=args.dry_run)


COMMANDS = ImportData
```

- Fields with a default become `--options`, fields without one are positional;
  the trailing `#` comment is the help text.
- Keep the logic in a regular, importable, tested function; the command only parses and calls it.
- Command groups (`{{cookiecutter.project_name}} db upgrade`): make a package whose `__init__.py`
  defines a `ParentCommand` subclass, one module per subcommand (see `cli/db/`).
- Test it via `{{cookiecutter.project_name}}.cli.main(["import-data", "data.csv", "--dry-run"])` (see `tests/unit/cli/`).

## Project Structure

```
{{cookiecutter.project_name}}/                  ← project root (git repo)
├── pyproject.toml                  ← metadata, deps, dependency groups, ruff/pytest config
├── uv.lock                         ← locked deps (commit it)
├── Makefile                        ← dev shortcuts (all go through uv)
├── docs/                           ← Sphinx + MyST (markdown)
├── scripts/changed_tests.py        ← `make test-changed`
├── tests/                          ← pytest; tests/unit mirrors the package
└── {{cookiecutter.project_name}}/                  ← Python package (namespace, pkgutil.extend_path)
    ├── __init__.py                 ← __version__ (from installed metadata)
    ├── cli/                        ← argklass CLI, one command per module
    │   ├── __init__.py             ← discovery + main()
    │   ├── serve.py  dev.py  version.py
    │   └── db/                     ← `db` command group (alembic)
    ├── server/                     ← FastAPI backend
    │   ├── run.py                  ← uvicorn runner + ASGI factory
    │   ├── app.py                  ← create_app(), SPA serving
    │   ├── models.py               ← SQLAlchemy base + engine (DATABASE_URL)
    │   ├── static/                 ← built React app (gitignored, bundled in wheel)
    │   └── routes/                 ← API route modules
    ├── plugins/                    ← namespace package, third parties can add commands
    ├── data/                       ← bundled data files
    ├── alembic/                    ← migrations (driven by `{{cookiecutter.project_name}} db ...`)
    └── ui/                         ← React + Vite + TypeScript + Chakra UI
```

## Architecture

| Mode | UI served by | API |
|------|-------------|-----|
| Development | Vite `:3000` | FastAPI `:5001`, Vite proxies `/api` |
| Production (wheel) | FastAPI `server/static/` | same process, `/api` prefix stripped by `_StripApiPrefix` |
| Static (GitHub Pages) | pre-built HTML/JS | pre-generated JSON, no server |

- SPA fallback: non-API routes return `index.html` (HashRouter).
- Database: SQLAlchemy 2.0, SQLite by default, override with `DATABASE_URL`.

## Release

The version comes from git tags (hatch-vcs). To release:

```bash
git tag v1.2.3 && git push origin v1.2.3
```

`.github/workflows/build.yml` builds the UI, builds sdist + wheel with `uv build`, and publishes
to PyPI through Trusted Publishing (no API token).
