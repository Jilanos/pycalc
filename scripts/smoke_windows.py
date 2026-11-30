"""Smoke the frozen app with Python removed from PATH, recording real timings."""

import ctypes
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import time
from ctypes import wintypes
from pathlib import Path


def windows():
    user32 = ctypes.windll.user32
    handles = []
    callback_type = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)

    @callback_type
    def visit(handle, _):
        if user32.IsWindowVisible(handle):
            title = ctypes.create_unicode_buffer(256)
            user32.GetWindowTextW(handle, title, 256)
            if title.value == "PyCalc":
                handles.append(handle)
        return True

    user32.EnumWindows(visit, 0)
    return handles


def main():
    exe = Path(sys.argv[1]).resolve()
    root = Path(__file__).resolve().parents[1]
    env = os.environ.copy()
    system_root = os.environ["SystemRoot"]
    env["PATH"] = os.pathsep.join([str(Path(system_root) / "System32"), system_root])
    with tempfile.TemporaryDirectory(prefix="pycalc-smoke-") as directory:
        env["APPDATA"] = directory
        output = Path(directory) / "result.txt"
        start = time.perf_counter()
        result = subprocess.run(
            [str(exe), "--eval", "sqrt(2)*pi", "--output", str(output)],
            env=env,
            cwd=directory,
            timeout=30,
            capture_output=True,
        )
        eval_seconds = time.perf_counter() - start
        assert result.returncode == 0, result.stderr
        assert result.stdout.decode("utf-8").strip() == "4.442882938158366"
        assert output.read_text(encoding="utf-8").strip() == "4.442882938158366"
        result = subprocess.run(
            [str(exe), "--eval", "1/0", "--output", str(output)],
            env=env,
            cwd=directory,
            timeout=30,
            capture_output=True,
        )
        assert result.returncode == 1
        assert "ZeroDivisionError" in output.read_text(encoding="utf-8")
        before = set(windows())
        start = time.perf_counter()
        process = subprocess.Popen([str(exe)], env=env, cwd=directory)
        handle = None
        try:
            while time.perf_counter() - start < 30:
                assert process.poll() is None, "GUI exited before becoming visible"
                new = set(windows()) - before
                if new:
                    handle = new.pop()
                    break
                time.sleep(0.02)
            assert handle, "GUI window did not appear within 30 seconds"
            gui_seconds = time.perf_counter() - start
            # Only the newly created window receives the close request.
            ctypes.windll.user32.PostMessageW(handle, 0x0010, 0, 0)
            process.wait(timeout=15)
            assert process.returncode == 0
            assert (Path(directory) / "PyCalc/settings.json").exists()
        finally:
            if process.poll() is None:
                subprocess.run(
                    ["taskkill", "/PID", str(process.pid), "/T", "/F"],
                    capture_output=True,
                )
        evidence = {
            "exe": "dist/PyCalc.exe",
            "size_bytes": exe.stat().st_size,
            "size_mib": round(exe.stat().st_size / 1024**2, 2),
            "sha256": hashlib.sha256(exe.read_bytes()).hexdigest(),
            "eval_start_to_exit_seconds": round(eval_seconds, 3),
            "gui_visible_seconds": round(gui_seconds, 3),
            "smoke_expression": "sqrt(2)*pi",
            "smoke_result": "4.442882938158366",
            "error_exit_test": "passed (ZeroDivisionError, exit 1)",
            "gui_start_and_close": "passed",
            "python_on_path": False,
            "measurement": "single local run; onefile extraction included",
        }
        (root / "docs/build-windows.json").write_text(
            json.dumps(evidence, indent=2) + "\n", encoding="utf-8"
        )
        print(json.dumps(evidence, indent=2))


if __name__ == "__main__":
    main()
