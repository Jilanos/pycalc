"""Exercise real widgets with a hidden root; requires Tk and a display."""

import time

import pytest

pytest.importorskip("tkinter")
import tkinter as tk  # noqa: E402

from pycalc.storage import Store  # noqa: E402
from pycalc.ui import Calculator  # noqa: E402


@pytest.fixture
def app(tmp_path):
    try:
        window = Calculator(store=Store(tmp_path))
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


def test_history_and_settings_across_restart(app):
    submit(app, "voltage = 48")
    wait(app)
    app.input.insert("1.0", "draft")
    assert app.recall(-1) == "break"
    assert app.input.get("1.0", "end-1c") == "voltage = 48"
    app.recall(1)
    assert app.input.get("1.0", "end-1c") == "draft"
    app.deiconify()
    app.update()
    app.geometry("600x700+50+60")
    app.topmost.set(True)
    app.apply_topmost()
    app.update()
    saved_geometry = app.geometry()
    assert saved_geometry.startswith("600x700")
    app.store.save_settings(saved_geometry, app.topmost.get())
    other = Calculator(store=app.store)
    other.withdraw()
    try:
        assert other.history.entries == ["voltage = 48"]
        assert other.topmost.get()
        assert saved_geometry == app.store.load_settings()["geometry"]
        assert "NameError" in other.session.push("voltage").error
    finally:
        other.close()


def test_theme_click_keyboard_and_restart(app):
    assert app.theme.get() == "dark"
    app.theme_switch.invoke()
    assert app.theme.get() == "light"
    assert app.output._textbox.tag_cget("error", "foreground") == "#b42323"
    app.deiconify()
    app.update()
    app.theme_switch._canvas.focus_force()
    app.update()
    app.theme_switch._canvas.event_generate("<space>")
    app.update()
    assert app.theme.get() == "dark"
    app.theme_switch.toggle()
    app.store.save_settings("420x560+0+0", False, app.theme.get())
    other = Calculator(store=app.store)
    try:
        assert other.theme.get() == "light"
    finally:
        other.close()


@pytest.mark.parametrize("scale", [1.0, 1.5])
def test_theme_image_has_resolution_for_dpi(app, scale):
    import customtkinter as ctk

    try:
        ctk.set_widget_scaling(scale)
        app.update()
        image = app.theme_switch.track_image
        assert image.cget("size") == (72, 34)
        for mode in ("light_image", "dark_image"):
            assert image.cget(mode).width >= 72 * scale
        assert app.theme_switch.cget("text") == ""
    finally:
        ctk.set_widget_scaling(1.0)


def test_commands_cached_sections_insert_and_toggle(app):
    app.deiconify()
    app.geometry("420x560")
    app.update()
    app.help_button.invoke()
    app.update()
    panel = app.help_panel
    assert app.help_visible
    assert app.geometry().startswith("770x560")
    assert app.help_button.cget("text") == "Usual commands"
    assert not hasattr(app, "help_search")
    assert len(panel.cards) == 39
    assert [s["open"] for s in panel.sections] == [True] + [False] * 10
    section = panel.sections[1]
    panel.toggle_section(section)
    app.update()
    assert panel.canvas.itemcget(section["cards"][0]["background"], "state") == "normal"
    card = section["cards"][0]
    x, y, _, _ = card["bounds"]
    scale = panel._get_widget_scaling()
    total = float(panel.canvas.cget("scrollregion").split()[3])
    panel.canvas.yview_moveto((y - 20) * scale / total)
    app.update()
    panel.canvas.event_generate(
        "<Button-1>",
        x=round((x + 12) * scale),
        y=round((y + 12) * scale - panel.canvas.canvasy(0)),
    )
    assert app.input.get("1.0", "end-1c") == "sqrt(81)"
    app.busy = True
    app.insert_help({"example": "ignored"})
    assert app.input.get("1.0", "end-1c") == "sqrt(81)"
    app.busy = False
    identities = [tuple(card["texts"]) for card in panel.cards]
    app.event_generate("<F1>")
    app.update()
    assert not app.help_visible
    assert app.geometry().startswith("420x560")
    app.help_button.invoke()
    app.update()
    assert app.help_panel is panel
    assert [tuple(card["texts"]) for card in panel.cards] == identities
    assert section["open"]
    app.geometry("1120x560")
    app.update()
    assert panel.columns == 2
    for card in panel.sections[0]["cards"]:
        assert (
            card["bounds"][2]
            <= panel.canvas.winfo_width() / panel._get_widget_scaling()
        )
    app.theme.set("light")
    app.apply_theme()
    assert panel.canvas.itemcget(panel.cards[0]["texts"][0], "fill") == "#243247"


def test_tonal_actions_layout_focus_tooltip_and_stop(app):
    app.deiconify()
    app.geometry("420x560")
    app.update()
    assert app.action_columns == 2
    for button in app.action_buttons:
        assert button.cget("corner_radius") == 8
        assert button.cget("border_width") == 0
        assert button.cget("fg_color") != "transparent"
        assert button.winfo_x() + button.winfo_width() <= app.controls.winfo_width()
        button.focus_in()
        assert button.cget("border_width") == 2
        button.show_tooltip()
        assert button.tooltip_window is not None
        button.focus_out()
        assert button.tooltip_window is None
        assert button.cget("border_width") == 0
    assert app.copy_button.cget("fg_color") != app.clear_button.cget("fg_color")
    assert app.stop_button.cget("state") == "disabled"
    assert app.stop_button.cget("fg_color") != app.stop_button.fill
    submit(app, "__import__('time').sleep(1)")
    assert app.stop_button.cget("state") == "normal"
    assert app.stop_button.cget("fg_color") == app.stop_button.fill
    app.after(100, app.stop_button.activate)
    wait(app)
    assert "KeyboardInterrupt" in app.output.get("1.0", "end")
    assert app.stop_button.cget("state") == "disabled"
    app.clear_button.activate()
    assert not app.output.get("1.0", "end").strip()
    app.geometry("700x560")
    app.update()
    assert app.action_columns == 4
    assert (
        max(b.winfo_width() for b in app.action_buttons)
        - min(b.winfo_width() for b in app.action_buttons)
        <= 1
    )


def test_commands_keyboard_and_cached_drawing(app):
    app.deiconify()
    app.update()
    app.toggle_help()
    app.update()
    panel = app.help_panel
    items = panel.canvas.find_all()
    panel.canvas.focus_force()
    app.update()
    panel.canvas.event_generate("<space>")
    assert not panel.sections[0]["open"]
    panel.canvas.event_generate("<Down>")
    panel.canvas.event_generate("<Return>")
    assert panel.sections[1]["open"]
    panel.canvas.event_generate("<Down>")
    panel.canvas.event_generate("<Return>")
    assert app.input.get("1.0", "end-1c") == "sqrt(81)"
    assert panel.canvas.find_all() == items


def test_bottom_bar_fits_and_closed_panel_settings(app):
    import tkinter.font as font

    app.deiconify()
    app.geometry("420x560")
    app.update()
    assert app.status.master is app.top_switch.master is app.bottom_bar
    assert abs(app.status.winfo_y() - app.top_switch.winfo_y()) < 4
    actual_font = font.Font(root=app, font=app.status._label.cget("font"))
    assert actual_font.measure(app.status.cget("text")) <= app.status.winfo_width()
    app.toggle_help()
    app.update()
    assert app.closed_panel_geometry().startswith("420x560")
    app.toggle_help()
    app.update()
    assert app.help_panel.winfo_x() >= app.winfo_width()
