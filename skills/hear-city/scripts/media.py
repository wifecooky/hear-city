"""Local-only media helpers. No account credentials or service calls."""

from contextlib import contextmanager
from fractions import Fraction
import json
from pathlib import Path
import subprocess as sp
from tempfile import TemporaryDirectory

import numpy as np

from framing import ASPECTS, size

RATE = 48000
FF = ["ffmpeg", "-hide_banner", "-nostdin", "-xerror", "-v", "error"]
PCM = ["-ar", str(RATE), "-ac", "2", "-f", "f32le"]
FORMATS = {size(aspect, short): aspect for aspect in ASPECTS for short in (1080, 720)}


def local(path):
    p = Path(path).resolve(strict=True)
    if not p.is_file():
        raise ValueError(f"找不到文件 {p}")
    return p


@contextmanager
def stage(dest):
    dest = dest.absolute()
    if dest.exists() or dest.is_symlink():
        raise ValueError(f"不会覆盖已有目录 {dest}。请改用新的目录名。")
    dest.parent.mkdir(exist_ok=True, parents=True)
    with TemporaryDirectory(dir=dest.parent, prefix=".hear-city-") as tmp:
        out = Path(tmp) / "ready"
        out.mkdir()
        yield out
        if dest.exists() or dest.is_symlink():
            raise ValueError(f"目录已被创建 {dest}")
        out.rename(dest)


def streams(path):
    return json.loads(
        sp.check_output(
            ["ffprobe", "-v", "error", "-show_streams", "-of", "json", local(path)]
        )
    )["streams"]


def picture(path, audio=True, fps=None, seconds=None, *, aspect=None):
    data = streams(path)
    videos = [i for i in data if i["codec_type"] == "video"]
    sounds = [i for i in data if i["codec_type"] == "audio"]
    if len(videos) != 1 or len(sounds) != int(audio):
        raise ValueError(f"{path} 需要一条画面和 {int(audio)} 条音轨")
    v = videos[0]
    rate = Fraction(v["avg_frame_rate"])
    if rate.denominator != 1 or rate <= 0 or (fps is not None and rate != fps):
        raise ValueError(f"帧率不符 {rate}，预期 {fps or '固定整数帧率'}")
    shape = (v["width"], v["height"])
    if v["codec_name"] != "h264" or shape not in FORMATS or v["pix_fmt"] != "yuv420p":
        raise ValueError("母片要求 16:9 或 9:16、短边 1080 或 720、H.264、yuv420p")
    actual = FORMATS[shape]
    if aspect is not None and aspect != actual:
        raise ValueError(f"{path} 画幅为 {actual}，预期 {aspect}")
    rotations = [v.get("tags", {}).get("rotate", 0)]
    rotations.extend(d.get("rotation", 0) for d in v.get("side_data_list", []))
    if any(float(r) % 360 for r in rotations) or v.get("sample_aspect_ratio") not in (
        None,
        "N/A",
        "1:1",
    ):
        raise ValueError("请输出方形像素、无旋转标记的原生横屏或竖屏视频")
    stamps = sp.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-select_streams",
            "v:0",
            "-show_entries",
            "packet=pts",
            "-of",
            "json",
            local(path),
        ]
    )
    pts = sorted(int(packet["pts"]) for packet in json.loads(stamps)["packets"])
    step = Fraction(v["time_base"]) * rate
    if not pts or any(t * step != i for i, t in enumerate(pts)):
        raise ValueError(f"{path} 帧时间戳没有从零连续递增")
    length = Fraction(len(pts), int(rate))
    if seconds is not None and length != Fraction(str(seconds)):
        raise ValueError(f"时长不符 {float(length):.3f} 秒，预期 {seconds} 秒")
    if abs(float(v["duration"]) - float(length)) > 0.001:
        raise ValueError("视频流时长和帧数不符")
    if audio:
        a = sounds[0]
        if (a["codec_name"], a["channels"], int(a["sample_rate"])) != ("aac", 2, RATE):
            raise ValueError("发布文件需要 48 kHz AAC 立体声")
        if (
            abs(float(a["duration"]) - float(length)) > 1024 / RATE
            or abs(float(a["start_time"])) > 0.001
        ):
            raise ValueError("音画起点不同或时长偏差超过一个 AAC 音频帧")
    return {
        "width": shape[0],
        "height": shape[1],
        "aspect": actual,
        "fps": int(rate),
        "frames": len(pts),
        "seconds": float(length),
    }


def pcm(path, seconds, *, wide=False):
    n = round(seconds * RATE)
    # Preserve 64-bit effect stems until after summing. Decoded AAC checks use f32.
    sample_format = "f64le" if wide else "f32le"
    raw = sp.check_output(
        [
            *FF,
            "-i",
            local(path),
            "-map",
            "0:a:0",
            "-t",
            str(seconds + 0.5),
            *PCM[:-1],
            sample_format,
            "-",
        ]
    )
    a = np.frombuffer(raw, dtype="<f8" if wide else "<f4").reshape(-1, 2)
    if abs(len(a) - n) > 1024:
        raise ValueError(
            f"{path} 音轨未对齐 {seconds:g} 秒，请先剪辑、补好余音并导出等长分轨"
        )
    if not np.isfinite(a).all():
        raise ValueError("音轨有非有限采样值")
    return np.pad(a[:n], ((0, max(n - len(a), 0)), (0, 0)))


def meter(a):
    result = sp.run(
        [
            "ffmpeg",
            "-nostdin",
            "-hide_banner",
            "-nostats",
            *PCM,
            "-i",
            "-",
            "-af",
            "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json",
            "-f",
            "null",
            "-",
        ],
        input=a.astype("<f4", copy=False).tobytes(),
        stderr=sp.PIPE,
        check=True,
    )
    info = result.stderr.decode(errors="replace")
    block = json.loads(info[info.rfind("{") : info.rfind("}") + 1])
    return float(block["input_i"]), float(block["input_tp"])


def video_hash(path):
    return (
        sp.check_output(
            [
                *FF,
                "-i",
                local(path),
                "-map",
                "0:v:0",
                "-c:v",
                "copy",
                "-f",
                "hash",
                "-hash",
                "sha256",
                "-",
            ],
            text=True,
        )
        .strip()
        .split("=")[-1]
    )


def guard(fn):
    try:
        fn()
    except (
        ValueError,
        OSError,
        KeyError,
        sp.CalledProcessError,
        ZeroDivisionError,
    ) as e:
        raise SystemExit(f"未完成：{e}") from None
