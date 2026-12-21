import subprocess

import pytest

from src import ug_version as mod


def test_get_ug_version_returns_stripped_output(monkeypatch: pytest.MonkeyPatch) -> None:
    def fake_run(cmd, **kwargs):
        assert cmd == ["ug", "--version"]
        return subprocess.CompletedProcess(cmd, 0, stdout="0.2.3\n", stderr="")

    monkeypatch.setattr(mod.shutil, "which", lambda name: "/usr/bin/ug")
    monkeypatch.setattr(mod.subprocess, "run", fake_run)
    assert mod.get_ug_version() == "0.2.3"


def test_print_ug_version_prints(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.setattr(mod, "get_ug_version", lambda: "0.2.3")
    assert mod.print_ug_version() == "0.2.3"
    assert capsys.readouterr().out == "ug version: 0.2.3\n"


def test_get_ug_version_missing_binary(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(mod.shutil, "which", lambda name: None)
    with pytest.raises(FileNotFoundError):
        mod.get_ug_version()
