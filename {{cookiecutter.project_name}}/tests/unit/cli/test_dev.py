"""Tests for {{cookiecutter.project_name}}/cli/dev.py"""

from {{cookiecutter.project_name}}.cli.dev import api_command, child_env, run_dev, ui_command


def test_api_command_reloads_the_factory():
    cmd = api_command("127.0.0.1", 5002)
    assert "{{cookiecutter.project_name}}.server.run:entry" in cmd
    assert "--factory" in cmd and "--reload" in cmd
    assert cmd[-4:] == ["--host", "127.0.0.1", "--port", "5002"]


def test_ui_command_pins_the_port():
    assert ui_command("npm", "127.0.0.1", 3001)[-5:] == ["--host", "127.0.0.1", "--port", "3001", "--strictPort"]


def test_child_env_points_the_proxy_at_the_api():
    assert child_env(5002)["DEV_API_URL"] == "http://localhost:5002"


def test_run_dev_needs_a_ui_checkout(tmp_path, capsys):
    assert run_dev(ui_dir=tmp_path) == 2
    assert "no UI found" in capsys.readouterr().err
