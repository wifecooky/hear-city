"""Paths for both make and direct invocations. Only build and outputs are writable."""

from pathlib import Path

PROJECT = Path(__file__).resolve().parent
REPO = PROJECT.parents[1]
BUILD = REPO / "build/suzhou"
SKILL = REPO / "skills/hear-city/scripts"
OUTPUTS = REPO / "outputs/听见苏州-行舟入画"
