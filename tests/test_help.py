"""Examples ship as package data and run in independent fresh sessions."""

import json
from importlib.resources import files

import pytest

from pycalc.engine import Session

ENTRIES = json.loads(files("pycalc").joinpath("help_entries.json").read_text())


@pytest.mark.parametrize("entry", ENTRIES, ids=lambda entry: entry["syntax"])
def test_help_example(entry):
    session = Session()
    for line in entry["example"].split("\n"):
        reply = session.push(line)
        assert not reply.error, reply.error
    assert not reply.more, "Example must finish its block"
    assert reply.output or session.last_result is not None
