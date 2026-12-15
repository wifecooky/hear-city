"""The incoming scene owns the dissolve, so clips concatenate without overlapping frames."""

from pathlib import Path

BUILD = Path("qiandao")
OUTPUT = Path("../outputs")
HD = OUTPUT / "听见千岛湖-水下狮城篇-60秒清音版.mp4"
MOBILE = OUTPUT / "听见千岛湖-水下狮城篇-清音轻量版.mp4"
FOLEY = BUILD / "foley"
FOLEY_HD = OUTPUT / "听见千岛湖-水下狮城篇-60秒水滴拟音版-1080p.mp4"
FOLEY_MOBILE = OUTPUT / "听见千岛湖-水下狮城篇-60秒水滴拟音版-720p.mp4"
NAMES = "prologue panorama cruising shoal city station islands cycling sailing dusk night".split()
CUTS = [0, 80, 224, 352, 480, 640, 784, 864, 992, 1136, 1280, 1440]
PADS = [0, 14, 10, 13, 16, 14, 11, 9, 10, 12, 18, 0]
STARTS = [cut - pad for cut, pad in zip(CUTS, PADS, strict=True)]
