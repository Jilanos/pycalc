"""Exercise real widgets with a hidden root; requires Tk and a display."""

import time

import pytest

pytest.importorskip("tkinter")
import tkinter as tk  # noqa: E402

from pycalc.ui import Calculator  # noqa: E402


@pytest.fixture
def app():
    try:
        window = Calculator()
    except tk.TclError as exc:
        pytest.skip(f"Tk display unavailable: {exc}")
    window.withdraw()
    window.update()
    yield window
    window.close()


def submit(app, source):
    app.input.insert("1.0", source)
    app.on_enter()


def wait(app):
    deadline = time.monotonic() + 8
    while app.busy and time.monotonic() < deadline:
        app.update()
        time.sleep(0.01)
    assert not app.busy


def test_controls_and_blocks(app):
    submit(app, "6*7")
    wait(app)
    assert "42" in app.output.get("1.0", "end")
    app.copy_button.invoke()
    assert app.clipboard_get() == "42"
    app.top_switch.toggle()
    assert app.attributes("-topmost")
    app.clear_button.invoke()
    assert app.output.get("1.0", "end").strip() == ""
    submit(app, "for i in range(2):")
    wait(app)
    assert app.prompt.cget("text") == "..."
    submit(app, "    print(i)")
    wait(app)
    submit(app, "")
    wait(app)
    assert "0\n1\n" in app.output.get("1.0", "end")
    submit(app, "1/0")
    wait(app)
    assert "ZeroDivisionError" in app.output.get("1.0", "end")
    app.reset_button.invoke()
    assert app.session.last_result is None
    app.on_newline()
    assert app.input.get("1.0", "end-1c") == "\n"


def test_responsive_during_three_second_computation(app):
    submit(app, "__import__('time').sleep(3)")
    ticks = []
    app.after(50, lambda: ticks.append(time.monotonic()))
    start = time.monotonic()
    while time.monotonic() - start < 0.2:
        app.update()
        time.sleep(0.01)
    assert ticks and app.busy
    wait(app)
    assert app.status.cget("text").startswith("Ready")
