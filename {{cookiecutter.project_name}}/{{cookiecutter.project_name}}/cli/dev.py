"""Development: the API with auto-reload and the UI Vite dev server (HMR), from a source checkout.

Both logs are printed in the same terminal, prefixed with ``[api]`` and ``[ui]``.
"""

import os
import shutil
import signal
import subprocess
import sys
import threading
import time
from dataclasses import dataclass
from pathlib import Path

from argklass.command import Command

PACKAGE_DIR = Path(__file__).resolve().parent.parent
UI_DIR = PACKAGE_DIR / "ui"


def _pump(stream, prefix, out):
    """Copy the lines of a child's output, prefixed"""
    for line in iter(stream.readline, ""):
        out.write(f"{prefix} {line}")
        out.flush()
    stream.close()


def api_command(host, port):
    return [
        sys.executable,
        "-m",
        "uvicorn",
        "{{cookiecutter.project_name}}.server.run:entry",
        "--factory",
        "--reload",
        "--reload-dir",
        str(PACKAGE_DIR),
        "--host",
        host,
        "--port",
        str(port),
    ]


def ui_command(npm, host, ui_port):
    return [npm, "run", "dev", "--", "--host", host, "--port", str(ui_port), "--strictPort"]


def child_env(port):
    env = dict(os.environ)
    # the Vite proxy target (vite.config.ts), the API is always reached locally
    env["DEV_API_URL"] = f"http://localhost:{port}"
    env["PYTHONUNBUFFERED"] = "1"
    return env


def _signal(proc, sig):
    # each child leads its own process group: reach the uvicorn reloader worker and Vite's esbuild too
    try:
        os.killpg(proc.pid, sig)
    except OSError:
        pass


def _stop(procs, timeout=10):
    for proc in procs:
        if proc.poll() is None:
            _signal(proc, signal.SIGINT)
    deadline = time.time() + timeout
    for proc in procs:
        try:
            proc.wait(max(0.1, deadline - time.time()))
        except subprocess.TimeoutExpired:
            _signal(proc, signal.SIGKILL)
            proc.wait()


def run_dev(host="127.0.0.1", port=5001, ui_port=3000, ui_dir=UI_DIR, out=None):
    """Run both children until Ctrl-C or one of them exits; returns the exit code"""
    out = out or sys.stdout
    ui_dir = Path(ui_dir)
    if not (ui_dir / "package.json").is_file():
        print(
            f"dev needs a source checkout: no UI found at {ui_dir}.\n"
            "Clone the repository and install it in editable mode, or use `serve`.",
            file=sys.stderr,
        )
        return 2

    npm = shutil.which("npm")
    if npm is None:
        print("dev needs npm (Node.js) to run the UI dev server", file=sys.stderr)
        return 2

    env = child_env(port)

    if not (ui_dir / "node_modules").is_dir():
        print("[ui] node_modules missing, running npm install", file=out)
        result = subprocess.run([npm, "install"], cwd=ui_dir, env=env)
        if result.returncode != 0:
            print("[ui] npm install failed", file=sys.stderr)
            return result.returncode or 1

    children = [
        ("[api]", api_command(host, port), None),
        ("[ui]", ui_command(npm, host, ui_port), ui_dir),
    ]
    procs = []
    threads = []
    # Ctrl-C only asks to stop: a second one (or the one `uv run` forwards) must not cut the shutdown short
    stop = threading.Event()
    previous = signal.signal(signal.SIGINT, lambda *_: stop.set())
    try:
        for prefix, cmd, cwd in children:
            proc = subprocess.Popen(
                cmd,
                cwd=cwd,
                env=env,
                stdin=subprocess.DEVNULL,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1,
                start_new_session=True,
            )
            procs.append(proc)
            thread = threading.Thread(target=_pump, args=(proc.stdout, prefix, out), daemon=True)
            thread.start()
            threads.append(thread)

        # the UI first: editors (VS Code) offer to open the first URL they see
        print(f"dev: open the UI at http://{host}:{ui_port}", file=out)
        print(f"dev: API on http://{host}:{port} (proxied by the UI dev server under /api)", file=out)
        out.flush()

        while not stop.is_set():
            for (prefix, _, _), proc in zip(children, procs, strict=True):
                code = proc.poll()
                if code is not None:
                    print(f"{prefix} exited with code {code}, stopping", file=sys.stderr)
                    _stop(procs)
                    return code or 1
            time.sleep(0.2)
        _stop(procs)
        return 0
    finally:
        _stop(procs)
        signal.signal(signal.SIGINT, previous)
        for thread in threads:
            thread.join(timeout=1)


class Dev(Command):
    """Development: the API with auto-reload and the UI dev server with hot reload."""

    name: str = "dev"

    @dataclass
    class Arguments:
        host: str = "127.0.0.1"  # Interface to listen on
        port: int = 5001  # API port
        ui_port: int = 3000  # UI dev server port

    def execute(self, args):
        return run_dev(args.host, args.port, args.ui_port)


COMMANDS = Dev
