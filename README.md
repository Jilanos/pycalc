# PyCalc

A pocket Python console for engineering calculations. Light/dark CustomTkinter window,
Python console semantics, persistent input history, and a standalone Windows exe.

![PyCalc v1.2 dark with Usual commands](docs/pycalc-v1.2-dark.png)

![PyCalc v1.2 light with Usual commands](docs/pycalc-v1.2-light.png)

[Wide dark layout](docs/pycalc-v1.2-dark-wide.png) ·
[Wide light layout](docs/pycalc-v1.2-light-wide.png)

## Use

Double-click `dist/PyCalc.exe` on Windows. Python does not need to be installed.
The build also leaves a copy in `C:\Users\Paul\dev\pycalc-build\dist\PyCalc.exe`.
The binary is a local build artifact and is not committed to Git.

Type `sqrt(2)*pi` and press Enter: `4.442882938158366`.
Assignments such as `voltage = 48` are silent; expressions display their `repr`.
`_` holds the last non-None result. `print(...)` output and tracebacks appear in
the output pane. Errors leave the session usable.

`math`, `cmath`, and `statistics` are preloaded, along with `from math import *`:
`sqrt`, `sin`, `pi`, `log`, `cmath.sqrt(-1)`, and `statistics.mean([2, 4])` work
immediately. Imports of bundled modules work normally.

| Key / control | Action |
| --- | --- |
| Enter | Submit the editor contents; an empty submission finishes a block |
| Shift+Enter | Insert a newline without submitting |
| Up / Down | Recall history on the first / last editor line; Down restores the draft |
| Ctrl+C during evaluation / Stop | Request interruption |
| Clear | Clear displayed output; keep variables and history |
| Copy | Copy the last expression's `repr` |
| Reset | Clear variables and pending blocks; restore preloaded names |
| Sun/moon slider (click or Space) | Switch light/dark; remembered after restart |
| Usual commands / F1 | Open or close the command reference |
| Always on top | Keep the window above other applications |

The Usual commands panel opens on the right and widens the window by 350 logical pixels.
Sections are collapsible; only Arithmetic starts expanded. Click a compact card
to replace the editor contents without running it. Widen the window to the right
to fit more card columns. The content is built once, preserving expanded sections
and scroll position between opens. Within the panel, Up/Down selects a header or
card, and Enter/Space opens a section or inserts an example. All 39 examples run
in fresh engine tests. They
cover arithmetic, roots, rounding, logarithms, trigonometry, constants, integers,
complex numbers, statistics, reuse, blocks and formatting. Statistics functions
use the `statistics.` prefix. An unfinished block still needs to be completed or
Reset before starting an unrelated example.

The larger sun/moon track and action icons are drawn from geometric shapes at
6x resolution, then resized for Windows DPI; they do not use symbol-font glyphs.
Tonal action buttons show tooltips on hover or focus; Tab focuses them and
Space/Enter activates them. Copy uses the accent color. Stop is neutral while
disabled, turning red during evaluation. Buttons occupy two rows at the minimum
console width and one row when widened. Status shares the Always on top bar.
Enabled button, editor, console and status text meet WCAG AA contrast in both themes.

For a block, submit `def twice(x):`, then `    return x * 2`, then an empty input.
The prompt changes from `>>>` to `...` until the block is complete. You can also
compose a block using Shift+Enter, then finish it with an empty submission.

History keeps the last 500 nonempty inputs, removing consecutive duplicates.
History and window size, position, topmost state and theme are saved in
`%APPDATA%\PyCalc\history.json` and `settings.json`. Variables do not survive a
restart. Invalid settings/history are ignored; unavailable storage does not
prevent calculations. Linux source runs use `$XDG_CONFIG_HOME/PyCalc` or
`~/.config/PyCalc`.

## Headless use

From PowerShell, capture output and the exit code of the windowed executable:

```powershell
$p = Start-Process .\dist\PyCalc.exe -ArgumentList '--eval "sqrt(2)*pi" --output result.txt' -Wait -PassThru
Get-Content result.txt
$p.ExitCode
```

Inherited stdout/stderr pipes also work. `--output` writes UTF-8 output and errors
without requiring a console. Exit code 0 means a completed evaluation; errors or
incomplete input return 1. From source: `uv run python -m pycalc --eval "sqrt(2)*pi"`.

## Develop and rebuild

Source requires Python 3.14+ and uv; GUI runs require Tk. Install and check:

```bash
uv sync --locked --all-groups
uv run pytest -q
uv run ruff check
uv run ruff format --check
uv run python -m pycalc
```

Windows packaging must run on Windows. From WSL, with Windows Python 3.14
available as `cmd.exe /c py -3.14` (and `rsync` / `wslpath` available in WSL):

```bash
bash scripts/build-windows.sh
```

The script syncs into `C:\Users\Paul\dev\pycalc-build`, provisions uv if absent,
syncs locked dependencies, runs Windows tests and Ruff, and builds with PyInstaller
onefile/windowed, the icon and CustomTkinter assets. Override the destination with
`PYCALC_WINDOWS_BUILD='C:\another\pycalc-build'`. The result is copied to
`dist/PyCalc.exe`; timings, size, hash and smoke proof go into
`docs/build-windows.json` and `docs/build-windows.log`.
The smoke test removes Python from PATH, checks `sqrt(2)*pi`, an error exit,
and real GUI startup/clean shutdown. Measurements include onefile extraction.
To refresh the Windows screenshots, run from the Windows build folder:

```powershell
uv run python scripts/capture_window.py --theme dark --help-panel --scale 1.0 --output docs/pycalc-v1.2-dark.png
uv run python scripts/capture_window.py --theme light --help-panel --scale 1.0 --output docs/pycalc-v1.2-light.png
uv run python scripts/capture_window.py --theme dark --help-panel --scale 1.0 --width 640 --panel-width 700 --output docs/pycalc-v1.2-dark-wide.png
uv run python scripts/capture_window.py --theme light --help-panel --scale 1.0 --width 640 --panel-width 700 --output docs/pycalc-v1.2-light-wide.png
uv run python scripts/measure_panel.py
```

Copy the PNG files back to this checkout. Captures use temporary settings and do
not change your saved theme or window position. `--scale 1.0` and `--scale 1.5`
produce physical 100% and 150% captures independently of the monitor's DPI;
omit the flag to use automatic Windows DPI. The panel measurement includes Tk
layout and paint events; raw samples are in `docs/panel-performance.json`.
The first open includes lazy construction; subsequent opens reuse the same canvas
items. The default benchmark measures consecutive toggles. `--settle-ms 200`
adds idle processing between toggles; the separate cadence and diagnostic JSON
files retain slower observations. Timings depend on the Windows session and load.

## Limits

Trusted local code runs in the same process; this is not a sandbox. Evaluations
run off the UI thread with a five-second cooperative timeout. Python loops can be
interrupted; blocking native calls must return first. Output is shown when the
submission finishes. Native hangs require closing the app through Windows.
No runtime pip installation, numpy, plotting, signing, installer, or auto-update.
Only bundled modules are available in the exe. Onefile startup extracts resources
to a temporary folder. Windows may ask you to approve an unsigned local exe.
