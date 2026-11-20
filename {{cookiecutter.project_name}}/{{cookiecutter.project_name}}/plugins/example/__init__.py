"""Example plugin — its commands are discovered automatically by the CLI.

Third party packages can ship ``{{cookiecutter.project_name}}.plugins.<name>`` modules
that define ``COMMANDS`` to extend the CLI.
"""

from dataclasses import dataclass

from argklass.command import Command


class Hello(Command):
    """Say hello (example plugin command)."""

    name: str = "hello"

    @dataclass
    class Arguments:
        who: str = "world"  # Who to greet

    def execute(self, args):
        print(f"Hello, {args.who}!")


COMMANDS = Hello
