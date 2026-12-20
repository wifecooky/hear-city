"""Measure dark lettering in two Tokyo shots. Only valid for the 72 s 1080p48 cut."""

import argparse
import json
from pathlib import Path
import subprocess as sp
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from ink import smooth
from media import FF, picture


def measure(video, first, count, chars, x, y, k, start, pitches):
    raw = sp.check_output(
        [
            *FF,
            "-ss",
            str(first / 48),
            "-i",
            video,
            "-frames:v",
            str(count),
            "-an",
            "-vf",
            "crop=704:456:698:386",
            "-pix_fmt",
            "rgb24",
            "-f",
            "rawvideo",
            "-",
        ]
    )
    tracks = {c: [] for c in chars}
    for i, im in enumerate(
        np.frombuffer(raw, dtype=np.uint8).reshape(count, 456, 704, 3)
    ):
        u = start + i / 48
        z = (
            1
            if chars == "雷門"
            else 1.17 - 0.15 * smooth((i / (count - 1) + 0.3) / 1.42)
        )
        scale = 1.2 * (1 + 0.019 * u) * z
        cx = scale * x + 1.2 * (-18 * u * z + 375 * (1 - z)) - 698
        cy = scale * y + 1.2 * (-8 * u * z + 374 * (1 - z)) - 386
        ix = (np.arange(704) + 0.5 - cx) / (scale * k)
        iy = (np.arange(456) + 0.5 - cy) / (scale * k)
        for c, (shift, hh) in zip(chars, pitches):
            col = np.abs(ix) < (78 if chars == "雷門" else 55)
            row = np.abs(iy - shift) < hh
            red = im[row][:, col, 0].astype("float32")
            weights = np.clip((125 - red) / 87, 0, 1)
            if weights.sum() <= 80:
                raise ValueError(f"第 {first + i} 帧未识别出 {c}，请核对剪辑版本")
            tracks[c].append(
                (
                    weights.sum(0) @ ix[col] / weights.sum(),
                    weights.sum(1) @ iy[row] / weights.sum(),
                    scale * k,
                )
            )
    for c, pts in tracks.items():
        # Estimate each glyph's fixed centre in the moving lantern's coordinate system.
        arr = np.array(pts)
        expected = np.median(arr[:, :2], axis=0)
        positions = (
            np.column_stack([arr[:, :2], np.tile(expected, (count, 1))]) * arr[:, 2:3]
        )
        yield dict(
            text=c,
            lang="ja",
            role="浅草题字",
            font="YujiSyuku-Regular.ttf",
            first=first,
            positions=positions.round(4).tolist(),
        )


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("video", type=Path)
    cli.add_argument("out", type=Path)
    args = cli.parse_args()
    info = picture(args.video, fps=48, seconds=72, aspect="16:9")
    if info["width"] != 1920:
        cli.error("需要东京 1080p48 原片")
    data = json.loads(
        Path(__file__).with_name("typography.json").read_text(encoding="utf8")
    )
    data["labels"].extend(
        measure(
            args.video, 648, 102, "雷門", 800, 503, 0.84, 0.5, [(-72.5, 68), (68.5, 67)]
        )
    )
    data["labels"].extend(
        measure(
            args.video,
            828,
            72,
            "小舟町",
            957,
            551,
            0.421,
            1,
            [(-93, 43), (-1, 45), (91, 44)],
        )
    )
    with args.out.open("x", encoding="utf8") as f:
        json.dump(data, f, ensure_ascii=False)


if __name__ == "__main__":
    main()
