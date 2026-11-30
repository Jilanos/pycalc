"""Launch the calculator or evaluate headlessly without importing Tk."""

import argparse
import sys

from pycalc.engine import Session


def main() -> int:
    parser = argparse.ArgumentParser(description="Pocket Python console")
    parser.add_argument(
        "--eval", metavar="EXPRESSION", help="evaluate without a window"
    )
    args = parser.parse_args()
    if args.eval is not None:
        reply = Session().push(args.eval)
        if sys.stdout is not None:
            sys.stdout.write(reply.output)
        if sys.stderr is not None:
            sys.stderr.write(reply.error)
        return int(bool(reply.error) or reply.more)
    from pycalc.ui import Calculator

    Calculator().mainloop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
