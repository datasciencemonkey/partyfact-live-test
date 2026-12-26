import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def _run(*args: str) -> subprocess.CompletedProcess[str]:
    # Run as a real process on the host so the test proves the module executes.
    return subprocess.run(
        [sys.executable, "-m", "src.hello", *args],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=True,
    )


def test_hello_world_default() -> None:
    assert _run().stdout == "Hello, world!\n"


def test_hello_world_with_name() -> None:
    assert _run("sandbox").stdout == "Hello, sandbox!\n"
