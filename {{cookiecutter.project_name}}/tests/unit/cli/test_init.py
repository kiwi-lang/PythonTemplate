"""Tests for {{cookiecutter.project_name}}/cli/__init__.py"""

from {{cookiecutter.project_name}}.cli import discover_commands, main


def test_discover_commands():
    assert {"serve", "version", "db", "hello"} <= set(discover_commands())


def test_help():
    assert main(["--help"]) == 0


def test_no_command():
    assert main([]) == 0
