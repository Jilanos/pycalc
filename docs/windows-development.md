# Windows development

Run `bash scripts/build-windows.sh` from WSL with `rsync`, `wslpath` and Windows
Python 3.14 (`py -3.14`) available. Packaging executes on a Windows disk.
The default build directory is `%USERPROFILE%\dev\pycalc-build`; override it with
`PYCALC_WINDOWS_BUILD='C:\another\pycalc-build'`.

The script syncs locked dependencies, runs Windows tests and Ruff, builds a
PyInstaller onefile/windowed executable with the app icon and CustomTkinter
assets, and smoke-tests it with Python removed from PATH. It copies the exe to
`dist/PyCalc.exe`. Size, hash and timings go to `docs/build-windows.json`;
the full build log is `docs/build-windows.log`.

From PowerShell in the Windows build directory:

```powershell
uv run python scripts/capture_window.py --theme dark --help-panel --scale 1.0 --output docs/pycalc-v1.3-dark.png
uv run python scripts/capture_window.py --theme light --help-panel --scale 1.0 --output docs/pycalc-v1.3-light.png
uv run python scripts/capture_window.py --theme dark --help-panel --scale 1.0 --width 640 --panel-width 700 --output docs/pycalc-v1.3-dark-wide.png
uv run python scripts/capture_window.py --theme light --help-panel --scale 1.0 --width 640 --panel-width 700 --output docs/pycalc-v1.3-light-wide.png
uv run python scripts/measure_panel.py --output docs/panel-performance-v1.3.json
uv run python scripts/measure_panel.py --settle-ms 200 --output docs/panel-performance-v1.3-cadence.json
.\scripts\install-windows.ps1
```

Copy captures and measurement JSON back into the checkout. Captures use temporary
settings. `--scale 1.0` and `--scale 1.5` select physical 100% and 150% captures
independently of monitor DPI. Omit the flag for automatic Windows DPI.
`GetClientRect` and `PrintWindow` with client-only rendering run in the same
per-monitor DPI context. Capture validation requires the exact client dimensions
and rejects black side bands.

Panel timings wrap toggle plus Tk update, including layout and paint. Each case
records its first open and ten subsequent opens. The cadence run adds 200 ms of
idle processing outside the measured interval. Timings reflect local session load.

Regenerate vector icons and all seven ICO sizes with:

```bash
uv run --with cairosvg python scripts/make_icon.py
```

CairoSVG is an authoring dependency only. A is selected for its blue/yellow
contrast and simple screen at small sizes. B adds a console cursor and teal body;
C uses a light calculator on blue. Shared framing makes the PNGs comparable.
Sources, previews and ICOs remain in `docs/logo-alternatives/`. The selected source
is also `assets/pycalc.svg`; matching ICOs serve packaging and the Tk window.
