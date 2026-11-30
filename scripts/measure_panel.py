"""Measure real Windows show-to-layout latency, including processing paint events."""

import json
import platform
import statistics
import tempfile
import time
from pathlib import Path

from pycalc.storage import Store
from pycalc.ui import Calculator


def main():
    results = []
    with tempfile.TemporaryDirectory(prefix="pycalc-panel-") as directory:
        app = Calculator(store=Store(directory))
        app.update()
        for theme in ("light", "dark"):
            app.theme.set(theme)
            app.apply_theme()
            for width in (420, 640):
                app.geometry(f"{width}x560")
                app.update()
                measurements = []
                for _ in range(11):
                    start = time.perf_counter()
                    app.toggle_help()
                    app.update()
                    measurements.append(round((time.perf_counter() - start) * 1000, 2))
                    assert app.help_panel.winfo_ismapped()
                    app.toggle_help()
                    app.update()
                results.append(
                    {
                        "theme": theme,
                        "console_width": width,
                        "first_ms": measurements[0],
                        "warm_ms": measurements[1:],
                        "warm_median_ms": round(statistics.median(measurements[1:]), 2),
                        "warm_max_ms": max(measurements[1:]),
                    }
                )
        app.close()
    evidence = {
        "platform": platform.platform(),
        "python": platform.python_version(),
        "measurement": (
            "perf_counter around toggle + Tk update (layout and paint); "
            "10 warm opens per case"
        ),
        "results": results,
    }
    root = Path(__file__).resolve().parents[1]
    (root / "docs/panel-performance.json").write_text(
        json.dumps(evidence, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(evidence, indent=2))
    assert all(r["warm_max_ms"] < 100 for r in results), "Warm open exceeds 100ms"


if __name__ == "__main__":
    main()
