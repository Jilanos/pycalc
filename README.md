<p align="center"><img src="docs/logo-alternatives/logo-a.png" width="96" alt="PyCalc calculator and Python prompt icon"></p>

# PyCalc

**Python calculations, one small window. No Python installation.**

Type a formula. Press Enter. Keep calculating with the result.
PyCalc puts Python syntax, variables and everyday maths beside your work.

![PyCalc in dark mode with Usual commands open](docs/pycalc-v1.3-dark.png)

[Light mode](docs/pycalc-v1.3-light.png) ·
[Wide dark layout](docs/pycalc-v1.3-dark-wide.png) ·
[Wide light layout](docs/pycalc-v1.3-light-wide.png)

## Why PyCalc?

- **Open and calculate.** Download one Windows executable. No Python setup or terminal.
- **Use real Python.** Expressions, variables, imports, loops and functions work as expected.
- **Get answers instantly.** Everyday calculations appear as soon as you press Enter.
- **Keep your place.** Input history, window position, theme and Always on top survive a restart.
- **Stay focused.** Light and dark themes, a resizable window, Copy result and a built-in reference.

## Install on Windows

1. Download **[PyCalc.exe from the latest GitHub Release](https://github.com/Jilanos/pycalc/releases/latest)**.
2. Save it somewhere permanent and double-click it. Python is bundled.
3. For quick access, right-click the exe and choose **Show more options → Create shortcut**.
   Press **Win+R**, enter `shell:programs`, and move the shortcut there.
   Search for **PyCalc** in Start. You can also pin it to Start or the taskbar.

The executable is unsigned. Windows may display a reputation prompt when you first launch it.
Use the release from this repository.

For a per-user install from a source checkout, run this in PowerShell:

```powershell
.\scripts\install-windows.ps1 -ExePath "$HOME\Downloads\PyCalc.exe"
```

This copies the app to `%LOCALAPPDATA%\Programs\PyCalc` and creates or refreshes
its Start menu shortcut. No administrator access is needed. Run it again to upgrade.

## Try a few calculations

```python
>>> sqrt(2) * pi
4.442882938158366
>>> voltage = 48
>>> current = 12.5
>>> voltage * current
600.0
>>> _ / 1000
0.6
>>> statistics.mean([12, 18, 24])
18
>>> cmath.sqrt(-1)
1j
```

`math`, `cmath` and `statistics` are ready to use. Names such as `sqrt`, `sin`,
`pi` and `log` are available directly. `_` holds the last result.
Assignments keep variables in the current session. Errors appear in the console;
you can continue calculating immediately.

For a function, submit `def twice(x):`, then `    return x * 2`, then an empty
input. The `...` prompt means Python is waiting for the rest of the block.
You can also compose several lines with Shift+Enter.

## Keyboard shortcuts and controls

| Key or control | Action |
| --- | --- |
| Enter | Run the input; submit an empty input to finish a block |
| Shift+Enter | Insert a newline |
| Up / Down | Recall history from the first / last editor line; Down restores your draft |
| Ctrl+C during evaluation / Stop | Request interruption |
| F1 / Usual commands | Open or close the reference panel |
| Tab, then Space or Enter | Focus and activate an action button |
| Clear | Clear the console display; keep variables and history |
| Copy result | Copy the last expression result |
| Reset | Clear variables and unfinished blocks; restore preloaded maths names |
| Sun/moon slider | Switch theme; Space works when focused |
| Always on top | Keep PyCalc above other windows |

## Usual commands, always nearby

Press **F1** for 39 ready-to-use examples: arithmetic, roots, rounding,
logarithms, trigonometry, constants, integers, complex numbers, statistics,
variables, blocks and formatting.

Click a section header to expand it. Click a card to put its example in the
editor, then press Enter to run it. Widen the window to see more columns.
Arithmetic starts expanded. Your open sections and scroll position stay in place
when you close and reopen the panel during the session.

Inside the panel, Up/Down moves between headers and cards. Enter or Space
expands a section or inserts an example. Finish or Reset an unfinished Python
block before trying an unrelated example.

## FAQ

**Do I need Python?**

No. The Windows exe includes its runtime. Source development requires Python 3.14+.

**Can I use my own packages?**

The exe includes its bundled modules. It has no pip installer, NumPy or plotting.
A source installation can use packages available in its Python environment.

**What is saved?**

The last 500 nonempty inputs, plus window geometry, theme and Always on top.
They live in `%APPDATA%\PyCalc\history.json` and `settings.json`.
Variables last for the current session. Clear keeps them; Reset removes them.

**Can I stop a long calculation?**

Press Stop or Ctrl+C during evaluation. Python loops support cooperative
interruption and a five-second timeout. Blocking native calls must return first.
Output appears when the submission finishes. A native hang can require closing
PyCalc through Windows.

**Is it safe to run code from someone else?**

PyCalc runs trusted local Python with your account's access. Review code before
running it. The calculator does not sandbox code.

**How do I update or uninstall?**

Replace the exe with the latest release, or rerun the install script.
Close PyCalc before replacing it. Remove its exe and shortcut to uninstall.
Remove `%APPDATA%\PyCalc` too if you want to erase settings and history.
Windows can cache shortcut icons after an update.

**Can I calculate from a script?**

Yes. The windowed exe supports `--eval` and UTF-8 file output:

```powershell
$p = Start-Process .\PyCalc.exe -ArgumentList '--eval "sqrt(2)*pi" --output result.txt' -Wait -PassThru
Get-Content result.txt
$p.ExitCode
```

Exit code 0 means success; an error or incomplete block returns 1.

## Build and development

```bash
uv sync --locked --all-groups
uv run python -m pycalc
uv run pytest -q
uv run ruff check
uv run ruff format --check
```

Source GUI runs need Tk. Linux settings use `$XDG_CONFIG_HOME/PyCalc` or
`~/.config/PyCalc`. From WSL with Windows Python 3.14 installed, build with
`bash scripts/build-windows.sh`. The executable lands in `dist/PyCalc.exe`.
See [Windows build, captures and performance](docs/windows-development.md) for
reproduction commands, and [v1.3 validation](docs/v1.3-validation.md) for evidence.
