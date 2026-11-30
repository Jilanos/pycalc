"""Capture the actual Windows calculator using PrintWindow."""

import ctypes
import subprocess
from pathlib import Path

from pycalc.ui import Calculator

app = Calculator()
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
            str(root / "docs/pycalc-windows.png"),
        ],
    )

    def finished():
        if process.poll() is None:
            app.after(100, finished)
        else:
            app.close()

    app.after(100, finished)


app.after(1500, capture)
app.mainloop()
