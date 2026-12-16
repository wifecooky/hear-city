"""A 720p comparison print with switchable mixes for IINA or QuickTime."""

from .master import NAME, OUT, SILENT
from .suno import SONGS, TITLE, D
from silkcut.export import encode
from afterrain.export import info

if __name__ == "__main__":
    dest = OUT / "听见千岛湖-月夜精修-三音轨对照.mp4"
    options = ["-i", SILENT[1]]
    for src in [f"{TITLE}-B-混音", f"{TITLE}-A-混音", f"{NAME}-混音"]:
        options.extend(["-i", OUT / (src + ".m4a")])
    options.extend(
        "-map 0:v -map 1:a -map 2:a -map 3:a -c copy -video_track_timescale 24000".split()
    )
    for i, name in enumerate(["Suno B · 弦乐", "Suno A · 拨弦", "室内乐 · 钢琴"]):
        options.extend(
            [
                f"-metadata:s:a:{i}",
                f"handler_name={name}",
                f"-metadata:s:a:{i}",
                "language=zxx",
                f"-disposition:a:{i}",
                "default" if i == 0 else "0",
            ]
        )
    credit = "Music made with Suno / personal non-commercial audition / " + " / ".join(
        "https://suno.com/song/" + k for k in SONGS.values()
    )
    encode(
        dest,
        *options,
        "-metadata",
        "title=听见千岛湖 · 山水之间 · 三音轨对照",
        "-metadata",
        "comment=" + credit,
    )
    streams = info(dest)
    assert len(streams) == 4 and all(float(s["duration"]) == D for s in streams)
    print(dest)
