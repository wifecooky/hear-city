"""Show the approach of the red sail through the final chords, at projection speed."""

from .suno import ROOT, OUT, SONGS, D
from .master import SILENT
from .render import FPS
from silkcut.export import encode
from afterrain.export import info

START = 42


def previews():
    src = ROOT / "excerpt-picture.mp4"
    encode(
        src,
        "-ss",
        str(START),
        "-i",
        SILENT[0],
        "-vf",
        "scale=1280:720:flags=lanczos:in_color_matrix=bt709:out_color_matrix=bt709",
        *"-an -c:v libx264 -threads 6 -preset fast -crf 17 -maxrate 5300k -bufsize 9M -g 96 -pix_fmt yuv420p -colorspace bt709 -color_trc bt709 -color_primaries bt709 -video_track_timescale 24000".split(),
    )
    for key, song in SONGS.items():
        dest = OUT / f"片尾预览-Suno-{key}.mp4"
        encode(
            dest,
            "-i",
            src,
            "-ss",
            str(START),
            "-i",
            ROOT / f"{key}-混音.wav",
            "-map",
            "0:v",
            "-map",
            "1:a",
            "-c:v",
            "copy",
            "-af",
            "afade=t=in:st=0:d=0.32",
            "-c:a",
            "aac",
            "-b:a",
            "256k",
            "-metadata",
            f"title=听见千岛湖 · 月夜精修 · Suno {key} 片尾",
            "-metadata",
            f"comment=Music made with Suno • https://suno.com/song/{song} • Personal non-commercial audition",
        )
        v, a = info(dest)
        assert float(v["duration"]) == float(a["duration"]) == D - START
        assert int(v["nb_frames"]) == (D - START) * FPS
        print(dest, v["nb_frames"], a["duration"])


if __name__ == "__main__":
    previews()
