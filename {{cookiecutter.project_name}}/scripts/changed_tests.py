"""Run only the tests matching the source files changed in git (fast local iteration).

Convention: ``tests/unit`` mirrors the package::

    {{cookiecutter.project_name}}/a/b.py         -> tests/unit/a/test_b.py
    {{cookiecutter.project_name}}/a/__init__.py  -> tests/unit/a/test_init.py

Changed test files are run as-is. CI always runs the full suite.

Usage: uv run python scripts/changed_tests.py [BASE_REF] [-- extra pytest args]
"""

import subprocess
import sys
from pathlib import Path

PACKAGE = "{{cookiecutter.project_name}}"
ROOT = Path(__file__).resolve().parent.parent


def git_lines(*args: str) -> list[str]:
    out = subprocess.run(["git", *args], cwd=ROOT, check=True, capture_output=True, text=True).stdout
    return [line for line in out.splitlines() if line]


def changed_files(base: str) -> set[str]:
    files = set(git_lines("diff", "--name-only", base))
    files |= set(git_lines("ls-files", "--others", "--exclude-standard"))
    return files


def test_for(source: str) -> Path | None:
    """Map a changed file to its test file, ``None`` when it is not Python source/test code."""
    path = Path(source)
    if path.suffix != ".py":
        return None
    if path.parts[0] == "tests":
        return path if path.name.startswith("test_") else None
    if path.parts[0] != PACKAGE or "alembic" in path.parts:
        return None
    name = "test_init.py" if path.name == "__init__.py" else f"test_{path.name}"
    return Path("tests", "unit", *path.parts[1:-1], name)


def main(argv: list[str]) -> int:
    extra = []
    if "--" in argv:
        idx = argv.index("--")
        argv, extra = argv[:idx], argv[idx + 1 :]
    base = argv[0] if argv else "HEAD"

    tests, missing = set(), []
    for source in sorted(changed_files(base)):
        test = test_for(source)
        if test is None:
            continue
        if (ROOT / test).is_file():
            tests.add(str(test))
        elif (ROOT / source).is_file():
            missing.append(f"  {source} -> {test}")

    if missing:
        print("No test file for:\n" + "\n".join(missing), flush=True)

    if not tests:
        print("No tests to run for the changed files")
        return 0

    return subprocess.call([sys.executable, "-m", "pytest", *sorted(tests), *extra], cwd=ROOT)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
