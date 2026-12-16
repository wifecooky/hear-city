"""Render one scene or inspect all the keyframes at their actual film times."""

import argparse
import subprocess as sp
import time
from importlib import import_module

import film
from film import fl, ptr, smooth

from .timeline import BUILD, COVER, FADE, FPS, FRAMES, NAMES, OUTPUT, SHOTS, STARTS

DRAW = [getattr(import_module(f".{s.block}", __package__), s.name) for s in SHOTS]


def frame(n, i, fps=FPS):
    """n is the output frame number. The edit is defined on a 24 Hz clock."""
    tick = n * FPS / fps
    shot = SHOTS[i]

    def get(j, alpha=1.0):
        local_time = (tick - SHOTS[j].cut) / FPS
        return film.frame(lambda t: DRAW[j](t, disc_alpha=alpha), local_time)

    if shot.mode is None:
        image = get(i - 1 if tick < shot.cut else i)
    elif tick < shot.cut + shot.pad:
        phase = (tick + 0.5 - shot.start) / (2 * shot.pad)
        if shot.fade_sky:
            # Fade the two suns or moons separately to avoid a double disc.
            image = get(i - 1, smooth(1.18 - 2.36 * phase))
            incoming = get(i, smooth(2.36 * phase - 1.18))
        else:
            image = get(i - 1)
            incoming = get(i)
        film.fx.join(
            ptr(image), ptr(incoming), image.shape[1], image.shape[0], fl(phase), shot.mode
        )
    else:
        image = get(i)
    film.fx.printgrain(ptr(image), image.shape[1], image.shape[0], n)
    if tick >= FADE:
        gain = 1 - smooth((tick - FADE) / (FRAMES - FADE - 1))
        image[:, :, :3] = (image[:, :, :3] * gain).astype("uint8")
    return image


def render(name, fps):
    i = NAMES.index(name)
    first, last = [tick * fps // FPS for tick in STARTS[i : i + 2]]
    folder = BUILD / str(fps)
    folder.mkdir(parents=True, exist_ok=True)
    dest = folder / f"{name}.mp4"
    tmp = dest.with_suffix(".part.mp4")
    threads, rate, buffer, level = (
        (4, "24M", "40M", "4.1") if fps == 24 else (3, "32M", "60M", "4.2")
    )
    args = (
        f"ffmpeg -nostdin -v error -y -f rawvideo -pix_fmt rgba -s 1920x1080 -r {fps} -i - -an "
        "-vf scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p "
        "-color_trc bt709 -color_primaries bt709 -colorspace bt709 "
        f"-threads {threads} -c:v libx264 -crf 16 -preset fast -maxrate {rate} -bufsize {buffer} "
        f"-profile:v high -level {level} -g {fps * 2} -video_track_timescale 24000"
    ).split()
    start = time.monotonic()
    try:
        with sp.Popen([*args, tmp], stdin=sp.PIPE) as p:
            for n in range(first, last):
                p.stdin.write(frame(n, i, fps).data)
        if p.returncode:
            raise RuntimeError(f"Encoding failed for {name} at {fps} fps")
        tmp.replace(dest)
    finally:
        tmp.unlink(missing_ok=True)
    print(f"{name} at {fps} fps: {last - first} frames in {time.monotonic() - start:.1f}s")


def preview(cover_only):
    out = OUTPUT / "beijing"
    out.mkdir(parents=True, exist_ok=True)
    for i, shot in enumerate(SHOTS):
        if cover_only and shot.name != "title":
            continue
        image = frame(shot.key, i)
        if not cover_only:
            film.jpeg(image, str(out / f"{shot.name}.jpg"))
        if shot.name == "title":
            film.jpeg(image, str(COVER))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    task = parser.add_mutually_exclusive_group(required=True)
    task.add_argument("--shot", choices=NAMES)
    task.add_argument("--preview", action="store_true")
    task.add_argument("--cover", action="store_true")
    parser.add_argument("--fps", type=int, choices=(24, 48), default=FPS)
    args = parser.parse_args()
    if args.shot:
        render(args.shot, args.fps)
    else:
        preview(args.cover)
