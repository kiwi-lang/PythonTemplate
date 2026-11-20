"""Tests for {{cookiecutter.project_name}}/cli/db/__init__.py"""

import pytest

from {{cookiecutter.project_name}}.cli import main
from {{cookiecutter.project_name}}.cli.db import ALEMBIC_INI


def test_alembic_ini_exists():
    assert ALEMBIC_INI.is_file()


@pytest.mark.parametrize("argv", [["db", "--help"], ["db", "upgrade", "--help"], ["db", "revision", "--help"]])
def test_db_help(argv):
    assert main(argv) == 0
