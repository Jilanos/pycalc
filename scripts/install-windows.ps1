param(
    [string]$ExePath = (Join-Path $PSScriptRoot '..\dist\PyCalc.exe')
)
$ErrorActionPreference = 'Stop'
$source = (Resolve-Path $ExePath).Path
$installDir = Join-Path $env:LOCALAPPDATA 'Programs\PyCalc'
$installedExe = Join-Path $installDir 'PyCalc.exe'
$shortcutPath = Join-Path ([Environment]::GetFolderPath('Programs')) 'PyCalc.lnk'
New-Item -ItemType Directory -Force -Path $installDir | Out-Null
if ($source -ne $installedExe) {
    Copy-Item -LiteralPath $source -Destination $installedExe -Force
}
$shell = New-Object -ComObject WScript.Shell
$shortcut = $shell.CreateShortcut($shortcutPath)
$shortcut.TargetPath = $installedExe
$shortcut.WorkingDirectory = $installDir
$shortcut.IconLocation = "$installedExe,0"
$shortcut.Description = 'PyCalc - instant Python calculations'
$shortcut.Save()
# Notify Explorer of the updated application and shortcut without restarting it.
Add-Type @'
using System;
using System.Runtime.InteropServices;
public class PyCalcShell {
    [DllImport("shell32.dll")] public static extern void SHChangeNotify(
        uint eventId, uint flags, IntPtr item1, IntPtr item2);
}
'@
[PyCalcShell]::SHChangeNotify(0x08000000, 0, [IntPtr]::Zero, [IntPtr]::Zero)
$check = $shell.CreateShortcut($shortcutPath)
if ($check.TargetPath -ne $installedExe -or $check.IconLocation -ne "$installedExe,0") {
    throw 'Shortcut verification failed'
}
if ((Get-FileHash $source).Hash -ne (Get-FileHash $installedExe).Hash) {
    throw 'Installed executable hash differs'
}
[pscustomobject]@{
    executable = $installedExe
    shortcut = $shortcutPath
    icon = $check.IconLocation
    sha256 = (Get-FileHash $installedExe).Hash.ToLower()
} | ConvertTo-Json
