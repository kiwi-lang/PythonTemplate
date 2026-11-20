"""Create a new migration."""

from dataclasses import dataclass

from argklass.command import Command


class Revision(Command):
    """Create a new migration script."""

    name: str = "revision"

    @dataclass
    class Arguments:
        message: str  # Short description of the migration
        autogenerate: bool = False  # Diff the models against the database

    def execute(self, args):
        from alembic import command

        from . import alembic_config

        command.revision(alembic_config(), message=args.message, autogenerate=args.autogenerate)


COMMANDS = Revision
