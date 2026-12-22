import platform

from src.pyversion import print_python_version, python_version


def test_python_version() -> None:
    assert python_version() == platform.python_version()


def test_print_python_version(capsys) -> None:
    version = print_python_version()
    assert capsys.readouterr().out == f"Python {platform.python_version()}\n"
    assert version == platform.python_version()
