import subprocess
import sys
from pathlib import Path

from src.hello import main


def test_main_prints_hello_world(capsys) -> None:
    main()
    assert capsys.readouterr().out == "Hello World\n"


def test_running_script_prints_hello_world() -> None:
    result = subprocess.run(
        [sys.executable, "-m", "src.hello"], capture_output=True,
        text=True,
        check=True,
        cwd=Path(__file__).resolve().parent.parent,
    )
    assert result.stdout == "Hello World\n"
