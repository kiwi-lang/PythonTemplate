"""Sphinx configuration."""

from {{cookiecutter.project_name}} import __version__

project = "{{cookiecutter.project_name}}"
author = "{{cookiecutter.author}}"
copyright = "{{cookiecutter.copyright}}, {{cookiecutter.author}}"
release = __version__
version = ".".join(release.split(".")[:2])

extensions = [
    "myst_parser",
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
    "sphinx.ext.doctest",
]

source_suffix = {".rst": "restructuredtext", ".md": "markdown"}
exclude_patterns = ["_build"]
autodoc_mock_imports = []

html_theme = "furo"
html_static_path = ["_static"]
