import shutil
import subprocess


def get_ug_version() -> str:
    """Return the version reported by the `ug` CLI (`ug --version`)."""
    if shutil.which("ug") is None:
        raise FileNotFoundError("`ug` executable not found on PATH")
    result = subprocess.run(["ug", "--version"], capture_output=True, text=True, check=True)
    return result.stdout.strip()


def print_ug_version() -> str:
    """Print the `ug` version and return it."""
    version = get_ug_version()
    print(f"ug version: {version}")
    return version


if __name__ == "__main__":
    print_ug_version()
