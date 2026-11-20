"""Apply migrations."""

from dataclasses import dataclass

from argklass.command import Command


class Upgrade(Command):
    """Upgrade the database to a revision (default: latest)."""

    name: str = "upgrade"

    @dataclass
    class Arguments:
        revision: str = "head"  # Target revision

    def execute(self, args):
        from alembic import command

        from . import alembic_config

        command.upgrade(alembic_config(), args.revision)


COMMANDS = Upgrade
