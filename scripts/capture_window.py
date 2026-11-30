"""Capture the actual Windows calculator using PrintWindow."""

import argparse
import ctypes
import subprocess
import tempfile
import time
from pathlib import Path

import customtkinter as ctk
from PIL import Image

from pycalc.storage import Store
from pycalc.ui import Calculator

parser = argparse.ArgumentParser()
parser.add_argument("--theme", choices=("light", "dark"), default="dark")
parser.add_argument("--help-panel", action="store_true")
parser.add_argument("--output", default="docs/pycalc-windows.png")
parser.add_argument("--scale", type=float, choices=(1.0, 1.5))
parser.add_argument("--width", type=int, default=420)
parser.add_argument("--panel-width", type=int, default=350)
parser.add_argument("--running", action="store_true")
args = parser.parse_args()
if args.scale:
    # Reproducible physical 100/150% captures, independent of the host monitor.
    ctypes.windll.shcore.SetProcessDpiAwareness(2)
    ctk.deactivate_automatic_dpi_awareness()
    ctk.set_widget_scaling(args.scale)
    ctk.set_window_scaling(args.scale)
temporary = tempfile.TemporaryDirectory(prefix="pycalc-capture-")
app = Calculator(store=Store(temporary.name))
capture_errors = []


def fail(error):
    capture_errors.append(error)
    app.close()


app.report_callback_exception = lambda kind, error, traceback: fail(error)
app.theme.set(args.theme)
app.apply_theme()
app.geometry(f"{args.width}x560+20+20")
app.append(">>> sqrt(2)*pi\n", "input")
app.append("4.442882938158366\n", "result")
app.append(">>> voltage = 48\n>>> current = 12.5\n>>> voltage * current\n", "input")
app.append("600.0\n", "result")
app.append(">>> 1 / 0\n", "input")
app.append("ZeroDivisionError: division by zero\n", "error")


def capture():
    # Windows may have iconified the window while a background run was active.
    if app.state() == "iconic":
        app.deiconify()
        app.after(300, capture)
        return
    app.lift()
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
    started = time.monotonic()

    def finished():
        if process.poll() is None:
            if time.monotonic() - started > 20:
                process.kill()
                fail(TimeoutError("Window capture exceeded 20 seconds"))
            else:
                app.after(100, finished)
        else:
            if process.returncode:
                fail(RuntimeError("Window capture failed"))
                return
            with Image.open(root / args.output) as picture:
                scale = app._get_window_scaling()
                width = args.width + (args.panel_width if args.help_panel else 0)
                expected = (round(width * scale), round(560 * scale))
                if picture.size != expected:
                    fail(RuntimeError("Capture contains a minimized or cropped window"))
                    return
                if any(
                    picture.getpixel((x, picture.height // 2))[:3] == (0, 0, 0)
                    for x in (0, picture.width - 1)
                ):
                    fail(RuntimeError("Capture contains a black side band"))
                    return
            app.close()

    app.after(100, finished)


def prepare():
    app.deiconify()
    app.state("normal")
    if args.help_panel:
        app.toggle_help()
        app.geometry(f"{args.width + args.panel_width}x560+20+20")
    if args.running:
        app.input.insert("1.0", "__import__('time').sleep(4)")
        app.on_enter()
    app.after(1500, capture)


app.after(500, prepare)
app.mainloop()
temporary.cleanup()
if capture_errors:
    raise capture_errors[0]
