"""Check that the installed package can start without a display."""

import os
import subprocess
import sys


def test_module_entry_point(tmp_path):
    """Exercise src-layout installation outside the repository directory."""
    env = os.environ.copy()
    env.pop("PYTHONPATH", None)
    result = subprocess.run(
        [sys.executable, "-m", "pycalc", "--eval", "sqrt(2)*pi"],
        cwd=tmp_path,
        env=env,
        capture_output=True,
        text=True,
        timeout=10,
    )
    assert result.returncode == 0, result.stderr
    assert result.stdout == "4.442882938158366\n"
    assert result.stderr == ""


def test_headless_file_output_and_error_exit(tmp_path):
    output = tmp_path / "result.txt"
    result = subprocess.run(
        [sys.executable, "-m", "pycalc", "--eval", "1/0", "--output", str(output)],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        timeout=10,
    )
    assert result.returncode == 1
    assert "ZeroDivisionError" in result.stderr
    assert "ZeroDivisionError" in output.read_text(encoding="utf-8")
