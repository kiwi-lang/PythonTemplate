Python Template
===============

Cookiecutter template for a Python package with a CLI, a FastAPI backend and a React UI,
managed with [uv](https://docs.astral.sh/uv/).

```bash
uvx cookiecutter https://github.com/kiwi-lang/PythonTemplate
cd myproject
git init && git add -A && git commit -m "init"
make install
```

## Features

* **uv** for environments, locking (`uv.lock`), dependency groups (PEP 735) and building
* **hatchling + hatch-vcs**: the version comes from git tags (`v1.2.3`)
* **argklass** CLI, commands auto-discovered from `cli/` and from `plugins/`
* FastAPI + SQLAlchemy 2 + Alembic (`myproject db upgrade`)
* React + Vite + TypeScript + Chakra UI, bundled in the wheel
* **ruff** for lint + format, pre-commit hooks, LF line endings enforced
* pytest, with `tests/unit` mirroring the package and `make test-changed`
* Sphinx docs (furo + MyST markdown), Read the Docs config
* `AGENTS.md` / `CLAUDE.md` for coding agents
* GitHub Actions: tests, and PyPI publishing on tag via Trusted Publishing

## Updating Node / Python

`node_version` (Node LTS major) and `python_version` (minimum Python) are cookiecutter
variables in `cookiecutter.json`: bump them there. Generated projects read Node from
`ui/.nvmrc` (CI included) and Python from `.python-version`.

## Layout

```
myproject
├── .github/workflows
│   ├── test.yml              # ruff + pytest matrix + UI build
│   └── build.yml             # on tag v*: build UI + uv build + publish to PyPI
├── docs/                     # Sphinx (conf.py, index.md, api.rst)
├── scripts/changed_tests.py  # make test-changed
├── tests/
│   ├── unit/                 # mirrors myproject/
│   ├── integration/
│   └── end2end/
├── myproject/
│   ├── cli/                  # argklass commands, one per module
│   ├── server/               # FastAPI app
│   ├── alembic/              # migrations
│   ├── plugins/              # namespace package, third party commands
│   ├── data/                 # bundled data
│   └── ui/                   # React app
├── AGENTS.md  CLAUDE.md
├── Makefile
├── pyproject.toml
└── .python-version  .gitattributes  .editorconfig  .pre-commit-config.yaml  .readthedocs.yaml
```

## Publishing to PyPI

Uses [Trusted Publishing](https://docs.pypi.org/trusted-publishers/), no token or secret:

1. On pypi.org, add a (pending) publisher: your repository, workflow `build.yml`, environment `pypi`
2. In GitHub, create the `pypi` environment (Settings > Environments)
3. `git tag v0.1.0 && git push origin v0.1.0`
