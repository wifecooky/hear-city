"""Exercise all captured poses. Check actual painted coverage, optionally the encoded detail panel."""

import argparse
import json
from contextlib import nullcontext
from pathlib import Path
import subprocess as sp
import numpy as np
import skia as sk
import costume
import poses
import ink
from ink import move
from media import streams, FF


def probes(p):
    # Index pad, middle finger, wrist centre line and both sides through the cuff.
    points = [p.joints[i][:2] for i in (6, 10)]
    a = np.array(p.wrist)
    direction = (np.array(p.elbow) - a) / p.lengths[1]
    normal = np.array([-direction[1], direction[0]])
    extent = 38 if p.kind == "power" or p.scale < 0.5 else 14
    for d in range(-2, extent + 1):
        for lateral in (-3, 0, 3):
            points.append(a + p.scale * (direction * d + normal * lateral))
    return np.array(points)


def read_stream(path):
    info = next(s for s in streams(path) if s["codec_type"] == "video")
    if (
        info["width"],
        info["height"],
        info["r_frame_rate"],
        int(info["nb_frames"]),
    ) != (1600, 900, "48/1", 864):
        raise ValueError("请使用 on_set.py 四镜依次拼接的原速试片")
    return sp.Popen(
        FF
        + [
            "-i",
            path,
            "-an",
            "-vf",
            "crop=818:370:732:124,scale=in_color_matrix=bt709,format=rgb24",
            "-f",
            "rawvideo",
            "-",
        ],
        stdout=sp.PIPE,
    )


def run(video=None):
    report = poses.check()
    buf = np.zeros((380, 822, 4), np.uint8)
    surf = sk.Surface(buf)
    prior = ink.C
    try:
        ink.C = surf.getCanvas()
        with read_stream(video) if video else nullcontext() as dec:
            for name, entry in report.items():
                checked = 0
                mismatch = []
                min_alpha = 255
                for n in range(entry["frames"]):
                    solved = poses.frame(name, n)
                    x, y = solved[0][0].handle.center
                    boat = name == "oar"
                    ox, oy = x + (6 if boat else -12), y + (9 if boat else 1)
                    k = 10.1 if boat else 7.7
                    dx, dy = 409.5 - ox * k, 184.5 - oy * k
                    if dec:
                        frame = np.frombuffer(
                            dec.stdout.read(818 * 370 * 3), np.uint8
                        ).reshape(370, 818, 3)
                    for i, (arm, obj) in enumerate(solved):
                        ink.C.clear(0)
                        with move(dx, dy, k):
                            costume.near(
                                arm,
                                costume.RIVER
                                if boat
                                else costume.APRICOT
                                if name == "silk"
                                else costume.JADE,
                            )
                        ink.C.flush()
                        pts = probes(arm) * k + [dx, dy]
                        u, v = np.floor(pts).astype(int).T
                        in_frame = (u >= 0) & (u < 818) & (v >= 0) & (v < 370)
                        if not all(in_frame):
                            raise ValueError(
                                f"{name} {n} hand {i} outside detail panel"
                            )
                        alpha = buf[v, u, 3]
                        min_alpha = min(min_alpha, int(alpha.min()))
                        checked += len(pts)
                        if alpha.min() < 250:
                            raise ValueError(
                                f"{name} {n} hand {i} unpainted index or wrist"
                            )
                        if dec:
                            # Two finger pads must occlude the prop. Distinguish skin from bamboo.
                            rgb = frame[v[:2], u[:2]].astype(int)
                            if (
                                np.min(rgb[:, 0]) < 200
                                or np.min(rgb[:, 2]) < 110
                                or np.min(rgb[:, 0] - rgb[:, 1]) < 12
                            ):
                                mismatch.append((n, i, rgb.tolist()))
                entry.update(coverage_samples=checked, minimum_alpha=min_alpha)
                if dec:
                    entry.update(
                        encoded_pads=entry["poses"] * 2, bad_pads=len(mismatch)
                    )
                    if mismatch:
                        raise ValueError(
                            f"{name} encoded fingertip mismatch {len(mismatch)} {mismatch[:3]}"
                        )
            if dec and (dec.stdout.read(1) or dec.wait()):
                raise ValueError("解码帧数不符")
    finally:
        ink.C = prior
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--video", type=Path)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    out = json.dumps(run(args.video), indent=2)
    if args.report:
        args.report.write_text(out + "\n")
    print(out)
