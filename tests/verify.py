import subprocess as sp
import json
import os
import numpy as np
from scipy.io import wavfile
from scipy.signal import correlate

os.makedirs("verify", exist_ok=True)
clips = ["../outputs/听见杭州-一滴水版-精修.mp4", "../outputs/听见杭州-单人旁白版-精修.mp4"]
for j, clip in enumerate(clips):
    z = json.loads(
        sp.check_output(
            ["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", clip]
        )
    )
    v, a = z["streams"]
    print(
        clip,
        v["codec_name"],
        v["width"],
        v["height"],
        v["pix_fmt"],
        v["avg_frame_rate"],
        v["nb_frames"],
        v["duration"],
        a["codec_name"],
        a["sample_rate"],
        a["duration"],
        int(z["format"]["size"]) / 1e6,
        "MB",
        flush=True,
    )
    assert (
        v["codec_name"] == "h264"
        and a["codec_name"] == "aac"
        and int(a["sample_rate"]) == 48000
        and a["channels"] == 2
    )
    assert (
        v["nb_frames"] == "1056"
        and v["width"] == 1920
        and v["height"] == 1080
        and v["avg_frame_rate"] == "24/1"
        and abs(float(a["duration"]) - 44) < 0.01
    )
    data = sp.check_output(
        [
            "ffmpeg",
            "-hide_banner",
            "-loglevel",
            "error",
            "-xerror",
            "-i",
            clip,
            "-vn",
            "-f",
            "f32le",
            "-ar",
            "48000",
            "-ac",
            "2",
            "-",
        ]
    )
    decoded = np.frombuffer(data, dtype="<f4").reshape(-1, 2)
    src = wavfile.read(["film_audio.wav", "voice_audio.wav"][j])[1] / 32768
    n = min(len(src), len(decoded))
    corr = np.corrcoef(src[:n, 0], decoded[:n, 0])[0, 1]
    print("audio consistency", round(corr, 4), "peak", np.max(abs(decoded)), flush=True)
    assert corr > 0.96 and abs(n - 48000 * 44) < 1024
    raw = wavfile.read("one.wav")[1][:6250] / 32768.0
    x = decoded[48000:96000, 0]
    assert abs(1 + correlate(x, raw, "valid").argmax() / 48000 - 32 / 24) < 0.01
    print("first drop", 1 + correlate(x, raw, "valid").argmax() / 48000, flush=True)
    small = sp.check_output(
        [
            "ffmpeg",
            "-hide_banner",
            "-loglevel",
            "error",
            "-xerror",
            "-threads",
            "5",
            "-i",
            clip,
            "-an",
            "-vf",
            "scale=192:108",
            "-pix_fmt",
            "gray",
            "-f",
            "rawvideo",
            "-",
        ]
    )
    y = np.frombuffer(small, dtype="uint8").reshape(-1, 108, 192)
    assert len(y) == 1056
    mean = y.mean(axis=(1, 2))
    diff = abs(np.diff(y.astype("float32"), axis=0)).mean(axis=(1, 2))
    print(
        "decoded",
        len(y),
        "black frames",
        np.flatnonzero(mean < 13).tolist(),
        "frozen",
        np.flatnonzero(diff < 0.04).tolist()[:14],
        "max frame change",
        diff.max(),
        diff.argmax(),
        flush=True,
    )
    assert mean[:-12].min() > 15 and diff[:1040].min() > 0.02
    frames = [
        25,
        64,
        134,
        192,
        219,
        288,
        337,
        416,
        462,
        512,
        578,
        640,
        704,
        736,
        833,
        864,
        914,
        960,
        1019,
        1040,
    ]
    expr = (
        "select="
        + "+".join("eq(n\\," + str(v) + ")" for v in frames)
        + ",scale=416:234,tile=4x5:padding=2"
    )
    sp.run(
        [
            "ffmpeg",
            "-y",
            "-loglevel",
            "error",
            "-i",
            clip,
            "-vf",
            expr,
            "-q:v",
            "2",
            "-frames:v",
            "1",
            f"verify/{j}.jpg",
        ],
        check=True,
    )
