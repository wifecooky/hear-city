"""Only build/ and outputs/ hold generated assets."""

from pathlib import Path

PROJECT = Path(__file__).resolve().parent
REPO = PROJECT.parents[1]
BUILD = REPO / "build/chongqing"
FONTS = REPO / "assets/fonts"
SKILL = REPO / "skills/hear-city/scripts"
OUTPUTS = REPO / "outputs/听见重庆-过江精修版"
