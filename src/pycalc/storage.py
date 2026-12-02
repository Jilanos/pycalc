"""Bounded input recall and tolerant per-user JSON persistence."""

import json
import os
import re
import tempfile
from pathlib import Path

HISTORY_LIMIT = 500
# Tk writes a monitor left of or above the primary one as "+-1500".
GEOMETRY = re.compile(r"(\d{3,4})x(\d{3,4})([+-]-?\d{1,5})([+-]-?\d{1,5})\Z")


def config_dir():
    if os.environ.get("APPDATA"):
        return Path(os.environ["APPDATA"]) / "PyCalc"
    return Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config")) / "PyCalc"


class History:
    def __init__(self, entries=()):
        self.entries = list(entries)[-HISTORY_LIMIT:]
        self.index = len(self.entries)
        self.draft = ""

    def add(self, source):
        if source.strip() and (not self.entries or self.entries[-1] != source):
            self.entries.append(source)
            self.entries = self.entries[-HISTORY_LIMIT:]
        self.index = len(self.entries)
        self.draft = ""

    def move(self, delta, current):
        if self.index == len(self.entries):
            self.draft = current
        self.index = max(0, min(len(self.entries), self.index + delta))
        return (
            self.draft if self.index == len(self.entries) else self.entries[self.index]
        )


class Store:
    def __init__(self, directory=None):
        self.directory = Path(directory) if directory is not None else config_dir()

    def read(self, name, default):
        try:
            return json.loads((self.directory / name).read_text(encoding="utf-8"))
        except OSError, ValueError:
            return default

    def load_history(self):
        entries = self.read("history.json", [])
        if not isinstance(entries, list):
            return History()
        return History(x for x in entries if isinstance(x, str) and x.strip())

    def load_settings(self):
        data = self.read("settings.json", {})
        if not isinstance(data, dict):
            return {}
        settings = {}
        geometry = data.get("geometry")
        match = GEOMETRY.fullmatch(geometry) if isinstance(geometry, str) else None
        if match and int(match[1]) >= 420 and int(match[2]) >= 400:
            settings["geometry"] = geometry
        if isinstance(data.get("topmost"), bool):
            settings["topmost"] = data["topmost"]
        if data.get("theme") in ("light", "dark"):
            settings["theme"] = data["theme"]
        return settings

    def write(self, name, data):
        self.directory.mkdir(parents=True, exist_ok=True)
        # Replace atomically so an interrupted save leaves the old file readable.
        fd, temporary = tempfile.mkstemp(dir=self.directory, suffix=".tmp")
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as stream:
                json.dump(data, stream, ensure_ascii=False, indent=2)
            os.replace(temporary, self.directory / name)
        finally:
            Path(temporary).unlink(missing_ok=True)

    def save_history(self, history):
        self.write("history.json", history.entries[-HISTORY_LIMIT:])

    def save_settings(self, geometry, topmost, theme="dark"):
        self.write(
            "settings.json",
            {"geometry": geometry, "topmost": bool(topmost), "theme": theme},
        )
