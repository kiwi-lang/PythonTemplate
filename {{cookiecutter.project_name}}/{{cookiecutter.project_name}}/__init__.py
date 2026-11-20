from importlib.metadata import PackageNotFoundError, version
from pkgutil import extend_path

__path__ = extend_path(__path__, __name__)

try:
    __version__ = version("{{cookiecutter.project_name}}")
except PackageNotFoundError:  # running from a source tree that is not installed
    __version__ = "0.0.0"
