"""Beijing edit and output paths, relative to the project's build directory.

Cuts are measured at 24 fps. Each shot owns its incoming transition, including
the part before the cut. The 48 fps render evaluates the same poses at half ticks.
"""

from dataclasses import dataclass
from pathlib import Path

FPS = 24
SAMPLE_RATE = 48000
SECONDS = 60
FRAMES = FPS * SECONDS
FADE = FRAMES - 18


@dataclass(frozen=True)
class Shot:
    block: str
    name: str
    cut: int
    pad: int
    key: int
    mode: int | None = 0
    fade_sky: bool = False

    @property
    def start(self):
        return self.cut - self.pad


# Block, scene, nominal cut, overlap on either side, preview frame, transition.
# None is a straight cut. Other values select a transition in fx.cpp.
SHOTS = (
    Shot("morning", "dawn", 0, 0, 34),
    Shot("morning", "shadowpass", 72, 8, 108),
    Shot("morning", "axes", 149, 9, 202, 4),
    Shot("morning", "qianmen", 259, 8, 311, None),
    Shot("imperial", "guardians", 379, 8, 432, 3),
    Shot("imperial", "palace", 480, 8, 538, None),
    Shot("imperial", "corner", 612, 8, 666, fade_sky=True),
    Shot("imperial", "overlook", 708, 10, 781, 4),
    Shot("evening", "lake", 864, 12, 928, fade_sky=True),
    Shot("evening", "alley", 996, 8, 1054, 3),
    Shot("evening", "drum", 1104, 8, 1166),
    Shot("evening", "home", 1218, 9, 1252, None),
    Shot("evening", "title", 1320, 11, 1401, fade_sky=True),
)
NAMES = [s.name for s in SHOTS]
CUTS = [s.cut for s in SHOTS] + [FRAMES]
STARTS = [s.start for s in SHOTS] + [FRAMES]

BUILD = Path("beijing")
AUDIO = BUILD / "audio"
OUTPUT = Path("../outputs")
PREFIX = "听见北京-一声鸽哨-60秒飞行精修版-"
HD = OUTPUT / (PREFIX + "1080p.mp4")
SMOOTH = OUTPUT / (PREFIX + "48fps-1080p.mp4")
MOBILE = OUTPUT / (PREFIX + "720p.mp4")
COVER = OUTPUT / "听见北京-一声鸽哨-封面.jpg"
WALK = OUTPUT / "听见北京-人物行走细节-14秒.mp4"
FLIGHT = OUTPUT / "听见北京-飞行与收翅-12秒预览.mp4"

if __name__ == "__main__":
    print(" ".join(NAMES))
