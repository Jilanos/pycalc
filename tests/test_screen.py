"""Saved window positions on monitors that are gone."""

from pycalc.screen import GRAB_HEIGHT, onscreen_geometry, virtual_root_check
from pycalc.storage import Store


class FakeWindow:
    def winfo_screenwidth(self):
        return 1920

    def winfo_screenheight(self):
        return 1080

    def winfo_vrootx(self):
        return 0

    def winfo_vrooty(self):
        return 0

    def winfo_vrootwidth(self):
        return 1920

    def winfo_vrootheight(self):
        return 1080


def primary_only(x0, y0, x1, y1):
    return x0 < 1920 and x1 > 0 and y0 < 1080 and y1 > 0


def test_position_on_a_removed_monitor_is_dropped():
    window = FakeWindow()
    assert onscreen_geometry("600x700+2100+50", window, primary_only) == "600x700"
    assert onscreen_geometry("600x700+-1500+50", window, primary_only) == "600x700"
    assert onscreen_geometry("600x700+50+-900", window, primary_only) == "600x700"


def test_position_on_a_connected_monitor_is_kept():
    window = FakeWindow()
    assert onscreen_geometry("600x700+50+60", window, primary_only) == "600x700+50+60"
    # Partly off the right edge but the title bar is still reachable.
    assert (
        onscreen_geometry("600x700+1700+60", window, primary_only) == "600x700+1700+60"
    )
    # "-40" counts from the right edge of the screen.
    assert onscreen_geometry("600x700-40+50", window, primary_only) == "600x700-40+50"
    assert onscreen_geometry("420x560", window, primary_only) == "420x560"


def test_title_bar_rectangle_is_checked():
    seen = []

    def record(*rect):
        seen.append(rect)
        return True

    onscreen_geometry("600x700+10+20", FakeWindow(), record)
    assert seen == [(10, 20, 610, 20 + GRAB_HEIGHT)]


def test_virtual_root_fallback():
    visible = virtual_root_check(FakeWindow())
    assert visible(50, 60, 650, 92)
    assert not visible(2100, 50, 2700, 82)


def test_left_monitor_position_survives_reload(tmp_path):
    store = Store(tmp_path)
    store.save_settings("600x700+-1500+50", False)
    assert store.load_settings()["geometry"] == "600x700+-1500+50"


def test_windows_monitor_lookup():
    import sys

    import pytest

    if sys.platform != "win32":
        pytest.skip("Windows monitor API")
    from pycalc.screen import windows_rect_visible

    assert windows_rect_visible(10, 10, 300, 10 + GRAB_HEIGHT)
    assert not windows_rect_visible(40000, 40000, 40600, 40000 + GRAB_HEIGHT)
