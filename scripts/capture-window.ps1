param([long]$Handle, [string]$OutputPath)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
Add-Type @'
using System;
using System.Runtime.InteropServices;
public class WindowCapture {
    [StructLayout(LayoutKind.Sequential)]
    public struct Rect { public int Left, Top, Right, Bottom; }
    [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
    [DllImport("user32.dll")] public static extern IntPtr SetThreadDpiAwarenessContext(IntPtr context);
    [DllImport("user32.dll")] public static extern bool GetClientRect(IntPtr h, out Rect r);
    [DllImport("user32.dll")] public static extern bool PrintWindow(IntPtr h, IntPtr dc, uint flags);
}
'@
[void][WindowCapture]::SetProcessDPIAware()
[void][WindowCapture]::SetThreadDpiAwarenessContext([IntPtr](-4))
$r = New-Object WindowCapture+Rect
if (-not [WindowCapture]::GetClientRect([IntPtr]$Handle, [ref]$r)) {
    throw 'GetClientRect failed'
}
$bmp = New-Object System.Drawing.Bitmap(($r.Right-$r.Left), ($r.Bottom-$r.Top))
$g = [System.Drawing.Graphics]::FromImage($bmp)
$dc = $g.GetHdc()
# PW_CLIENTONLY | PW_RENDERFULLCONTENT. Bounds and pixels use the same DPI context.
$ok = [WindowCapture]::PrintWindow([IntPtr]$Handle, $dc, 3)
$g.ReleaseHdc($dc)
if (-not $ok) { throw 'PrintWindow failed' }
$bmp.Save($OutputPath, [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose()
$bmp.Dispose()
