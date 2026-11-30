"""Reproducible Windows-only package build and executable smoke test."""

import json
import platform
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(command):
    result = subprocess.run(command, cwd=ROOT, text=True, capture_output=True)
    with (ROOT / "docs/build-windows.log").open("a", encoding="utf-8") as log:
        log.write(f"$ {' '.join(map(str, command))}\n{result.stdout}{result.stderr}\n")
    if result.returncode:
        print(result.stdout, result.stderr)
        raise SystemExit(result.returncode)


def main():
    if sys.platform != "win32":
        raise SystemExit("Run this script with Windows Python 3.14.")
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs/build-windows.log").write_text("", encoding="utf-8")
    # uv is provisioned from the Windows interpreter when absent.
    if not shutil.which("uv"):
        subprocess.run([sys.executable, "-m", "pip", "install", "uv"], check=True)
    run(["uv", "sync", "--locked", "--all-groups", "--python", sys.executable])
    run(["uv", "run", "pytest", "-q"])
    run(["uv", "run", "ruff", "check"])
    run(["uv", "run", "ruff", "format", "--check"])
    python = str(ROOT / ".venv/Scripts/python.exe")
    run(
        [
            python,
            "-m",
            "PyInstaller",
            "--noconfirm",
            "--clean",
            "--onefile",
            "--windowed",
            "--name",
            "PyCalc",
            "--icon",
            "assets/pycalc.ico",
            "--collect-all",
            "customtkinter",
            "--collect-data",
            "pycalc",
            "--paths",
            "src",
            "src/pycalc/__main__.py",
        ]
    )
    run([python, "scripts/smoke_windows.py", "dist/PyCalc.exe"])
    evidence = json.loads((ROOT / "docs/build-windows.json").read_text())
    evidence["python"] = platform.python_version()
    evidence["platform"] = platform.platform()
    evidence["build_command"] = "bash scripts/build-windows.sh"
    (ROOT / "docs/build-windows.json").write_text(
        json.dumps(evidence, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(evidence, indent=2))


if __name__ == "__main__":
    main()
