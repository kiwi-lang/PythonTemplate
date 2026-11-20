"""Print the installed version."""

from argklass.command import Command


class Version(Command):
    """Print the installed version."""

    name: str = "version"

    def execute(self, args):
        from {{cookiecutter.project_name}} import __version__

        print(__version__)


COMMANDS = Version
