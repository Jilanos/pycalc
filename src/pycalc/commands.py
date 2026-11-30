"""Cached, compact command cards and responsive collapsible sections."""

import tkinter as tk
from collections import defaultdict

import customtkinter as ctk

from pycalc.icons import chevron
from pycalc.widgets import WindowImage


class CommandsPanel(ctk.CTkFrame):
    def __init__(self, master, *, entries, copy, insert):
        super().__init__(
            master, width=338, corner_radius=12, fg_color=("#eef2f8", "#232b38")
        )
        self.grid_propagate(False)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)
        ctk.CTkLabel(
            self, text=copy["help_title"], font=("Segoe UI", 18, "bold"), anchor="w"
        ).grid(row=0, column=0, sticky="ew", padx=16, pady=(12, 0))
        ctk.CTkLabel(
            self, text=copy["help_hint"], font=("Segoe UI", 12), anchor="w"
        ).grid(row=1, column=0, sticky="ew", padx=16, pady=(0, 8))
        self.list = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.list.grid(row=2, column=0, sticky="nsew", padx=8, pady=(0, 8))
        self.list.grid_columnconfigure(0, weight=1)
        self.columns = 1
        self.sections = []
        self.cards = []
        self.arrows = {
            expanded: WindowImage(
                self,
                light_image=chevron(expanded, "#334155"),
                dark_image=chevron(expanded, "#d6e0ee"),
                size=(16, 16),
            )
            for expanded in (False, True)
        }
        grouped = defaultdict(list)
        for entry in entries:
            grouped[entry["section"]].append(entry)
        for row, (name, examples) in enumerate(grouped.items()):
            section = {"open": row == 0, "cards": []}
            header = ctk.CTkButton(
                self.list,
                text=name,
                anchor="w",
                height=32,
                corner_radius=6,
                image=self.arrows[section["open"]],
                fg_color=("#e2e8f0", "#303744"),
                hover_color=("#d4deeb", "#3c4c63"),
                text_color=("#243247", "#edf2fa"),
                font=("Segoe UI", 13, "bold"),
                command=lambda s=section: self.toggle_section(s),
            )
            header.grid(row=row * 2, column=0, sticky="ew", pady=(0, 4))
            header._canvas.configure(takefocus=1)
            header._canvas.bind("<space>", lambda e, s=section: self.toggle_section(s))
            header._canvas.bind("<Return>", lambda e, s=section: self.toggle_section(s))
            body = tk.Frame(self.list, borderwidth=0)
            body.grid(row=row * 2 + 1, column=0, sticky="ew", pady=(0, 6))
            section.update(header=header, body=body)
            for entry in examples:
                card = tk.Frame(body, takefocus=1, highlightthickness=1, cursor="hand2")
                labels = []
                for text, font in (
                    (entry["syntax"], ("Consolas", 13, "bold")),
                    (entry["explanation"], ("Segoe UI", 12)),
                    (
                        entry["example"].rstrip().replace("\n", " ; "),
                        ("Consolas", 12),
                    ),
                ):
                    label = tk.Label(
                        card, text=text, font=font, anchor="w", padx=8, pady=1
                    )
                    label.logical_font = font
                    label.pack(fill="x")
                    labels.append(label)

                def activate(event=None, entry=entry):
                    insert(entry)
                    return "break"

                for widget in (card, *labels):
                    widget.bind("<Button-1>", activate)
                    widget.bind("<Enter>", lambda e, c=card: self.paint_card(c, True))
                    widget.bind("<Leave>", lambda e, c=card: self.paint_card(c))
                card.bind("<space>", activate)
                card.bind("<Return>", activate)
                card.bind("<FocusIn>", lambda e, c=card: self.paint_card(c, True))
                card.bind("<FocusOut>", lambda e, c=card: self.paint_card(c))
                card.labels = labels
                section["cards"].append(card)
                self.cards.append(card)
            self.sections.append(section)
            if not section["open"]:
                body.grid_remove()
        self.layout_cards()
        self.list.bind("<Configure>", self.resize_cards, add="+")
        self.update_colors()
        self.scale_cards()

    def _set_scaling(self, *args, **kwargs):
        super()._set_scaling(*args, **kwargs)
        if hasattr(self, "cards"):
            self.scale_cards()

    def scale_cards(self):
        for card in self.cards:
            card.configure(height=round(self._apply_widget_scaling(68)))
            for label in card.labels:
                family, size, *style = label.logical_font
                label.configure(
                    font=(family, -round(self._apply_widget_scaling(size)), *style),
                    padx=round(self._apply_widget_scaling(8)),
                    pady=round(self._apply_widget_scaling(2)),
                )

    def toggle_section(self, section):
        section["open"] = not section["open"]
        section["header"].configure(image=self.arrows[section["open"]])
        if section["open"]:
            section["body"].grid()
        else:
            section["body"].grid_remove()
        return "break"

    def resize_cards(self, event):
        width = self._reverse_widget_scaling(event.width)
        columns = max(1, int(width // 300))
        if columns != self.columns:
            self.columns = columns
            self.layout_cards()

    def layout_cards(self):
        for section in self.sections:
            body = section["body"]
            for col in range(len(section["cards"])):
                body.grid_columnconfigure(
                    col,
                    weight=int(col < self.columns),
                    uniform="cards" if col < self.columns else "",
                )
            for index, card in enumerate(section["cards"]):
                card.grid(
                    row=index // self.columns,
                    column=index % self.columns,
                    sticky="ew",
                    padx=3,
                    pady=3,
                )
                # Ignore long text's requested width; keep cards inside the viewport.
                card.pack_propagate(False)
                card.configure(width=1, height=round(self._apply_widget_scaling(68)))

    def paint_card(self, card, active=False):
        dark = ctk.get_appearance_mode() == "Dark"
        bg = (
            ("#354761" if active else "#252b35")
            if dark
            else ("#dce8f8" if active else "#ffffff")
        )
        card.configure(
            bg=bg,
            highlightbackground=("#8db9f4" if dark else "#145bb4") if active else bg,
        )
        for index, label in enumerate(card.labels):
            label.configure(
                bg=bg,
                fg=("#e5edf9" if dark else "#243247")
                if index != 2
                else ("#a9caff" if dark else "#14539c"),
            )

    def update_colors(self):
        for section in self.sections:
            section["body"].configure(
                bg="#232b38" if ctk.get_appearance_mode() == "Dark" else "#eef2f8"
            )
        for card in self.cards:
            self.paint_card(card)
