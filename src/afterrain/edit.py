"""Edit in seconds. Every incoming dissolve belongs to the next shot."""

from dataclasses import dataclass
from pathlib import Path

BASE = Path("afterrain")
OUT = Path("../outputs")
RATE = 48
LENGTH = 72
R = 48000


@dataclass(frozen=True)
class Scene:
    name: str
    cut: float
    overlap: float
    mode: int
    key: float
    place: str = ""
    block: str = "lake"

    @property
    def first(self):
        return round((self.cut - self.overlap) * RATE)


SHOTS = [
    Scene("dawn", 0, 0, 0, 3.45),
    Scene("silk", 5.5, 0.25, 2, 6.96, "", "canal"),
    Scene("lane", 7.75, 0, 0, 9.92, "小河直街", "canal"),
    Scene("bridge", 12, 0.333333, 3, 14.07, "拱宸桥", "canal"),
    Scene("ridge", 16.5, 0.375, 4, 19.21, "龙井村", "garden"),
    Scene("tea", 21.5, 0, 0, 23.25, "", "garden"),
    Scene("carp", 24.75, 0.333333, 2, 26.32, "花港观鱼", "garden"),
    Scene("lotus", 28.5, 0.333333, 4, 31.1, "曲院风荷", "garden"),
    Scene("reed", 33, 0.333333, 3, 35.9, "西溪湿地", "garden"),
    Scene("belfry", 38, 0.5, 4, 41.4, "灵隐", "canal"),
    Scene("tide", 44, 0, 0, 47.65, "钱塘江", "river"),
    Scene("skyline", 50, 0.291667, 4, 53.07, "钱江新城", "river"),
    Scene("snow", 55, 0.5, -1, 57.82, "断桥残雪"),
    Scene("pools", 60.5, 0.458333, 3, 62.94, "三潭印月"),
    Scene("returning", 65, 0.375, 0, 69.42),
]
CUTS = [s.cut for s in SHOTS] + [LENGTH]
BOUNDS = [s.first for s in SHOTS] + [RATE * LENGTH]
KEYS = [s.name for s in SHOTS]


if __name__ == "__main__":
    print(" ".join(KEYS))
