"""The final view from the terrace, before the second shutter."""

from shots import *
import sys


def hero(t):
    foreground(t)
    glow(466, 717, 731, "210d19", 0.88, 0.42)
    filmsign(466, 728, 0.96, 1)
    word("等一声鸽哨", 443, 837, 52, "ffe1a6", 1, 1, 13, True, 0.82)


def keyart(directory):
    f.S = 1.2
    a = f.frame(hero, 5.63)
    f.fx.printgrain(f.ptr(a), a.shape[1], a.shape[0], 77)
    f.jpeg(a, str(Path(directory) / "听见北京-等一声鸽哨-封面.jpg"))


if __name__ == "__main__":
    keyart(sys.argv[1] if len(sys.argv) > 1 else "exports")
