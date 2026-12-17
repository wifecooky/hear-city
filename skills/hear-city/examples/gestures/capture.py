"""Optional recapture from the original, trusted local city sources (not needed to replay)."""

from math import sin, cos, tau
from pathlib import Path
import sys
import json
import argparse


def visitor(name, t):
    if name == "silk":
        import walk as v

        clock = t
        hx, hy, r, fx, fy = v.wrist(clock)
    else:
        from life import walkclock, visitor as v

        clock = walkclock(t)
        hx, hy, r, fx, fy = v.wrist(clock, name == "tea")
    x, y, q, stop = v.girl_pos(clock)
    sx = -4 + cos(tau * q - 0.4) * (1 - stop) * 5
    sy = -312 - 2 * v.E(14.1, 15.52, clock)
    p = (
        0.75 * v.expulse(clock, 16.14, 0.71) + 0.52 * v.expulse(clock, 17.77, 0.52)
        if name == "sugar"
        else 0
    )
    return sx, sy, hx - x, hy - y, r, fx - x, fy - y, p


def boat(paint):
    from course import oar

    ph, pin, hand, heel, wet, _ = oar(paint.t)
    q = sin(ph - 0.22)
    nx, ny = paint.at(-200 + 7 * q, 43 + 10 * q, 146 - 3.5 * sin(2 * ph + 0.43))
    z = paint.z

    def local(p):
        x, y = paint.at(*p)
        return (x - nx) / z, (y - ny) / z

    x, y = local(hand)
    return (
        x,
        y,
        *local(heel),
        *local(pin),
        x + 7.8 + 2 * cos(ph),
        y + 15 + 2 * cos(ph),
        *local((-206, 56, 52)),
        *local(wet),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("city", choices=["chengdu", "suzhou"])
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    sys.path.insert(0, str(args.source.resolve(strict=True)))
    plan = json.loads(Path(__file__).with_name("film.json").read_text())
    for row in plan["shots"]:
        name = row["id"]
        if (args.city == "chengdu") != (name in ("sugar", "tea")):
            continue
        data = []
        for n in range(row["seconds"] * plan["fps"]):
            t = row["source"] + n / plan["fps"]
            if name == "oar":
                from skiff import Paint
                from course import route

                points = boat(Paint(route(t), False))
            else:
                points = visitor(name, t)
            data.append(
                json.dumps([round(x, 6) for x in points], separators=(",", ":"))
            )
        args.destination.mkdir(parents=True, exist_ok=True)
        (args.destination / (name + ".jsonl")).write_text("\n".join(data) + "\n")


if __name__ == "__main__":
    main()
