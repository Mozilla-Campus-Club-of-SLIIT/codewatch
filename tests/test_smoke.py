from codewatch import __version__
from codewatch.cli import main


def test_version_is_set():
    assert __version__


def test_cli_without_args_returns_zero(capsys):
    assert main([]) == 0
    assert "codewatch" in capsys.readouterr().out


def test_analyze_stub_runs(capsys):
    assert main(["analyze", "example.py"]) == 0
    assert "Not implemented" in capsys.readouterr().out
