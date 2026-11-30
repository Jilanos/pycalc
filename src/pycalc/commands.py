"""Cached command cards on one drawing surface, with no native child per row."""

import math
import tkinter as tk
import tkinter.font as tkfont
from collections import defaultdict

import customtkinter as ctk

from pycalc.icons import chevron
from pycalc.widgets import WindowImage


class CommandsPanel(ctk.CTkFrame):
    def __init__(self, master, *, entries, copy, insert):
        super().__init__(
            master, width=338, corner_radius=12, fg_color=("#eef2f8", "#232b38")
        )
        self.insert_example = insert
        self.grid_propagate(False)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)
        ctk.CTkLabel(
            self, text=copy["help_title"], font=("Segoe UI", 18, "bold"), anchor="w"
        ).grid(row=0, column=0, columnspan=2, sticky="ew", padx=16, pady=(12, 0))
        ctk.CTkLabel(
            self, text=copy["help_hint"], font=("Segoe UI", 12), anchor="w"
        ).grid(row=1, column=0, columnspan=2, sticky="ew", padx=16, pady=(0, 8))
        self.canvas = tk.Canvas(self, bd=0, highlightthickness=0, takefocus=1)
        self.canvas.grid(row=2, column=0, sticky="nsew", padx=(14, 0), pady=(0, 12))
        self.scrollbar = ctk.CTkScrollbar(self, command=self.canvas.yview, width=12)
        self.scrollbar.grid(row=2, column=1, sticky="ns", padx=(2, 8), pady=(0, 12))
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        self.columns = 1
        self.sections = []
        self.cards = []
        self.focus_items = []
        self.focused = None
        self.layout_width = None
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
        for index, (name, examples) in enumerate(grouped.items()):
            section = self.new_item(f"section-{index}", "section")
            section.update(name=name, open=index == 0, cards=[])
            section["arrow"] = self.canvas.create_image(
                0, 0, anchor="nw", tags=section["tag"]
            )
            section["title"] = self.canvas.create_text(
                0, 0, anchor="w", tags=section["tag"]
            )
            for entry in examples:
                card = self.new_item(f"card-{len(self.cards)}", "card")
                card["entry"] = entry
                card["texts"] = [
                    self.canvas.create_text(0, 0, anchor="nw", tags=card["tag"])
                    for _ in range(3)
                ]
                section["cards"].append(card)
                self.cards.append(card)
            self.sections.append(section)
        self.canvas.bind("<Configure>", lambda e: self.layout())
        self.canvas.bind("<Down>", lambda e: self.move_focus(1))
        self.canvas.bind("<Up>", lambda e: self.move_focus(-1))
        self.canvas.bind("<Home>", lambda e: self.focus_first())
        self.canvas.bind("<Return>", self.activate_focused)
        self.canvas.bind("<space>", self.activate_focused)
        self.canvas.bind("<FocusIn>", lambda e: self.paint_focus())
        self.canvas.bind("<FocusOut>", lambda e: self.paint_focus())
        self.canvas.bind("<MouseWheel>", self.scroll)
        self.canvas.bind("<Button-4>", lambda e: self.canvas.yview_scroll(-3, "units"))
        self.canvas.bind("<Button-5>", lambda e: self.canvas.yview_scroll(3, "units"))
        self.scale_fonts()
        self.update_colors()

    def new_item(self, tag, kind):
        item = {"tag": tag, "kind": kind}
        item["background"] = self.canvas.create_polygon(0, 0, 1, 1, width=1, tags=tag)
        self.canvas.tag_bind(tag, "<Button-1>", lambda e: self.activate(item))
        self.canvas.tag_bind(tag, "<Enter>", lambda e: self.paint(item, True))
        self.canvas.tag_bind(tag, "<Leave>", lambda e: self.paint(item))
        return item

    def place_background(self, item):
        # One cached shape per item preserves the panel's warm-open paint cost.
        x1, y1, x2, y2 = item["bounds"]
        r = 8  # Same logical radius as the action buttons, scaled with the canvas.
        # Sample true quarter circles. Tk's quadratic smoothing would halve
        # the visible radius at the ends of a straight edge.
        points = []
        for cx, cy, start in (
            (x2 - r, y1 + r, -90),
            (x2 - r, y2 - r, 0),
            (x1 + r, y2 - r, 90),
            (x1 + r, y1 + r, 180),
        ):
            for step in range(13):
                angle = math.radians(start + step * 7.5)
                points.extend((cx + r * math.cos(angle), cy + r * math.sin(angle)))
        scale = self._get_widget_scaling()
        self.canvas.coords(item["background"], *[v * scale for v in points])

    def _set_scaling(self, *args, **kwargs):
        super()._set_scaling(*args, **kwargs)
        if hasattr(self, "cards"):
            self.scale_fonts()
            self.update_colors()

    def scale_fonts(self):
        self.fonts = [
            tkfont.Font(
                root=self,
                family=family,
                size=-round(self._apply_widget_scaling(size)),
                weight=weight,
            )
            for family, size, weight in (
                ("Segoe UI", 13, "bold"),
                ("Consolas", 13, "bold"),
                ("Segoe UI", 12, "normal"),
                ("Consolas", 12, "normal"),
            )
        ]
        self.layout_width = None

    def shortened(self, text, font, width):
        if font.measure(text) <= width:
            return text
        low, high = 0, len(text)
        while low < high:
            middle = (low + high + 1) // 2
            if font.measure(text[:middle] + "…") <= width:
                low = middle
            else:
                high = middle - 1
        return text[:low] + "…"

    def layout(self):
        physical_width = self.canvas.winfo_width()
        if physical_width <= 1 or self.layout_width == physical_width:
            return
        self.layout_width = physical_width
        scale = self._get_widget_scaling()
        width = physical_width / scale
        self.columns = max(1, int(width // 300))
        self.focus_items = []
        y = 0
        for section in self.sections:
            self.focus_items.append(section)
            section["bounds"] = (0, y, width - 2, y + 32)
            self.place_background(section)
            self.canvas.coords(section["arrow"], 8 * scale, (y + 8) * scale)
            self.canvas.coords(section["title"], 32 * scale, (y + 16) * scale)
            self.canvas.itemconfigure(
                section["title"], text=section["name"], font=self.fonts[0]
            )
            y += 38
            cell_width = width / self.columns
            for index, card in enumerate(section["cards"]):
                self.canvas.itemconfigure(
                    card["tag"], state="normal" if section["open"] else "hidden"
                )
                if not section["open"]:
                    continue
                self.focus_items.append(card)
                x = (index % self.columns) * cell_width
                top = y + (index // self.columns) * 74
                card["bounds"] = (x, top, x + cell_width - 6, top + 68)
                self.place_background(card)
                entry = card["entry"]
                texts = [
                    entry["syntax"],
                    entry["explanation"],
                    entry["example"].rstrip().replace("\n", " ; "),
                ]
                for row, (item_id, text, font) in enumerate(
                    zip(card["texts"], texts, self.fonts[1:], strict=True)
                ):
                    self.canvas.coords(
                        item_id, (x + 9) * scale, (top + 6 + row * 20) * scale
                    )
                    self.canvas.itemconfigure(
                        item_id,
                        text=self.shortened(text, font, (cell_width - 24) * scale),
                        font=font,
                    )
            if section["open"]:
                y += math.ceil(len(section["cards"]) / self.columns) * 74
            y += 2
        self.canvas.configure(scrollregion=(0, 0, physical_width, y * scale))

    def paint(self, item, active=False):
        focused = self.focused is item and self.canvas.focus_get() is self.canvas
        active = active or focused
        dark = ctk.get_appearance_mode() == "Dark"
        if item["kind"] == "section":
            fill = (
                ("#3c4c63" if active else "#303744")
                if dark
                else ("#d4deeb" if active else "#e2e8f0")
            )
        else:
            fill = (
                ("#354761" if active else "#252b35")
                if dark
                else ("#dce8f8" if active else "#ffffff")
            )
        self.canvas.itemconfigure(
            item["background"],
            fill=fill,
            outline=("#8db9f4" if dark else "#145bb4") if focused else fill,
        )
        self.canvas.configure(cursor="hand2" if active else "")

    def update_colors(self):
        dark = ctk.get_appearance_mode() == "Dark"
        self.canvas.configure(bg="#232b38" if dark else "#eef2f8")
        for section in self.sections:
            self.paint(section)
            self.canvas.itemconfigure(
                section["title"], fill="#edf2fa" if dark else "#243247"
            )
            self.canvas.itemconfigure(
                section["arrow"],
                image=self.arrows[section["open"]].create_scaled_photo_image(
                    self._get_widget_scaling(), "dark" if dark else "light"
                ),
            )
        for card in self.cards:
            self.paint(card)
            for row, item_id in enumerate(card["texts"]):
                self.canvas.itemconfigure(
                    item_id,
                    fill=("#a9caff" if dark else "#14539c")
                    if row == 2
                    else ("#e5edf9" if dark else "#243247"),
                )
        self.layout_width = None
        self.layout()

    def toggle_section(self, section):
        section["open"] = not section["open"]
        self.update_colors()
        return "break"

    def activate(self, item):
        previous = self.focused
        self.focused = item
        if previous is not None:
            self.paint(previous)
        if item["kind"] == "section":
            self.canvas.focus_set()
            self.toggle_section(item)
        else:
            self.insert_example(item["entry"])
        return "break"

    def paint_focus(self):
        if self.focused is not None:
            self.paint(self.focused)

    def focus_first(self):
        self.canvas.focus_set()
        if self.focused is None:
            self.focused = self.sections[0]
        self.paint_focus()
        return "break"

    def move_focus(self, delta):
        index = next(
            (i for i, item in enumerate(self.focus_items) if item is self.focused), 0
        )
        previous = self.focused
        self.focused = self.focus_items[
            max(0, min(len(self.focus_items) - 1, index + delta))
        ]
        if previous is not None:
            self.paint(previous)
        self.paint_focus()
        _, top, _, bottom = self.focused["bounds"]
        scale = self._get_widget_scaling()
        visible_top = self.canvas.canvasy(0)
        visible_bottom = visible_top + self.canvas.winfo_height()
        if top * scale < visible_top or bottom * scale > visible_bottom:
            total_height = float(self.canvas.cget("scrollregion").split()[3])
            self.canvas.yview_moveto(top * scale / total_height)
        return "break"

    def activate_focused(self, event=None):
        return self.activate(self.focused) if self.focused is not None else "break"

    def scroll(self, event):
        self.canvas.yview_scroll(-int(event.delta / 120) * 3, "units")
        return "break"
