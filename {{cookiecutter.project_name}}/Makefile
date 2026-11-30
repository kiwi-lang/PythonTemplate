PROJECT = {{cookiecutter.project_name}}
UI = $(PROJECT)/ui

.PHONY: install dev front back build-ui build test test-changed lint format docs clean

# Python deps (.venv via uv) + UI deps
install:
	uv sync --all-groups
	cd $(UI) && npm install

# API (reload) + UI (HMR) in one terminal, both logs prefixed
dev:
	uv run $(PROJECT) dev

front:
	cd $(UI) && npm run dev

back:
	uv run $(PROJECT) serve --reload

build-ui:
	cd $(UI) && npm install && VITE_API_URL= VITE_BASE_PATH=/ npm run build

build: build-ui
	uv build

test:
	uv run pytest

# Only the tests of the files changed vs BASE (default: HEAD, i.e. uncommitted changes)
BASE ?= HEAD
test-changed:
	uv run python scripts/changed_tests.py $(BASE)

lint:
	uv run ruff check .
	uv run ruff format --check .

format:
	uv run ruff check --fix .
	uv run ruff format .

docs:
	uv run --group docs sphinx-build -W -b html docs docs/_build/html

clean:
	rm -rf dist/ build/ docs/_build
	rm -rf $(PROJECT)/server/static
	find . -type d -name __pycache__ -exec rm -rf {} +
