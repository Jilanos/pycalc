#!/usr/bin/env bash
# Run from WSL; all packaging executes with Windows Python on a Windows disk.
set -euo pipefail
repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
build_win=${PYCALC_WINDOWS_BUILD:-'C:\Users\Paul\dev\pycalc-build'}
build_wsl=$(wslpath -u "$build_win")
mkdir -p "$build_wsl"
if [[ "$build_wsl" == "$repo" ]]; then
    echo 'Build destination must differ from the source checkout.' >&2
    exit 1
fi
# Do not copy a Linux virtualenv or overwrite Windows build tooling.
for entry in pyproject.toml uv.lock src tests scripts assets; do
    if [[ -d "$repo/$entry" ]]; then
        mkdir -p "$build_wsl/$entry"
        rsync -a --delete --exclude __pycache__ "$repo/$entry/" "$build_wsl/$entry/"
    else
        cp "$repo/$entry" "$build_wsl/$entry"
    fi
done
(cd /mnt/c && cmd.exe /d /c "cd /d $build_win && py -3.14 scripts\\build_windows.py")
mkdir -p "$repo/dist" "$repo/docs"
cp "$build_wsl/dist/PyCalc.exe" "$repo/dist/PyCalc.exe"
cp "$build_wsl/docs/build-windows.json" "$repo/docs/build-windows.json"
cp "$build_wsl/docs/build-windows.log" "$repo/docs/build-windows.log"
chmod 644 "$repo/dist/PyCalc.exe"
echo "Executable copied to $repo/dist/PyCalc.exe"
