import platform


def python_version() -> str:
    return platform.python_version()


def print_python_version() -> str:
    version = python_version()
    print(f"Python {version}")
    return version


if __name__ == "__main__":
    print_python_version()
