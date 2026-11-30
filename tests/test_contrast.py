"""Check actual widget palettes against WCAG AA for normal-sized text."""

import pytest
from test_ui import app  # noqa: F401


def luminance(color):
    rgb = [int(color[i : i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in rgb]
    return sum(
        v * weight for v, weight in zip(linear, (0.2126, 0.7152, 0.0722), strict=True)
    )


def contrast(foreground, background):
    values = sorted([luminance(foreground), luminance(background)])
    return (values[1] + 0.05) / (values[0] + 0.05)


@pytest.mark.parametrize("theme,index", [("light", 0), ("dark", 1)])
def test_enabled_text_contrast(app, theme, index):  # noqa: F811
    app.theme.set(theme)
    app.apply_theme()
    for button in (*app.action_buttons, app.help_button):
        button.configure(state="normal")
        text = button.cget("text_color")[index]
        for attr in ("fg_color", "hover_color"):
            assert contrast(text, button.cget(attr)[index]) >= 4.5
    assert (
        contrast(app.input.cget("text_color")[index], app.input.cget("fg_color")[index])
        >= 4.5
    )
    for tag in ("input", "result", "error"):
        text = app.output._textbox.tag_cget(tag, "foreground")
        assert contrast(text, app.output.cget("fg_color")[index]) >= 4.5
    assert (
        contrast(app.status.cget("text_color")[index], app.cget("fg_color")[index])
        >= 4.5
    )
