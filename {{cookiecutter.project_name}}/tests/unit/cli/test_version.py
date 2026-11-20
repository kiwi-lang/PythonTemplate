"""Tests for {{cookiecutter.project_name}}/cli/version.py"""

from {{cookiecutter.project_name}} import __version__
from {{cookiecutter.project_name}}.cli import main


def test_version(capsys):
    assert main(["version"]) == 0
    assert capsys.readouterr().out.strip() == __version__
