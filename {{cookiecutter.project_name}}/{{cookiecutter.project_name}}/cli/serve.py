"""Start the web server."""

from dataclasses import dataclass

from argklass.command import Command


class Serve(Command):
    """Start the API server (and the bundled UI if it was built)."""

    name: str = "serve"

    @dataclass
    class Arguments:
        host: str = "0.0.0.0"  # Interface to bind
        port: int = 5001  # Port to listen on
        reload: bool = False  # Restart the server when the code changes

    def execute(self, args):
        from {{cookiecutter.project_name}}.server.run import main

        return main(host=args.host, port=args.port, reload=args.reload)


COMMANDS = Serve
