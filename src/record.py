"""Optional online re-recording. The normal film build uses bundled WAVs."""

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def record():
    lines = (ROOT / "assets/voice/lines.txt").read_text(encoding="utf-8").splitlines()
    out = ROOT / "build/voice-takes"
    out.mkdir(exist_ok=True, parents=True)
    for index, line in enumerate(lines, 1):
        mp3 = out / f"{index}.mp3"
        subprocess.run(
            [
                "edge-tts",
                "--voice",
                "zh-CN-XiaoxiaoNeural",
                "--rate=-10%",
                "--pitch=-7Hz",
                "--text",
                line.strip(),
                "--write-media",
                str(mp3),
            ],
            check=True,
            timeout=40,
        )
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-loglevel",
                "error",
                "-i",
                str(mp3),
                "-ar",
                "48000",
                "-ac",
                "1",
                str(mp3.with_suffix(".wav")),
            ],
            check=True,
        )
        print(f"{index}/{len(lines)}  {line}")


if __name__ == "__main__":
    record()
