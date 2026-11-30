"""Console semantics and recovery from failing or runaway input."""

import threading
import time

from pycalc.engine import Session


def test_console_semantics():
    session = Session()
    assert session.push("2+3").output == "5\n"
    assert session.push("_ * 2").output == "10\n"
    assert session.push("x = 7").output == ""
    assert session.push("print(x)").output == "7\n"
    assert session.push("'hello'").output == "'hello'\n"
    assert session.push("None").output == ""
    assert session.push("sqrt(2)*pi").output == "4.442882938158366\n"
    assert session.push("cmath.sqrt(-1)").output == "1j\n"
    assert session.push("statistics.mean([2,4])").output == "3\n"
    assert session.push("math.cos(0)").output == "1.0\n"
    assert session.push("import fractions").error == ""


def test_blocks_and_errors():
    session = Session()
    assert session.push("def twice(x):").more
    assert session.push("    return x*2").more
    assert not session.push("").more
    assert session.push("twice(4)").output == "8\n"
    assert session.push("for i in range(2):").more
    assert session.push("    print(i)").more
    assert session.push("").output == "0\n1\n"
    assert "SyntaxError" in session.push("1+").error
    error = session.push("1/0").error
    assert "ZeroDivisionError" in error
    assert "engine.py" not in error
    assert "SystemExit" in session.push("raise SystemExit(2)").error
    session.reset()
    assert "NameError" in session.push("twice(2)").error
    assert session.last_result is None


def test_timeout_recovers():
    session = Session(timeout=0.1)
    assert session.push("while True: pass").more
    started = time.monotonic()
    assert "TimeoutError" in session.push("").error
    assert time.monotonic() - started < 2
    assert session.push("6*7").output == "42\n"


def test_interrupt_recovers():
    session = Session(timeout=10)
    session.push("while True: pass")
    timer = threading.Timer(0.1, session.interrupt)
    timer.start()
    try:
        assert "KeyboardInterrupt" in session.push("").error
    finally:
        timer.join()
    assert session.push("1+1").output == "2\n"


def test_sessions_do_not_share_last_result():
    first, second = Session(), Session()
    first.push("42")
    assert "NameError" in second.push("_").error
