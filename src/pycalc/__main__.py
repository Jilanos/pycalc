"""Launch the calculator or evaluate headlessly without importing Tk."""

import argparse
import sys
from pathlib import Path

from pycalc.engine import Session


def write_stream(text, stream, handle_id):
    """Windowed Windows builds have no Python streams; preserve inherited pipes."""
    if stream is not None:
        stream.write(text)
    elif sys.platform == "win32" and text:
        import ctypes
        from ctypes import wintypes

        kernel = ctypes.windll.kernel32
        kernel.GetStdHandle.restype = wintypes.HANDLE
        handle = kernel.GetStdHandle(handle_id)
        if handle and handle != wintypes.HANDLE(-1).value:
            data = text.encode("utf-8")
            written = wintypes.DWORD()
            kernel.WriteFile(
                wintypes.HANDLE(handle), data, len(data), ctypes.byref(written), None
            )


def main() -> int:
    parser = argparse.ArgumentParser(description="Pocket Python console")
    parser.add_argument(
        "--eval", metavar="EXPRESSION", help="evaluate without a window"
    )
    parser.add_argument(
        "--output", type=Path, help="write --eval output to a UTF-8 file"
    )
    args = parser.parse_args()
    if args.output is not None and args.eval is None:
        parser.error("--output requires --eval")
    if args.eval is not None:
        reply = Session().push(args.eval)
        if args.output is not None:
            args.output.write_text(reply.output + reply.error, encoding="utf-8")
        write_stream(reply.output, sys.stdout, -11)
        write_stream(reply.error, sys.stderr, -12)
        return int(bool(reply.error) or reply.more)
    from pycalc.ui import Calculator

    Calculator().mainloop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
