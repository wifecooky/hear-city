"""Build a complete, offline effects stem and optionally mix the local score."""

import json
import numpy as np
from scipy.io import wavfile
import synth
from foley import BUILD, R, N, render
from score import music
from media import meter

SONG = BUILD / "Nanjing-A.m4a"


def main():
    synth.generate()
    fx = render()
    report = {"foley": meter(fx), "sample_rate": R, "events": 141}
    if SONG.is_file():
        stem = music(SONG)
        final = (
            stem.astype(np.float64) * 10 ** (0.40 / 20) + fx.astype(np.float64)
        ).astype("<f4")
        if final.shape != (N, 2) or np.max(abs(final)) >= 0.96:
            raise ValueError("请检查输入原曲及混音峰值")
        wavfile.write(BUILD / "score.wav", R, stem)
        wavfile.write(BUILD / "mix.wav", R, final)
        report["mix"] = meter(final)
    else:
        print("未提供本地原曲，本次只生成拟音。")
    (BUILD / "sound.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf8"
    )
    print(report)


if __name__ == "__main__":
    main()
