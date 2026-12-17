"""Portrait cut checks. The full-size source stays untouched."""

from pathlib import Path
import json
import sys
import subprocess as sp
from fractions import Fraction
from math import sin, cos, radians, floor
import numpy as np
from media import FF, streams
from assemble import BUILD, movies, validate_mix
from continuity import analyse, tread_clearance
from day9 import train_cam
from traveller import foot, step_at, step_point
from railway import rail_nose, carriage_pose
from supper import shade, kettle
from river9 import ferry, suspension


def hash_audio(p):
    return sp.check_output(
        [
            *FF,
            "-i",
            p,
            "-map",
            "0:a:0",
            "-c:a",
            "copy",
            "-f",
            "hash",
            "-hash",
            "sha256",
            "-",
        ],
        text=True,
    ).strip()


def verify(p, nw, audio):
    v, a = streams(p)
    assert (
        v["pix_fmt"] == "yuv420p"
        and v["codec_name"] == "h264"
        and v["width"] == nw
        and v["height"] == nw * 16 // 9
    )
    assert (
        v["avg_frame_rate"] == v["r_frame_rate"] == "48/1"
        and v["display_aspect_ratio"] == "9:16"
    )
    assert (
        float(v["duration"]) == 75
        and float(a["duration"]) == 75
        and float(v["start_time"]) == float(a["start_time"]) == 0
    )
    assert (
        a["codec_name"] == "aac" and a["channels"] == 2 and a["sample_rate"] == "48000"
    )
    assert hash_audio(p) == audio
    frames = sorted(
        [
            int(i)
            for i in sp.check_output(
                [
                    "ffprobe",
                    "-v",
                    "error",
                    "-select_streams",
                    "v",
                    "-show_entries",
                    "packet=pts",
                    "-of",
                    "csv=p=0",
                    p,
                ],
                text=True,
            ).split()
        ]
    )
    assert len(frames) == 3600 and all(
        Fraction(v["time_base"]) * pts * 48 == j for j, pts in enumerate(frames)
    )
    raw = sp.check_output(
        [
            *FF,
            "-i",
            p,
            "-map",
            "0:v:0",
            "-an",
            "-vf",
            "scale=90:160:flags=area",
            "-fps_mode",
            "passthrough",
            "-pix_fmt",
            "rgb24",
            "-f",
            "rawvideo",
            "-",
        ]
    )
    data = np.frombuffer(raw, dtype=np.uint8).reshape(-1, 160, 90, 3)
    assert data.shape[0] == 3600
    r, g, b = [data[:, :, :, i] for i in range(3)]
    exposed = np.count_nonzero((r > 192) & (g < 47) & (b > 186), axis=(1, 2))
    y = data.mean(axis=3, dtype=np.float32)
    d = np.mean(abs(y[1:] - y[:-1]), axis=(1, 2))
    print(
        p.name,
        "sentinel pixels max",
        exposed.max(),
        "darkest pre-fade",
        y[:3485].mean(axis=(1, 2)).min(),
        "max deltas",
        [(round((j + 1) / 48, 3), round(float(d[j]), 1)) for j in d.argsort()[-12:]],
    )
    assert not exposed.any()
    assert y[:3485].mean(axis=(1, 2)).min() > 14
    edges = [
        r1 for r1 in (y[:3479, :, 0], y[:3479, :, -1], y[:3479, 0, :], y[:3479, -1, :])
    ]
    print("edge floor", [round(float(k.mean(axis=1).min()), 2) for k in edges])
    return dict(
        file=p.name,
        bytes=p.stat().st_size,
        width=v["width"],
        height=v["height"],
        frames=len(data),
        fps=48,
        seconds=75,
        original_audio=audio,
        max_missing_pixels=int(exposed.max()),
        first_frame=float(v["start_time"]),
    )


def geometry():
    rows = []

    def add(kind, name, start, stop, fn, **opts):
        rows.append(
            dict(
                kind=kind,
                name=name,
                first=start,
                samples=[fn(n / 48) for n in range(start, stop)],
                **opts,
            )
        )

    def tread(t):
        q = step_at(t)
        x, y, k, phase, theta = foot(q, floor(q) % 2)
        a, b = step_point(k)
        return x, y, a + 21, b

    treads = [(x - 34, x + 34, y) for x, y in (step_point(k) for k in range(-4, 23))]

    def edges(t, i):
        q = step_at(t)
        x, y, k, phase, a = foot(q, i)
        c, s = cos(radians(a)), sin(radians(a))
        return [
            (x + u * c - v * s, y + u * s + v * c)
            for u, v in ((-37, 0), (0, 0), (4, -1.7))
        ]

    add("contact", "支撑脚换重", 773, 1200, tread, tolerance=0.1)
    for i in range(2):
        add(
            "clearance",
            f"鞋底 {i}",
            773,
            1200,
            lambda t: [tread_clearance(edges(t, i), treads)],
            tolerance=0.1,
        )

    def match(t):
        x, y, r = shade(t)
        a, b, z = kettle(t)
        return x + r, y, a + 387 * z, b

    add("contact", "灯笼与铜锅同侧边缘", 1223, 1226, match, tolerance=2)

    def train(t):
        n = rail_nose(t)
        cam, z, y0 = train_cam(t)
        x, y, deg = carriage_pose(n)
        # Subtract tracking and dolly from the motion test. Separately enforce
        # screen bounds for the leading car once it has cleared the building.
        dx, dy = 249 * cos(radians(deg)), 249 * sin(radians(deg))
        a, b = x, y - 86
        nose = (x + dx - cam) * z
        tail = (x - dx - cam) * z
        assert 0 < nose < 900 and 0 < y0 + (y - 589) * z < 1600
        if n >= 978:
            assert 0 < tail < nose

        return a, b, a + dx, b + dy, a - dx, b - dy, min(1, max(0, (n - 479) / 499))

    add("travel", "跟拍首节单轨", 390, 740, train)

    def cabin(t):
        x, y, z = suspension(t)
        return x, y + 171 * z, x + 190 * z, y + 171 * z, x - 173 * z, y + 171 * z, 1

    add("travel", "索道过江", 2122, 2505, cabin)

    def boat(t):
        x, y, z = ferry(t)
        y += 2 * sin(t * 2) * z
        return x, y, x + 140 * z, y, x - 126 * z, y, 1

    add("travel", "游船换岸", 2870, 3090, boat)
    report = analyse(dict(fps=48, tracks=rows), 48, 3600)
    print("geometry", [(x["name"], x["review"]) for x in report["tracks"]])
    return report


if __name__ == "__main__":
    source, folder = map(Path, sys.argv[1:])
    validate_mix(source)
    original = hash_audio(source)
    data = [
        verify(p, w, original)
        for p, w in zip(movies(source, folder), (1080, 720), strict=True)
    ]
    checks = geometry()
    report = BUILD / "verification.json"
    report.write_text(
        json.dumps(dict(movies=data, motion=checks), ensure_ascii=False, indent=2)
        + "\n",
        encoding="utf-8",
    )
    if checks["issues"]:
        raise ValueError(f"请复核竖屏动作轨迹，详见 {report}")
    print(report)
