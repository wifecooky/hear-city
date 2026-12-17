"""Simulate feedback on a preview in a temporary test project only."""

import json
from pathlib import Path
import subprocess as sp
import sys


def accept_fixture(folder):
    record = json.loads((folder / "build/review.json").read_text())
    assert record["state"] == "pending"
    script = Path(__file__).resolve().parents[1] / "scripts/review.py"
    sp.check_output(
        [
            sys.executable,
            "-B",
            script,
            "approve",
            folder,
            "--version",
            record["version"],
            "--story",
            "--shots",
            "--motion",
        ]
    )
