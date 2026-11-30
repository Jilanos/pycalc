"""DPI-aware controls with keyboard focus and delayed tooltips."""

import customtkinter as ctk
from PIL import Image, ImageTk

from pycalc.icons import action_icon, theme_track


class WindowImage(ctk.CTkImage):
    """Keep each DPI image in its owning Tcl interpreter, including restarts."""

    def __init__(self, master, **kwargs):
        self.master = master
        self.photos = {}
        super().__init__(**kwargs)

    def create_scaled_photo_image(self, widget_scaling, appearance_mode):
        size = tuple(round(v * widget_scaling) for v in self.cget("size"))
        key = (size, appearance_mode)
        if key not in self.photos:
            source = self.cget(appearance_mode + "_image")
            self.photos[key] = ImageTk.PhotoImage(
                source.resize(size, Image.Resampling.LANCZOS), master=self.master
            )
        return self.photos[key]


class ThemeSlider(ctk.CTkButton):
    """A focusable theme track with no font-dependent symbols."""

    def __init__(self, master, *, variable, command):
        self.variable = variable
        self.changed = command
        self.track_image = WindowImage(
            master,
            light_image=theme_track(False),
            dark_image=theme_track(True),
            size=(72, 34),
        )
        super().__init__(
            master,
            text="",
            image=self.track_image,
            width=72,
            height=34,
            corner_radius=17,
            border_width=0,
            fg_color="transparent",
            hover_color=("#cbd5e1", "#40516a"),
            command=self.toggle,
        )
        self._canvas.configure(takefocus=1)
        self._canvas.bind("<space>", self.toggle)
        self._canvas.bind("<Return>", self.toggle)
        self._canvas.bind("<FocusIn>", lambda e: self.configure(border_width=2))
        self._canvas.bind("<FocusOut>", lambda e: self.configure(border_width=0))
        self.configure(border_color=("#145bb4", "#94bfff"))

    def toggle(self, event=None):
        self.variable.set("light" if self.variable.get() == "dark" else "dark")
        self.changed()
        return "break"


class ActionButton(ctk.CTkButton):
    def __init__(self, master, *, tooltip, icon, primary=False, danger=False, **kwargs):
        self.danger = danger
        self.tone = (
            ("#9a1830", "#ffbdc8")
            if danger
            else (("#0d4694", "#c5ddff") if primary else ("#26374d", "#edf3fc"))
        )
        self.fill = (
            ("#fce1e4", "#512b34")
            if danger
            else (("#dbeafe", "#263f64") if primary else ("#e7edf6", "#303b4d"))
        )
        self.icon_normal = WindowImage(
            master,
            light_image=action_icon(icon, self.tone[0]),
            dark_image=action_icon(icon, self.tone[1]),
            size=(18, 18),
        )
        self.icon_disabled = WindowImage(
            master,
            light_image=action_icon(icon, "#687486"),
            dark_image=action_icon(icon, "#8994a7"),
            size=(18, 18),
        )
        super().__init__(
            master,
            height=36,
            corner_radius=8,
            border_width=0,
            border_color=("#145bb4", "#94bfff"),
            fg_color=self.fill,
            hover_color=("#f7cad1", "#693540") if danger else ("#c8defb", "#3d5475"),
            text_color=self.tone,
            text_color_disabled=("#687486", "#8994a7"),
            image=self.icon_normal,
            font=("Segoe UI", 13),
            **kwargs,
        )
        self.tooltip_text = tooltip
        self.tooltip_window = None
        self.tooltip_timer = None
        self._canvas.configure(takefocus=1)
        self._canvas.bind("<space>", self.activate)
        self._canvas.bind("<Return>", self.activate)
        self._canvas.bind("<FocusIn>", self.focus_in)
        self._canvas.bind("<FocusOut>", self.focus_out)
        self.bind("<Enter>", self.schedule_tooltip, add="+")
        self.bind("<Leave>", self.hide_tooltip, add="+")
        self.bind("<Button-1>", self.hide_tooltip, add="+")
        self.bind("<Destroy>", self.hide_tooltip, add="+")
        self.configure(state=self.cget("state"))

    def configure(self, **kwargs):
        if "state" in kwargs:
            disabled = kwargs["state"] == "disabled"
            kwargs["image"] = self.icon_disabled if disabled else self.icon_normal
            kwargs["fg_color"] = ("#eef1f5", "#292e38") if disabled else self.fill
        super().configure(**kwargs)

    def activate(self, event=None):
        self.invoke()  # CTk ignores invocation while disabled.
        return "break"

    def focus_in(self, event=None):
        self.configure(border_width=2, border_color=("#145bb4", "#94bfff"))
        self.schedule_tooltip()

    def focus_out(self, event=None):
        self.configure(border_width=0)
        self.hide_tooltip()

    def schedule_tooltip(self, event=None):
        self.hide_tooltip()
        self.tooltip_timer = self.after(500, self.show_tooltip)

    def show_tooltip(self):
        self.hide_tooltip()
        self.tooltip_window = ctk.CTkToplevel(self)
        self.tooltip_window.withdraw()
        self.tooltip_window.overrideredirect(True)
        self.tooltip_window.attributes("-topmost", True)
        self.tooltip_window.geometry(
            f"+{self.winfo_rootx()}+{self.winfo_rooty() + self.winfo_height() + 4}"
        )
        ctk.CTkLabel(
            self.tooltip_window,
            text=self.tooltip_text,
            corner_radius=6,
            padx=10,
            fg_color=("#e2e8f0", "#303e50"),
        ).pack()
        self.tooltip_window.deiconify()

    def hide_tooltip(self, event=None):
        if self.tooltip_timer is not None:
            self.after_cancel(self.tooltip_timer)
            self.tooltip_timer = None
        if self.tooltip_window is not None:
            self.tooltip_window.destroy()
            self.tooltip_window = None
