"""Keyboard-accessible outline action button with a delayed tooltip."""

import customtkinter as ctk


class PillButton(ctk.CTkButton):
    def __init__(self, master, *, tooltip, danger=False, **kwargs):
        self.outline = ("#b42323", "#ff9797") if danger else ("#637083", "#9baabe")
        super().__init__(
            master,
            height=32,
            corner_radius=16,
            border_width=1,
            border_color=self.outline,
            fg_color="transparent",
            hover_color=("#fce5e5", "#502b32") if danger else ("#dce5ef", "#303e50"),
            text_color=self.outline,
            text_color_disabled=("#927e7e", "#87767a")
            if danger
            else ("#80858c", "#7d858f"),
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

    def activate(self, event=None):
        self.invoke()  # CTk ignores invocation while disabled.
        return "break"

    def focus_in(self, event=None):
        self.configure(border_width=2, border_color=("#145bb4", "#94bfff"))
        self.schedule_tooltip()

    def focus_out(self, event=None):
        self.configure(border_width=1, border_color=self.outline)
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
