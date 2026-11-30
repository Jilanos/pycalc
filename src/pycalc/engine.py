"""Python console sessions, independent of Tk and interruptible in Python code."""

import builtins
import cmath
import code
import contextlib
import io
import math
import statistics
import sys
import threading
import time
from dataclasses import dataclass

# InteractiveConsole uses process-global streams and displayhook.
_CONSOLE_LOCK = threading.Lock()


@dataclass(frozen=True)
class Reply:
    output: str
    error: str
    more: bool
    last_result: str | None


class Session:
    """Trusted local Python, with cooperative timeout and explicit interruption.

    Tracing interrupts Python bytecode. Blocking native calls must return before
    they can be interrupted; this is not a sandbox or a hard process timeout.
    """

    def __init__(self, timeout: float = 5.0):
        self.timeout = timeout
        self.cancel = threading.Event()
        self._lock = threading.Lock()
        self.reset()

    def reset(self):
        self.console = code.InteractiveConsole(
            {**vars(math), "math": math, "cmath": cmath, "statistics": statistics}
        )
        self.last_result = None

    def interrupt(self):
        self.cancel.set()

    def push(self, source: str) -> Reply:
        """Push one console line (or an editor submission) on a worker thread."""
        with self._lock:
            self.cancel.clear()
            replies = []
            worker = threading.Thread(target=self._run, args=(source, replies))
            worker.start()
            worker.join()
            return replies[0]

    def _run(self, source, replies):
        out, err = io.StringIO(), io.StringIO()
        with _CONSOLE_LOCK:
            deadline = time.monotonic() + self.timeout

            def trace(frame, event, arg):
                if self.cancel.is_set():
                    raise KeyboardInterrupt("Evaluation interrupted")
                if time.monotonic() >= deadline:
                    raise TimeoutError(f"Evaluation exceeded {self.timeout:g} s")
                return trace

            def display(value):
                if value is not None:
                    self.console.locals["_"] = None
                    rendered = repr(value)
                    print(rendered)
                    self.last_result = rendered
                    self.console.locals["_"] = value

            old_hook = sys.displayhook
            old_underscore = getattr(builtins, "_", None)
            had_underscore = hasattr(builtins, "_")
            try:
                sys.displayhook = display
                with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                    sys.settrace(trace)
                    try:
                        more = self.console.push(source)
                    except BaseException as exc:
                        # SystemExit must never terminate the GUI worker silently.
                        self.console.resetbuffer()
                        err.write(f"{type(exc).__name__}: {exc}\n")
                        more = False
                    finally:
                        sys.settrace(None)
            finally:
                sys.displayhook = old_hook
                if had_underscore:
                    builtins._ = old_underscore
                elif hasattr(builtins, "_"):
                    del builtins._
            replies.append(
                Reply(out.getvalue(), err.getvalue(), more, self.last_result)
            )
