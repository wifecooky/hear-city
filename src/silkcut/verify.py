"""Check the two Suno edits against the same silent master and their own final audio."""

from hashlib import sha256
from pathlib import Path
import subprocess as sp

from afterrain.verify import check
from .audition import SONGS, TITLE
from .export import OUT, PICTURE


def digest(path: Path, *, video: bool):
    base = ["ffmpeg", "-v", "error", "-xerror", "-i", path]
    if video:
        return sp.check_output([*base, "-an", "-c:v", "copy", "-f", "hash", "-hash", "sha256", "-"])
    return sha256(sp.check_output([*base, "-vn", "-f", "f32le", "-"])).hexdigest()


def verify():
    picture = {
        height: digest(src, video=True) for height, src in zip((1080, 720), PICTURE, strict=True)
    }
    tracks = set()
    for song in SONGS:
        expected = digest(OUT / f"{TITLE}-{song}-混音.m4a", video=False)
        tracks.add(expected)
        for height, width in ((1080, 1920), (720, 1280)):
            src = OUT / f"{TITLE}-{song}-{height}p48.mp4"
            assert check(src, width) == expected
            assert digest(src, video=True) == picture[height]
        print(song, "verified both resolutions", flush=True)
    assert len(tracks) == 2
    print("Common pictures, distinct soundtracks.")


if __name__ == "__main__":
    verify()
