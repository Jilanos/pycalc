"""Keep a restored window on a connected monitor."""

import re
import sys

POSITION = re.compile(r"(\d+)x(\d+)([+-])(-?\d+)([+-])(-?\d+)\Z")
# Part of the title bar that must stay reachable to drag the window back.
GRAB_HEIGHT = 32


def windows_rect_visible(left, top, right, bottom):
    import ctypes
    from ctypes import wintypes

    rect = wintypes.RECT(left, top, right, bottom)
    monitor_defaulttonull = 0
    user32 = ctypes.windll.user32
    user32.MonitorFromRect.restype = wintypes.HMONITOR
    return bool(user32.MonitorFromRect(ctypes.byref(rect), monitor_defaulttonull))


def onscreen_geometry(geometry, window, rect_visible=None):
    """Drop the saved position when its title bar is on no connected monitor."""
    match = POSITION.fullmatch(geometry)
    if not match:
        return geometry
    width, height = int(match[1]), int(match[2])
    size = f"{width}x{height}"
    x, y = int(match[4]), int(match[6])
    if match[3] == "-":
        x = window.winfo_screenwidth() - width - x
    if match[5] == "-":
        y = window.winfo_screenheight() - height - y
    if rect_visible is None:
        if sys.platform == "win32":
            rect_visible = windows_rect_visible
        else:
            rect_visible = virtual_root_check(window)
    return geometry if rect_visible(x, y, x + width, y + GRAB_HEIGHT) else size


def virtual_root_check(window):
    left, top = window.winfo_vrootx(), window.winfo_vrooty()
    right = left + max(window.winfo_vrootwidth(), window.winfo_screenwidth())
    bottom = top + max(window.winfo_vrootheight(), window.winfo_screenheight())

    def visible(x0, y0, x1, y1):
        return x0 < right and x1 > left and y0 < bottom and y1 > top

    return visible
