"""Command line interface.

Every module inside this package that defines ``COMMANDS`` is a subcommand,
as is every ``{{cookiecutter.project_name}}.plugins.*`` module that defines ``COMMANDS``.
"""

from __future__ import annotations

import argparse
import sys

from argklass.argformat import HelpAction, HelpActionException
from argklass.command import ParentCommand
from argklass.parallel import shutdown
from argklass.plugin import discover_module_commands, with_cache_location


def discover_commands():
    import {{cookiecutter.project_name}}.cli
    import {{cookiecutter.project_name}}.plugins

    return discover_module_commands(
        {{cookiecutter.project_name}}.cli,
        {{cookiecutter.project_name}}.plugins,
    ).found_commands


def build_parser(commands):
    parser = argparse.ArgumentParser(
        prog="{{cookiecutter.project_name}}",
        add_help=False,
        description="{{cookiecutter.description}}",
    )
    parser.add_argument("-h", "--help", action=HelpAction, help="show this help message and exit")

    subparsers = parser.add_subparsers(dest="command")

    ParentCommand.dispatch = dict()
    for command in commands.values():
        command.arguments(subparsers)

    return parser


def main(argv=None) -> int:
    """Entry point for the command line interface."""
    import {{cookiecutter.project_name}}

    with with_cache_location({{cookiecutter.project_name}}):
        commands = discover_commands()

        try:
            parser = build_parser(commands)
            parsed_args = parser.parse_args(argv)
        except HelpActionException:
            return 0

    cmd_name = parsed_args.command
    if cmd_name is None:
        parser.print_help()
        return 0

    command = commands.get(cmd_name)
    if command is None:
        print(f"Command `{cmd_name}` not implemented")
        return 1

    returncode = command.execute(parsed_args)
    return returncode if returncode is not None else 0


def main_force(argv=None):
    returncode = main(argv)
    shutdown()
    sys.exit(returncode)


if __name__ == "__main__":
    main_force()
