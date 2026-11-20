"""Database management (alembic migrations)."""

from pathlib import Path

from argklass.command import ParentCommand

ALEMBIC_INI = Path(__file__).resolve().parents[2] / "alembic" / "alembic.ini"


def alembic_config():
    from alembic.config import Config

    return Config(str(ALEMBIC_INI))


class Db(ParentCommand):
    """Database management (alembic migrations)."""

    name: str = "db"


COMMANDS = Db
