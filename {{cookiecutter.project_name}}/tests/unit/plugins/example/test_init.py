"""Tests for {{cookiecutter.project_name}}/plugins/example/__init__.py"""

from {{cookiecutter.project_name}}.cli import main


def test_hello(capsys):
    assert main(["hello", "--who", "tests"]) == 0
    assert capsys.readouterr().out.strip() == "Hello, tests!"
