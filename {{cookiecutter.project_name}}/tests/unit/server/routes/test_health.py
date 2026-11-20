"""Tests for {{cookiecutter.project_name}}/server/routes/health.py"""

from {{cookiecutter.project_name}} import __version__


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_version(client):
    response = client.get("/version")
    assert response.status_code == 200
    assert response.json() == {"version": __version__}
