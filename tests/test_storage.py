"""History navigation, corruption handling and settings round trips."""

from pycalc.storage import HISTORY_LIMIT, History, Store, config_dir


def test_save_reload_and_cap(tmp_path):
    store = Store(tmp_path)
    history = History()
    for index in range(HISTORY_LIMIT + 12):
        history.add(str(index))
    store.save_history(history)
    assert store.load_history().entries == history.entries
    assert len(history.entries) == HISTORY_LIMIT
    assert history.entries[0] == "12"
    store.save_settings("600x700-40+50", True)
    assert store.load_settings() == {
        "geometry": "600x700-40+50",
        "topmost": True,
        "theme": "dark",
    }


def test_navigation_preserves_draft():
    history = History(["1", "2"])
    assert history.move(-1, "draft") == "2"
    assert history.move(-1, "2") == "1"
    assert history.move(-1, "1") == "1"
    assert history.move(1, "1") == "2"
    assert history.move(1, "2") == "draft"
    history.add("2")
    history.add("")
    assert history.entries == ["1", "2"]
    assert History().move(-1, "draft") == "draft"


def test_corrupt_missing_and_wrong_types(tmp_path):
    store = Store(tmp_path)
    assert store.load_history().entries == []
    assert store.load_settings() == {}
    for value in ("broken{", '"text"', "null", "42"):
        for name in ("history.json", "settings.json"):
            (tmp_path / name).write_text(value)
        assert store.load_history().entries == []
        assert store.load_settings() == {}
    store.write("history.json", [1, "ok", None, ""])
    assert store.load_history().entries == ["ok"]
    store.write("settings.json", {"geometry": "bad", "topmost": "false"})
    assert store.load_settings() == {}
    store.write("settings.json", {"geometry": "100x100+0+0"})
    assert store.load_settings() == {}
    (tmp_path / "history.json").write_bytes(b"\xff")
    assert store.load_history().entries == []


def test_user_paths(monkeypatch, tmp_path):
    monkeypatch.setenv("APPDATA", str(tmp_path))
    assert config_dir() == tmp_path / "PyCalc"
    monkeypatch.delenv("APPDATA")
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path / "xdg"))
    assert config_dir() == tmp_path / "xdg/PyCalc"


def test_theme_roundtrip_and_invalid_setting(tmp_path):
    store = Store(tmp_path)
    for theme in ("light", "dark"):
        store.save_settings("420x560+0+0", False, theme)
        assert store.load_settings()["theme"] == theme
    store.write("settings.json", {"theme": "invalid"})
    assert "theme" not in store.load_settings()
