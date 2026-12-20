"""Rebuild the Suzhou and Chongqing effects used for the Tokyo edit.

Run as a separate process. Keep the shared samplers' scratch files entirely
under build/tokyo. The 17 stone steps advance the original workprint's PCG64
sequence up to the first porcelain strike.
"""

import json
from pathlib import Path
import runpy
import sys

from nanjing import synth

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BUILD = ROOT / "build/tokyo"


def transport():
    synth.AUDIO = BUILD / "audio"
    synth.AUDIO.mkdir(parents=True, exist_ok=True)
    synth.resume("tread")
    synth.cue("03-Tread1", synth.soles(1), 0.125 - 0.011, -0.18)
    synth.resume("traffic")
    synth.motor("04-Cab", 3.27, 94, 0.139, 0.8)
    synth.motor("05-Train", 8.89, 81, 0.259, 0.39)
    synth.resume("stone")
    for j in range(17):
        peak = (0.211 if j % 2 == 0 else 0.159) * (1 - 0.76 * max(0, (j - 13) / 3))
        synth.cue(
            f"07-Stone{j:02d}", synth.soles(j), peak, -0.22 + 0.04 * (j % 2), 0.47
        )
    synth.cue("08-China", synth.ping(1318, 0.123), 0.125, 0.52, 0.32)
    # State after the cabin door in the Chongqing workprint.
    synth.r.bit_generator.state = json.loads(
        (HERE / "sources/latch-state.json").read_text()
    )
    synth.cue("13-Latch", synth.tap(458, 0.123, 0.21), 0.236, 0.11, 0.48)


def sculling():
    folder = ROOT / "src/suzhou"
    sys.path.insert(0, str(folder))
    import locations

    locations.BUILD = BUILD
    runpy.run_path(str(folder / "foley.py"))


if __name__ == "__main__":
    transport()
    sculling()
