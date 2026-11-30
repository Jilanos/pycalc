"""Small asynchronous CustomTkinter console."""

import json
import queue
import re
import threading
import tkinter as tk
from importlib.resources import files

import customtkinter as ctk

from pycalc.engine import Session
from pycalc.storage import Store
from pycalc.widgets import PillButton

COPY = json.loads(files("pycalc").joinpath("i18n/en.json").read_text(encoding="utf-8"))


HELP_ENTRIES = json.loads(
    files("pycalc").joinpath("help_entries.json").read_text(encoding="utf-8")
)


def search_help(query):
    query = query.strip().casefold()
    return [
        entry for entry in HELP_ENTRIES if query in " ".join(entry.values()).casefold()
    ]


class Calculator(ctk.CTk):
    def __init__(self, store=None):
        ctk.set_appearance_mode("dark")
        super().__init__()
        self.title(COPY["app_title"])
        self.store = store if store is not None else Store()
        self.history = self.store.load_history()
        settings = self.store.load_settings()
        self.geometry(settings.get("geometry", "420x560"))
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
        self.theme_switch = ctk.CTkSwitch(
            self.header,
            text="☀  /  ☾",
            variable=self.theme,
            onvalue="dark",
            offvalue="light",
            command=self.apply_theme,
        )
        self.theme_switch.pack(side="left")
        self.theme_switch._canvas.configure(takefocus=1)
        self.theme_switch._canvas.bind("<space>", self.toggle_theme)
        self.help_button = ctk.CTkButton(
            self.header, text=COPY["action_help"], width=92, command=self.toggle_help
        )
        self.help_button.pack(side="right")
        self.help_panel = None
        self.bind("<F1>", self.toggle_help)
        font = ("Consolas", 14)
        self.output = ctk.CTkTextbox(self, font=font, wrap="word")
        self.output.grid(row=1, column=0, sticky="nsew", padx=12, pady=(12, 6))
        self.append(COPY["console_welcome"], "result")
        self.prompt = ctk.CTkLabel(self, text=">>>", anchor="w", font=font)
        self.prompt.grid(row=2, column=0, sticky="ew", padx=14)
        self.input = ctk.CTkTextbox(self, height=90, font=font, wrap="none")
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
        self.clear_button = PillButton(
            controls,
            text="⌫  " + COPY["action_clear"],
            tooltip=COPY["tooltip_clear"],
            width=70,
            command=self.clear,
        )
        self.copy_button = PillButton(
            controls,
            text="⧉  " + COPY["action_copy"],
            tooltip=COPY["tooltip_copy"],
            width=95,
            command=self.copy_result,
        )
        self.reset_button = PillButton(
            controls,
            text="↺  " + COPY["action_reset"],
            tooltip=COPY["tooltip_reset"],
            width=70,
            command=self.reset,
        )
        self.stop_button = PillButton(
            controls,
            text="■  " + COPY["action_interrupt"],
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
        self.top_switch = ctk.CTkSwitch(
            self,
            text=COPY["setting_topmost"],
            variable=self.topmost,
            command=self.apply_topmost,
        )
        self.top_switch.grid(row=5, column=0, sticky="w", padx=14, pady=10)
        self.status = ctk.CTkLabel(self, text=COPY["state_ready"], anchor="w")
        self.status.grid(row=6, column=0, sticky="ew", padx=12, pady=(0, 8))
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
            self.controls.grid_columnconfigure(column, weight=int(column < columns))
        for index, button in enumerate(self.action_buttons):
            button.grid(
                row=index // columns,
                column=index % columns,
                sticky="ew",
                padx=3,
                pady=3,
            )

    def toggle_help(self, event=None):
        if self.help_panel is not None:
            self.minsize(420, 400)
            self.help_panel.destroy()
            self.help_panel = None
            self.geometry(self.resized_geometry(-350))
            self.input.focus_set()
        else:
            self.geometry(self.resized_geometry(350))
            self.help_panel = ctk.CTkFrame(self, width=338)
            self.help_panel.grid(
                row=0, column=1, rowspan=7, sticky="nsew", padx=(0, 12), pady=10
            )
            self.help_panel.grid_columnconfigure(0, weight=1)
            self.help_panel.grid_rowconfigure(3, weight=1)
            ctk.CTkLabel(
                self.help_panel, text=COPY["help_title"], font=("Segoe UI", 18, "bold")
            ).grid(row=0, column=0, padx=12, pady=8, sticky="w")
            self.help_search = ctk.CTkEntry(
                self.help_panel, placeholder_text=COPY["help_search"]
            )
            self.help_search.grid(row=1, column=0, sticky="ew", padx=12)
            self.help_search.bind("<KeyRelease>", self.render_help)
            ctk.CTkLabel(self.help_panel, text=COPY["help_hint"], wraplength=300).grid(
                row=2, column=0, padx=12, pady=4
            )
            self.help_list = ctk.CTkScrollableFrame(self.help_panel, width=310)
            self.help_list.grid(row=3, column=0, sticky="nsew", padx=8, pady=(0, 8))
            self.help_list.grid_columnconfigure(0, weight=1)
            self.render_help()
            self.help_search.focus_set()
            self.minsize(770, 400)
        if self.help_panel is None:
            self.minsize(420, 400)
        return "break"

    def render_help(self, event=None):
        for widget in self.help_list.winfo_children():
            widget.destroy()
        section = None
        self.help_matches = search_help(self.help_search.get())
        row = 0
        for entry in self.help_matches:
            if section != entry["section"]:
                section = entry["section"]
                ctk.CTkLabel(
                    self.help_list, text=section, font=("Segoe UI", 14, "bold")
                ).grid(row=row, column=0, sticky="w", pady=(8, 2))
                row += 1
            button = ctk.CTkButton(
                self.help_list,
                text=entry["syntax"],
                anchor="w",
                command=lambda e=entry: self.insert_help(e),
            )
            button.grid(row=row, column=0, sticky="ew", pady=(4, 0))
            description = entry["explanation"] + "\n" + entry["example"]
            label = ctk.CTkLabel(
                self.help_list,
                text=description,
                justify="left",
                anchor="w",
                wraplength=290,
            )
            label.grid(row=row + 1, column=0, sticky="ew", pady=(0, 6))
            label.bind("<Button-1>", lambda event, e=entry: self.insert_help(e))
            row += 2
        if not self.help_matches:
            ctk.CTkLabel(self.help_list, text=COPY["help_empty"]).grid(row=0, column=0)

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
        return (
            self.geometry() if self.help_panel is None else self.resized_geometry(-350)
        )

    def close(self):
        self.session.interrupt()
        try:
            self.store.save_history(self.history)
            self.store.save_settings(
                self.geometry(), self.topmost.get(), self.theme.get()
            )
        except OSError:
            pass  # Closing must remain possible on a read-only filesystem.
        self.destroy()
