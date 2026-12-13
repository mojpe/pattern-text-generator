import subprocess
import sys

import pytest

from pattern_generator.cli import main


def test_cli_module_entry_point():
    result = subprocess.run(
        [sys.executable, "-m", "pattern_generator.cli", "STS", "4"],
        capture_output=True,
        text=True,
        check=True,
    )

    assert result.stdout == "Soft, tough, soft and soft.\n"
    assert result.stderr == ""


def test_cli_prints_sentence(capsys):
    main(["STS", "4"])

    captured = capsys.readouterr()
    assert captured.out == "Soft, tough, soft and soft.\n"
    assert captured.err == ""


def test_cli_rejects_invalid_pattern(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["STX", "2"])

    assert exc.value.code == 2
    assert "only S and T" in capsys.readouterr().err


def test_cli_rejects_non_positive_count(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["STS", "0"])

    assert exc.value.code == 2
    assert "must be positive" in capsys.readouterr().err


def test_cli_rejects_non_numeric_count(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["STS", "many"])

    assert exc.value.code == 2
    assert "invalid int value" in capsys.readouterr().err
