"""Capture the actual Windows calculator using PrintWindow."""

import argparse
import ctypes
import subprocess
import tempfile
from pathlib import Path

from pycalc.storage import Store
from pycalc.ui import Calculator

parser = argparse.ArgumentParser()
parser.add_argument("--theme", choices=("light", "dark"), default="dark")
parser.add_argument("--help-panel", action="store_true")
parser.add_argument("--output", default="docs/pycalc-windows.png")
args = parser.parse_args()
temporary = tempfile.TemporaryDirectory(prefix="pycalc-capture-")
app = Calculator(store=Store(temporary.name))
app.theme.set(args.theme)
app.apply_theme()
app.geometry("420x560+100+100")
app.append(">>> sqrt(2)*pi\n", "input")
app.append("4.442882938158366\n", "result")
app.append(">>> voltage = 48\n>>> current = 12.5\n>>> voltage * current\n", "input")
app.append("600.0\n", "result")
app.append(">>> 1 / 0\n", "input")
app.append("ZeroDivisionError: division by zero\n", "error")


def capture():
    handle = ctypes.windll.user32.GetParent(app.winfo_id())
    root = Path(__file__).resolve().parents[1]
    (root / "docs").mkdir(exist_ok=True)
    process = subprocess.Popen(
        [
            "powershell.exe",
            "-NoProfile",
            "-ExecutionPolicy",
            "Bypass",
            "-File",
            str(root / "scripts/capture-window.ps1"),
            "-Handle",
            str(handle),
            "-OutputPath",
            str(root / args.output),
        ],
    )

    def finished():
        if process.poll() is None:
            app.after(100, finished)
        else:
            if process.returncode:
                app.close()
                raise RuntimeError("Window capture failed")
            app.close()

    app.after(100, finished)


def prepare():
    if args.help_panel:
        app.toggle_help()
    app.after(1500, capture)


app.after(500, prepare)
app.mainloop()
temporary.cleanup()
