"""Generate the 51 city sound cues and their motion-synchronised timings."""

import json

import numpy as np
from scipy.io import wavfile as wav
from scipy.signal import butter, sosfilt

from locations import BUILD, PROJECT
from railway import rail_nose
from traveller import strike_time

plan = json.loads((PROJECT / "film.json").read_text(encoding="utf8"))
cuts = plan["shots"]
for s in cuts:
    s["events"] = []
starts = np.cumsum([0] + [s["seconds"] for s in cuts])
r = np.random.default_rng(1222)
R = 48000
tau = 2 * np.pi


def axis(s):
    return np.arange(round(R * s)) / R


def env(t, a=0.01, b=0.01):
    z = np.minimum(np.minimum(t / a, (t[-1] - t) / b), 1)
    return z * z * (3 - 2 * z)


def unit(x):
    return x / (np.max(abs(x)) + 1e-10)


def air(t, lo, hi):
    y = sosfilt(
        butter(3, [lo, hi], fs=R, btype="bandpass", output="sos"),
        r.normal(size=t.shape),
    )
    return y / (np.std(y) + 1e-8)


def tone(f, t):
    return np.sin(f * t * tau) if np.isscalar(f) else np.sin(np.cumsum(f) * tau / R)


def add(x, a, sound, gain=1):
    i = round(a * R)
    n = min(len(sound), len(x) - i)
    if n <= 0:
        return
    x[i : i + n] += gain * sound[:n]


def cue(name, at, x, peak=0.3, pan=0, room=0.15, move=0):
    x = unit(x)
    y = np.stack([x, x], axis=1)
    for c in [0, 1]:
        for j in range(21):
            d = int(R * (0.014 + j * 0.010 + r.uniform(-0.003, 0.003)))
            if d < len(y):
                y[d:, c] += room * 0.52 * r.uniform(-1, 1) * np.exp(-j * 0.174) * x[:-d]
    y *= env(axis(len(x) / R), 0.001, 0.016)[:, None]
    p = np.linspace(pan - move, pan + move, len(x))
    y *= np.sqrt(np.maximum(0.01, 1 + np.stack([-p, p], axis=1)))
    file = name + ".wav"
    wav.write(BUILD / "audio" / file, R, (unit(y) * peak).astype("float32"))
    idx = np.searchsorted(starts, at, side="right") - 1
    cuts[idx]["events"].append(dict(file=file, at=round(at - starts[idx], 5)))


def tap(freq=320, decay=0.08, wood=0.6):
    t = axis(min(1.5, 6 * decay))
    b = 0.42 * air(t, 89, 362) * np.exp(-t / (decay * 0.71))
    for j in [1, 1.63, 2.55, 4.82]:
        b += (
            tone(freq * j * (1 + 0.1 * np.exp(-t / 0.006)), t)
            * np.exp(-t / (decay / j**0.31))
            / j
        )
    b += wood * air(t, 860, 3120) * np.exp(-t / 0.009)
    return unit(b * env(t, 0.0013, 0.018))


def ping(freq=600, decay=0.43):
    t = axis(min(3.5, decay * 6))
    z = t * 0
    for i, (k, g) in enumerate(
        [
            (1, 1),
            (1.003, 0.31),
            (2.003, 0.26),
            (2.67, 0.078),
            (3.972, 0.15),
            (5.34, 0.05),
        ]
    ):
        z += tone(freq * k, t) * g * np.exp(-t / decay * (1 + i * 0.37))
    z += 0.27 * air(t, 450, 4200) * np.exp(-t / 0.008)
    return unit(z * env(t, 0.003, 0.04))


def door(name, at, dur, gain):
    t = axis(dur + 0.41)
    u = np.clip(t / dur, 0, 1)
    v = np.sin(u * np.pi) ** 0.62
    z = air(t, 125, 435) * 0.46 + 0.21 * air(t, 457, 850) + 0.054 * air(t, 1250, 2500)
    z += tone(67 + 69 * v, t) * 0.32 + tone(112 + 168 * v, t) * 0.22
    x = v * z * (1 + 0.11 * np.cos(tau * t * 27))
    for p, g, f in [
        (0.011, 2.6, 242),
        (0.07, 1.51, 187),
        (dur - 0.044, 4.2, 125),
        (dur, 3.7, 389),
        (dur + 0.057, 1.1, 453),
    ]:
        add(x, p, tap(f, 0.047), g)
    cue(name, at, x, gain, 0, 0.32, 0.18)


def soles(n):
    t = axis(0.38)
    x = 0 * t
    add(x, 0.006, tap(r.uniform(98, 149), 0.041, 0.66), 0.9)
    add(x, 0.049, tap(r.uniform(199, 267), 0.023, 0.64), 0.34)
    x += 0.15 * air(t, 811, 2860) * env(t, 0.034, 0.1) * np.exp(-t / 0.059)
    x += 0.15 * air(t, 326, 705) * env(t, 0.006, 0.11) * np.exp(-t / 0.087)
    if n % 3 == 1:
        add(
            x,
            0.048,
            0.034 * unit(air(t, 560, 1900) * np.exp(-t / 0.036) * env(t, 0.02, 0.26)),
        )
    return x


def motor(name, at, dur, freq, peak, sweep=0.18):
    t = axis(dur)
    vel = 0.6 + 0.4 * np.sin(t * np.pi / dur)
    f = freq * (1 + 0.081 * np.cos(t * np.pi / dur) + 0.009 * np.cos(t * 7))
    x = air(t, 75, 203) * 0.51 + 0.24 * air(t, 206, 461) + air(t, 663, 1033) * 0.056
    x += tone(f, t) * 0.48 + tone(f * 2.013, t) * 0.39 + tone(3.005 * f, t) * 0.17
    cue(name, at, x * vel * env(t, 0.41 * dur, 0.43 * dur), peak, 0, 0.35, sweep)


def start():
    t = axis(2.8)
    x = t * 0
    add(x, 0, ping(441, 0.37), 0.82)
    add(x, 0.309, ping(587.33, 0.46), 1.0)
    cue("01-Lift", 0.187, x, 0.275, -0.04, 0.46)
    door("02-Slide", 0.63, 1.84, 0.217)
    for j in range(4):
        cue("03-Tread" + str(j), 1.34 + 0.512 * j, soles(j), 0.125 - 0.011 * j, -0.18)
    motor("04-Cab", 4.36, 3.27, 94, 0.139, 0.8)
    motor("05-Train", 7.218, 8.89, 81, 0.259, 0.39)
    t = axis(8.8)
    x = t * 0
    for j in range(6):
        for b, g in [(96, 0.73), (127, 0.41), (402, 0.7), (430, 0.38)]:
            lo, hi = 7.55, 17.1
            for _ in range(22):
                mid = (lo + hi) * 0.5
                if rail_nose(mid) - b - j * 509 < 479:
                    lo = mid
                else:
                    hi = mid
            add(x, mid - 7.58, tap(r.uniform(116, 138), 0.077, 0.23), g)
    x += env(t, 0.78, 0.41) * (0.131 * air(t, 83, 295) + 0.04 * air(t, 501, 1241))
    cue("06-OverBeam", 7.58, x * env(t, 0.53, 0.8), 0.34, 0, 0.32, 0.37)
    for j in range(17):
        amp = (0.211 if j % 2 == 0 else 0.159) * (1 - 0.76 * max(0, (j - 13) / 3))
        cue(
            "07-Stone%02d" % j,
            strike_time(j) - 0.006,
            soles(j),
            amp * (0.945 + 0.078 * np.sin(2.41 * j)),
            -0.31 + 0.011 * j + 0.034 * (j % 2),
            0.39,
        )
    cue("08-China", 20.43, ping(1318, 0.123), 0.125, 0.52, 0.32)
    cue("08-Bowl", 20.612, ping(982, 0.18), 0.117, 0.47, 0.41)


def cat():
    t = axis(0.65)
    u = [0, 0.075, 0.21, 0.32, 0.49, 0.65]
    f = np.interp(t, u, [412, 515, 609, 596, 452, 354]) + 2.7 * np.sin(53 * t)
    x = 0 * t
    for i in range(1, 11):
        a = np.exp(-(((f * i - 1150) / 461) ** 2)) + 0.59 * np.exp(
            -(((f * i - 2345) / 468) ** 2)
        )
        x += tone(i * f, t) * (a * 1.57 + 0.47) / i**0.77
    cue("09-Cat", 22.201, x * env(t, 0.121, 0.314), 0.09, 0.24, 0.48)


def broth():
    for i in range(2):
        t = axis(8.43)
        x = 0.033 * air(t, 153, 435) + 0.013 * air(t, 461, 746)
        for j in range(2175):
            a = r.uniform(0.02, 8.35)
            _ = r.uniform(0.3, 1.26)  # Keep the original random stream in sync
            f = np.exp(r.uniform(np.log(281), np.log(2048)))
            q = axis(r.uniform(0.028, 0.085))
            m = np.exp(-q * r.uniform(78, 195)) * env(q, 0.0013, 0.008)
            g = (0.075 + 0.92 * r.random() ** 6) * min(1, 885 / f) ** 0.54
            y = tone(f * (1 + q * r.uniform(2.4, 10.8)), q) + 0.55 * air(q, 961, 2894)
            add(x, a, y * m, g * (0.82 + 0.18 * np.cos(8.3 * a)))
        cue(
            "10-Simmer%d" % i,
            24.92,
            x * env(t, 1.14, 1.13) * (0.83 + 0.17 * env(t, 1.93, 1.46)),
            0.143,
            -0.57 + 1.14 * i,
        )
    cue("11-Rim", 29.16, ping(876, 0.207), 0.143, -0.48, 0.27)
    cue("11-Chopsticks", 29.076, tap(531, 0.038), 0.158, -0.37, 0.29)


def wheels():
    door("12-Cabin", 33.51, 1.61, 0.271)
    cue("13-Latch", 35.191, tap(458, 0.123, 0.21), 0.236, 0.11, 0.48)
    motor("14-Cable", 35.117, 8.61, 76, 0.155, 0.24)
    t = axis(9.2)
    x = 0 * t
    for i in range(21):
        a = 0.43 * i + 0.86 * (1 - np.exp(-i * 0.65))
        add(x, a, tap(r.uniform(85, 127), 0.081, 0.21), 0.8)
        add(x, a + 0.1, tap(239, 0.067, 0.12), 0.3)
    cue("15-Roll", 35.5, x * env(t, 0.69, 2.03), 0.216, -0.14, 0.51, 0.28)


def horn(at, f, amp, dur, name):
    t = axis(dur)
    freq = f * (
        0.974 + 0.026 * (1 - np.exp(-9 * t)) + 0.0012 * np.sin(21 * t) - 0.006 * t / dur
    )
    x = 0 * t
    for v in (1, 1.005, 1.497):
        for i, g in enumerate([0.85, 0.55, 0.24, 0.31, 0.112, 0.087, 0.031]):
            q = 2 * np.pi * np.cumsum(freq * v * (i + 1)) / R
            x += np.sin(q + 0.33 * i) * g * (1 if v == 1 else 0.48)
    x += 0.11 * air(t, 105, 440)
    x *= env(t, 0.244, 0.58) * np.clip(2.1 - 2.85 * t / dur, 0, 1)
    for q in range(7):
        add(x, 0.13 + 0.048 * q, x.copy(), 0.091)
    cue(name, at, x * env(t, 0.04, 0.48), amp, 0.21, 0.66, 0.17)


def wake():
    for j in range(2):
        t = axis(13.57)
        x = (
            0.26 * air(t, 103, 419)
            + 0.091 * air(t, 455, 744)
            + 0.041 * air(t, 980, 1750)
        )
        x *= (
            0.158
            + 0.61 * (0.5 + 0.5 * np.cos(t * 3 + 2 * j)) ** 2
            + 0.3 * np.cos(t * 2.7 + 4) ** 2
        )
        for k in range(607):
            a = r.uniform(0, 13.4)
            q = axis(0.12)
            f = r.uniform(285, 985)
            y = tone(f * (1 + q * r.uniform(2, 6.4)), q) + 0.68 * air(q, 670, 1483)
            add(x, a, y * np.exp(-68 * q) * env(q, 0.002, 0.03), 0.23 * r.random() ** 3)
        cue("18-Wake%d" % j, 60.73, x * env(t, 2.42, 3.52), 0.067, j * 1.3 - 0.65)


def river():
    horn(48.63, 97.98, 0.147, 2.21, "16-Call")
    motor("17-Boat", 55.25, 9.1, 73.5, 0.129, 0.61)
    wake()
    # The river advances briefly, only during the camera's downward arc.
    for i in (0, 1):
        t = axis(4.78)
        a = air(t, 82, 231) * 0.42 + air(t, 245, 536) * 0.16 + air(t, 650, 1042) * 0.031
        a *= 0.33 + 0.67 * np.sin(2.85 * t + 0.71 * i) ** 2
        for j in range(104):
            q = axis(0.142)
            dip = (
                tone(r.uniform(270, 818) * (1 + q * 4), q)
                * np.exp(-q * 68)
                * env(q, 0.002, 0.023)
            )
            add(a, r.uniform(0, 4.41), dip, 0.19 * r.random() ** 2)
        cue(
            "22-Shore%d" % i,
            51.96,
            a * env(t, 1.91, 1.94),
            0.067,
            i * 1.22 - 0.61,
            0.13,
        )
    cue("21-BellA", 71.247, ping(440, 0.39), 0.036, -0.14, 0.69)
    cue("21-BellD", 71.565, ping(587.33, 0.51), 0.047, 0.12, 0.59)
    for i in range(5):
        cue(
            "19-Return" + str(i),
            62.21 + i * 0.612,
            soles(i),
            0.113 - 0.009 * i,
            -0.45 + 0.052 * i,
            0.39,
        )
    horn(64.44, 146.85, 0.214, 2.79, "20-Whistle")


if __name__ == "__main__":
    (BUILD / "audio").mkdir(exist_ok=True)
    start()
    cat()
    broth()
    wheels()
    river()
    (BUILD / "film.json").write_text(
        json.dumps(plan, ensure_ascii=False, indent=2) + "\n", encoding="utf8"
    )
