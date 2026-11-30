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
