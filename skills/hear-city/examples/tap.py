"""Generate the example's original porcelain sound, offline. No field recording."""

import math
from pathlib import Path
import struct
import wave

if __name__ == "__main__":
    rate = 48000
    modes = [
        (903, 1, 0.43),
        (910, 0.29, 0.35),
        (1679, 0.44, 0.22),
        (2684, 0.30, 0.11),
        (4112, 0.18, 0.053),
        (6153, 0.06, 0.019),
    ]
    data = bytearray()
    for i in range(2 * rate):
        t = i / rate
        x = sum(
            amp * math.exp(-t / decay) * math.sin(math.tau * f * t)
            for f, amp, decay in modes
        )
        x *= min(t / 0.0014, 1) * min((2 - t) / 0.16, 1)
        data.extend(struct.pack("<h", round(x * 9100)))
    with wave.open(str(Path(__file__).with_name("porcelain.wav")), "wb") as f:
        f.setparams((1, 2, rate, 0, "NONE", "not compressed"))
        f.writeframes(data)
