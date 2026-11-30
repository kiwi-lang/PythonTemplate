# {{cookiecutter.project_name}}

[![PyPI](https://img.shields.io/pypi/v/{{cookiecutter.project_name}}.svg)](https://pypi.org/project/{{cookiecutter.project_name}}/)
[![Python Versions](https://img.shields.io/pypi/pyversions/{{cookiecutter.project_name}}.svg)](https://pypi.org/project/{{cookiecutter.project_name}}/)
[![Tests](https://github.com/{{cookiecutter.github}}/{{cookiecutter.project_name}}/actions/workflows/test.yml/badge.svg)](https://github.com/{{cookiecutter.github}}/{{cookiecutter.project_name}}/actions/workflows/test.yml)

{{cookiecutter.description}}

```bash
pip install {{cookiecutter.project_name}}     # or: uv tool install {{cookiecutter.project_name}}
{{cookiecutter.project_name}} serve
```

## Development

Requires [uv](https://docs.astral.sh/uv/) and Node.js LTS.

```bash
git clone https://github.com/{{cookiecutter.github}}/{{cookiecutter.project_name}}.git
cd {{cookiecutter.project_name}}
make install   # creates ./.venv (uv sync) + npm install

make dev       # UI on :3000 + API on :5001, both logs in one terminal
# or separately: make front (UI) / make back (API)

make test      # pytest
make format    # ruff
uv run {{cookiecutter.project_name}} --help
```

## Release

```bash
git tag v0.1.0 && git push origin v0.1.0   # builds and publishes to PyPI
```

## License

{{cookiecutter.license}}
