"""Small asynchronous CustomTkinter console."""

import json
import queue
import re
import sys
import threading
import tkinter as tk
from importlib.resources import files

import customtkinter as ctk

from pycalc.commands import CommandsPanel
from pycalc.engine import Session
from pycalc.screen import onscreen_geometry
from pycalc.storage import Store
from pycalc.widgets import ActionButton, ThemeSlider

COPY = json.loads(files("pycalc").joinpath("i18n/en.json").read_text(encoding="utf-8"))


HELP_ENTRIES = json.loads(
    files("pycalc").joinpath("help_entries.json").read_text(encoding="utf-8")
)


class Calculator(ctk.CTk):
    def __init__(self, store=None):
        ctk.set_appearance_mode("dark")
        super().__init__()
        self.title(COPY["app_title"])
        if sys.platform == "win32":
            self.iconbitmap(str(files("pycalc").joinpath("app.ico")))
        self.store = store if store is not None else Store()
        self.history = self.store.load_history()
        settings = self.store.load_settings()
        self.geometry(onscreen_geometry(settings.get("geometry", "420x560"), self))
        self.minsize(420, 400)
        self.session = Session()
        self.busy = False
        self.more = False
        self.replies = queue.Queue()
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        self.header = ctk.CTkFrame(self, fg_color="transparent")
        self.header.grid(row=0, column=0, sticky="ew", padx=14, pady=(10, 0))
        self.theme = tk.StringVar(value=settings.get("theme", "dark"))
        self.theme_switch = ThemeSlider(
            self.header,
            variable=self.theme,
            command=self.apply_theme,
        )
        self.theme_switch.pack(side="left")
        self.help_button = ctk.CTkButton(
            self.header,
            text=COPY["action_help"],
            width=164,
            height=34,
            corner_radius=8,
            fg_color=("#dbeafe", "#263f64"),
            hover_color=("#c8defb", "#31517b"),
            text_color=("#0d4694", "#c5ddff"),
            command=self.toggle_help,
        )
        self.help_button.pack(side="right")
        self.help_panel = None
        self.help_visible = False
        self.panel_x = None
        self.bind("<Configure>", self.position_panel, add="+")
        self.bind("<F1>", self.toggle_help)
        font = ("Consolas", 14)
        self.configure(fg_color=("#f3f5f9", "#1b2029"))
        self.output = ctk.CTkTextbox(
            self,
            font=font,
            wrap="word",
            fg_color=("#ffffff", "#202631"),
            text_color=("#243247", "#e5edf9"),
            corner_radius=10,
        )
        self.output.grid(row=1, column=0, sticky="nsew", padx=12, pady=(12, 6))
        self.append(COPY["console_welcome"], "result")
        self.prompt = ctk.CTkLabel(self, text=">>>", anchor="w", font=font)
        self.prompt.grid(row=2, column=0, sticky="ew", padx=14)
        self.input = ctk.CTkTextbox(
            self,
            height=90,
            font=font,
            wrap="none",
            corner_radius=10,
            fg_color=("#ffffff", "#202631"),
            text_color=("#243247", "#e5edf9"),
            border_width=1,
            border_color=("#b5c2d5", "#4c5d75"),
        )
        self.input.grid(row=3, column=0, sticky="ew", padx=12, pady=(0, 6))
        self.input.bind("<Return>", self.on_enter)
        self.input.bind("<Shift-Return>", self.on_newline)
        self.input.bind("<Control-c>", self.on_ctrl_c)
        self.input.bind("<Up>", lambda event: self.recall(-1))
        self.input.bind("<Down>", lambda event: self.recall(1))
        controls = ctk.CTkFrame(self, fg_color="transparent")
        controls.grid(row=4, column=0, sticky="ew", padx=12)
        self.controls = controls
        controls.grid_columnconfigure((0, 1), weight=1)
        self.clear_button = ActionButton(
            controls,
            text=COPY["action_clear"],
            icon="clear",
            tooltip=COPY["tooltip_clear"],
            width=70,
            command=self.clear,
        )
        self.copy_button = ActionButton(
            controls,
            text=COPY["action_copy"],
            icon="copy",
            primary=True,
            tooltip=COPY["tooltip_copy"],
            width=95,
            command=self.copy_result,
        )
        self.reset_button = ActionButton(
            controls,
            text=COPY["action_reset"],
            icon="reset",
            tooltip=COPY["tooltip_reset"],
            width=70,
            command=self.reset,
        )
        self.stop_button = ActionButton(
            controls,
            text=COPY["action_interrupt"],
            icon="stop",
            tooltip=COPY["tooltip_stop"],
            width=60,
            command=self.session.interrupt,
            danger=True,
            state="disabled",
        )
        self.action_buttons = (
            self.clear_button,
            self.copy_button,
            self.reset_button,
            self.stop_button,
        )
        self.action_columns = None
        controls.bind("<Configure>", self.layout_actions)
        self.layout_actions()
        self.topmost = tk.BooleanVar(value=settings.get("topmost", False))
        self.apply_topmost()
        self.bottom_bar = ctk.CTkFrame(self, fg_color="transparent", height=32)
        self.bottom_bar.grid(row=5, column=0, sticky="ew", padx=14, pady=(6, 10))
        self.top_switch = ctk.CTkSwitch(
            self.bottom_bar,
            text=COPY["setting_topmost"],
            variable=self.topmost,
            command=self.apply_topmost,
            font=("Segoe UI", 11),
            switch_width=30,
            switch_height=16,
            width=112,
        )
        self.top_switch.pack(side="left", padx=(0, 10))
        self.top_switch._canvas.configure(takefocus=1)
        self.top_switch._canvas.bind("<space>", lambda e: self.top_switch.toggle())
        self.status = ctk.CTkLabel(
            self.bottom_bar,
            text=COPY["state_ready"],
            anchor="e",
            width=1,
            font=("Segoe UI", 11),
            text_color=("#42536b", "#b5c6dd"),
        )
        self.status.pack(side="right", fill="x", expand=True)
        self.apply_theme()
        self.protocol("WM_DELETE_WINDOW", self.close)
        self.after(30, self.poll)
        self.after(100, self.input.focus_set)

    def layout_actions(self, event=None):
        width = self.controls._reverse_widget_scaling(event.width) if event else 396
        columns = 4 if width >= 560 else 2
        if columns == self.action_columns:
            return
        self.action_columns = columns
        for column in range(4):
            self.controls.grid_columnconfigure(
                column,
                weight=int(column < columns),
                uniform="actions" if column < columns else "",
            )
        for index, button in enumerate(self.action_buttons):
            button.grid(
                row=index // columns,
                column=index % columns,
                sticky="ew",
                padx=3,
                pady=3,
            )

    def toggle_help(self, event=None):
        if self.help_visible:
            self.help_visible = False
            self.minsize(420, 400)
            self.geometry(self.resized_geometry(-350))
            self.input.focus_set()
        else:
            if self.help_panel is None:
                self.help_panel = CommandsPanel(
                    self, entries=HELP_ENTRIES, copy=COPY, insert=self.insert_help
                )
            console_width = int(self.geometry().split("x")[0])
            self.grid_columnconfigure(
                0, weight=0, minsize=self._apply_window_scaling(console_width)
            )
            self.console_width = console_width
            self.geometry(self.resized_geometry(350))
            # Keep card windows mapped outside the parent when closed. Remapping
            # the whole native child tree costs another Windows paint cycle.
            height = self._reverse_window_scaling(self.winfo_height()) - 20
            if self.help_panel.cget("height") != height:
                self.help_panel.configure(height=height)
            if self.panel_x != console_width:
                self.help_panel.place(x=console_width, y=10)
                self.panel_x = console_width
            self.help_visible = True
            self.help_panel.focus_first()
            self.minsize(770, 400)
        return "break"

    def position_panel(self, event=None):
        if event is not None and event.widget is not self:
            return
        if self.help_panel is None:
            return
        width = self._reverse_window_scaling(self.winfo_width())
        height = self._reverse_window_scaling(self.winfo_height()) - 20
        if not self.help_visible:
            # Resize the console only after the native window has resized. This
            # avoids briefly expanding it into the departing panel's old space.
            self.grid_columnconfigure(
                0, weight=0, minsize=self._apply_window_scaling(width)
            )
        panel_width = (
            max(338, width - self.console_width - 12) if self.help_visible else 338
        )
        if (self.help_panel.cget("width"), self.help_panel.cget("height")) != (
            panel_width,
            height,
        ):
            self.help_panel.configure(width=panel_width, height=height)
        x = self.console_width if self.help_visible else width
        if self.panel_x != x:
            self.help_panel.place(x=x, y=10)
            self.panel_x = x

    def insert_help(self, entry):
        if not self.busy:
            self.input.delete("1.0", "end")
            self.input.insert("1.0", entry["example"])
            self.input.focus_set()

    def toggle_theme(self, event=None):
        self.theme_switch.toggle()
        return "break"

    def apply_theme(self):
        ctk.set_appearance_mode(self.theme.get())
        colors = (
            ("#174a91", "#176334", "#b42323")
            if self.theme.get() == "light"
            else ("#94bfff", "#d6f5dc", "#ff9797")
        )
        if self.help_panel is not None:
            self.help_panel.update_colors()
        for tag, color in zip(("input", "result", "error"), colors, strict=True):
            self.output.tag_config(tag, foreground=color)

    def append(self, text, tag):
        self.output.configure(state="normal")
        self.output.insert("end", text, tag)
        self.output.see("end")
        self.output.configure(state="disabled")

    def clear(self):
        self.output.configure(state="normal")
        self.output.delete("1.0", "end")
        self.output.configure(state="disabled")

    def copy_result(self):
        if self.session.last_result is not None:
            try:
                self.clipboard_clear()
                self.clipboard_append(self.session.last_result)
                self.status.configure(text=COPY["state_clipboard"])
            except tk.TclError:
                self.status.configure(text=COPY["state_clipboard_error"])

    def reset(self):
        if not self.busy:
            self.session.reset()
            self.more = False
            self.prompt.configure(text=">>>")
            self.status.configure(text=COPY["state_reset"])

    def apply_topmost(self):
        self.attributes("-topmost", self.topmost.get())

    def recall(self, delta):
        if self.busy:
            return "break"
        line = int(self.input.index("insert").split(".")[0])
        last_line = int(self.input.index("end-1c").split(".")[0])
        if (delta < 0 and line != 1) or (delta > 0 and line != last_line):
            return None
        value = self.history.move(delta, self.input.get("1.0", "end-1c"))
        self.input.delete("1.0", "end")
        self.input.insert("1.0", value)
        return "break"

    def on_newline(self, event=None):
        self.input.insert("insert", "\n")
        return "break"

    def on_ctrl_c(self, event=None):
        if self.busy:
            self.session.interrupt()
            return "break"
        return None

    def on_enter(self, event=None):
        if self.busy:
            return "break"
        source = self.input.get("1.0", "end-1c")
        self.history.add(source)
        try:
            self.store.save_history(self.history)
        except OSError:
            pass  # Keep calculating even if the settings directory is unavailable.
        self.input.delete("1.0", "end")
        self.append(("... " if self.more else ">>> ") + source + "\n", "input")
        self.busy = True
        self.input.configure(state="disabled")
        self.reset_button.configure(state="disabled")
        self.stop_button.configure(state="normal")
        self.status.configure(text=COPY["state_busy"])
        threading.Thread(target=self.evaluate, args=(source,), daemon=True).start()
        return "break"

    def evaluate(self, source):
        self.replies.put(self.session.push(source))

    def poll(self):
        try:
            reply = self.replies.get_nowait()
        except queue.Empty:
            pass
        else:
            self.more = reply.more
            self.append(reply.output, "result")
            self.append(reply.error, "error")
            self.prompt.configure(text="..." if self.more else ">>>")
            self.busy = False
            self.input.configure(state="normal")
            self.reset_button.configure(state="normal")
            self.stop_button.configure(state="disabled")
            self.status.configure(
                text=COPY["state_more" if self.more else "state_ready"]
            )
            self.input.focus_set()
        self.after(30, self.poll)

    def resized_geometry(self, delta):
        # CTk geometry uses logical pixels; winfo_width returns DPI-scaled pixels.
        return re.sub(
            r"^\d+",
            lambda match: str(int(match[0]) + delta),
            self.geometry(),
        )

    def closed_panel_geometry(self):
        return self.geometry() if not self.help_visible else self.resized_geometry(-350)

    def close(self):
        self.session.interrupt()
        try:
            self.store.save_history(self.history)
            self.store.save_settings(
                self.closed_panel_geometry(), self.topmost.get(), self.theme.get()
            )
        except OSError:
            pass  # Closing must remain possible on a read-only filesystem.
        self.destroy()
