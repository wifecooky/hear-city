"""Oriole flight adapted from the Beijing wing model. Coordinates run from shoulder to wrist to primaries.
The same wing and feather shafts stay attached through the landing and fold."""

from dataclasses import dataclass
from math import cos, hypot, pi, sin


from ink import clamp,clip,draw,lerp,lin,mix,path,poly,smooth
def plus(p,x,y):return p[0]+x,p[1]+y
def blend(p,q,t):return (lerp(p[0],q[0],t),lerp(p[1],q[1],t))


def quad(a, b, c, t):
    return blend(blend(a, b, t), blend(b, c, t), t)


def arc(a, b, c, d, t):
    return blend(quad(a, b, c, t), quad(b, c, d, t), t)


@dataclass
class Wing:
    a: tuple  # shoulder
    e: tuple  # elbow
    w: tuple  # carpus
    k: tuple  # manus
    d: tuple  # first primary
    t: tuple  # innermost primary
    u: tuple  # secondaries
    b: tuple  # scapulars
    side: int
    folded: float
    power: float
    angle: float

    def lead(self, v):
        if v < 0.61:
            return quad(self.a, self.e, self.w, v / 0.61)
        s = (v - 0.61) / 0.39
        return quad(self.w, self.k, self.d, s)

    def trailing(self, v):
        if v < 0.61:
            return quad(self.b, self.u, self.t, v / 0.61)
        s = (v - 0.61) / 0.39
        # Rounded, swept primary fan. Narrowed during the return stroke.
        dx = self.d[0] - self.t[0]
        dy = self.d[1] - self.t[1]
        q = self.folded
        a = plus(self.t, -(0.20 * abs(dx) + 3) * (1 - q) - 12 * q, dy * 0.449 + 6.48 * sin(pi * q))
        b = plus(
            self.d,
            lerp(-dx * 0.61, -0.52 * abs(dx), smooth(q / 0.29)) * (1 - q) - dx * 0.41 * q,
            dy * 0.046 + 12.7 * sin(pi * q) + 4.8 * q,
        )
        return arc(self.t, a, b, self.d, s)

    def panel(self, v, f):
        return blend(self.lead(v), self.trailing(v), f)


def geometry(ph, side, strength, bank, brake=0, closing=0, yaw=0.241):
    # The elbow leads on recovery. During the power stroke the wrist moves
    # forward, with the longest primaries trailing in both time and space.
    p = strength
    up = p * smooth(0.51 + 0.61 * cos(ph - 0.07))
    down = p * smooth(0.53 - 0.67 * cos(ph - 0.21))
    angles = [
        0.105 + p * (0.136 + 1.02 * sin(ph + 0.13)),
        0.048 + p * (0.13 + 1.12 * sin(ph - 0.24)),
        0.006 + p * (0.071 + 1.23 * sin(ph - 0.57)),
        -0.05 + p * (0.07 + 1.26 * sin(ph - 0.88)),
    ]
    # Angle the stroke plane to arrest forward speed. Avoid a vertical
    # excursion below the feet near the perch.
    lens = (24, 34, 26, 60)
    y = -10
    z = 0
    positions = []
    for j, (angle, length) in enumerate(zip(angles, lens)):
        angle = lerp(angle, 0.666 + 0.45 * sin(ph + 0.13 - j * 0.32), brake)
        reach = length * (1 - (0.2 if j == 1 else 0.105 if j == 2 else 0.04) * up)
        y -= reach * sin(angle)
        z += reach * cos(angle)
        positions.append((y, z))

    def project(i, x):
        h, r = positions[i]
        slant = 0.332 + bank
        return (x + side * (yaw * r + 4), h + side * (slant * r + 1.9))

    a = (11 + 3 * side, -9 + side * 2)
    e = project(0, 14 - 13 * up + 2 * down - 4 * brake)
    w = project(1, -2 - 19 * up + 9 * down - 4 * brake)
    k = project(2, -4 - 23 * up + 12 * down - 6 * brake)
    d = project(3, -33 - 28 * up + 22 * down - 4 * brake)
    # Vary the visible chord as the dorsal surface turns edge-on.
    t = plus(w, -63 + 11 * up + 3 * down + 4 * brake, (d[1] - w[1]) * 0.108 + 5 + 4 * up)
    u = plus(e, -80 + 11 * up + 6 * down, 5)
    b = (-42, -1 + 3 * side)
    if closing > 0:
        # Radius, ulna and primaries sweep backwards at different times.
        # The wingtip moves on a long arc behind the wrist.
        def fold(P, Q, delay=0.0, back=0, rise=0):
            v = smooth((closing - delay) / (1 - delay))
            s = sin(v * pi)
            return plus(blend(P, Q, v), -s * back, -s * rise)

        a = fold(a, (25, -6), 0, 0, 1)
        e = fold(e, (28, -29), 0, 1, 4)
        w = fold(w, (-23, -17), 0.044, 21, 4)
        k = fold(k, (-52, -8.3), 0.093, 32, 5)
        d = fold(d, (-83.7, 10.6), 0.133, 42, 2)
        t = fold(t, (-44, 15), 0.064, 24, -2)
        u = fold(u, (29, 24), 0, 9, -3)
        b = fold(b, (25, -6), 0, 4, -3)
    return Wing(a, e, w, k, d, t, u, b, side, smooth(closing), down, ph)


def feather(start, tip, diff, color, edge, high, detail, sweep, split):
    dx, dy = diff
    size = max(1.1, hypot(dx, dy))
    # Axes follow their individual tips. Adjacent vanes overlap up to
    # the last few percent of each shaft.
    a, b = tip[0] - start[0], tip[1] - start[1]
    n = max(0.2, hypot(a, b))
    nx, ny = -b / n, a / n
    if nx * dx + ny * dy < 0:
        nx, ny = -nx, -ny
    w = min(size * 0.62 + 1, 7.21, n * 0.29)
    sx, sy = 0.76 * dx + 0.24 * nx * w, 0.76 * dy + 0.24 * ny * w

    def pt(k, u=0):
        bend = 4 * k * (1 - k) * sweep
        return (start[0] + a * k + sx * u + bend * nx, start[1] + b * k + sy * u + bend * ny)

    h = 0.73 if split else 0.81
    poly(
        [
            pt(0, -0.49),
            (*pt(0.29, -1.08), *pt(0.82, -0.98), *pt(0.979, -h * 0.51)),
            (*pt(1.002, -0.19), *pt(1.009, 0.04), *pt(0.996, 0.298)),
            (*pt(0.974, h), *pt(0.736, 1.01), *pt(0.35, 0.86)),
            pt(0.0, 0.52),
        ],
        lin(*start, *tip, color, edge) if detail else edge,
    )
    if detail and n > 7:
        poly(
            [pt(0.06, 0.03), (*pt(0.47, 0.01), *pt(0.79, -0.052), *pt(0.968, 0.016))],
            high,
            0.54 if split else 0.39,
            0.65,
        )
        if n > 19:
            poly(
                [pt(0.49, 0.45), (*pt(0.78, 0.55), *pt(0.973, 0.34), *pt(0.994, 0.067))],
                high,
                0.31,
                0.46,
            )


def plumage(r, white=False, level=1, shadow=False):
    near = r.side > 0
    if shadow:
        ink = base = lit = mid = primary = "21172d"
    elif white:
        ink, base, lit, mid, primary = (
            ("77768b", "eee1c7", "fff5d4", "bebabe", "b7bbc2")
            if near
            else ("787b93", "acb5be", "fdf2dc", "949ab0", "9ea5b6")
        )
    else:
        ink, base, lit, mid, primary = (
            ("142032", "313446", "ffc535", "273841", "101d2e")
            if near
            else ("0c1725", "1a303c", "da8a28", "182534", "0f1a2f")
        )
    detail = level >= 2 and not shadow
    closed = r.folded
    # Keep the underside solid even where the wrist is seen in profile.
    if level == 0:
        poly(
            [
                r.a,
                (*r.e, *r.w),
                (*r.k, *r.d),
                (*r.trailing(0.86), *r.trailing(0.72), *r.t),
                (*r.u, *r.b),
            ],
            mid,
        )
        if shadow:
            for i in range(6):
                v = 0.696 + 0.058 * i
                p, q = r.trailing(v - 0.026), r.trailing(min(1, v + 0.026))
                tip = blend(r.w, r.trailing(v), 1.068)
                poly([r.w, p, (*tip, *tip, *q)], ink)
        else:
            poly(
                [r.a, (*r.e, *r.w), r.lead(0.795), r.trailing(0.69), (*r.u, *r.b)],
                lin(*r.a, *r.w, base, lit),
            )
            if near:
                poly([r.panel(0.415, 0.065), r.panel(0.38, 0.85)], ink, 0.72, 4)
        return
    index = [i * 0.041 for i in range(25)]
    face = [r.lead(v) for v in index] + [r.d]
    back = [blend(r.w, r.trailing(v), 0.91 if v > 0.61 else 1) for v in index[::-1]]
    poly(face + back, lin(*r.a, *r.d, base, mid, ink))
    # Rounded secondaries and longer, more widely separated primaries.
    N = 10 if detail else 7
    for row in (0, 1):
        count = N if row else N - 1
        step = (0.39 if row else 0.61) / count
        start = 0.61 if row else 0
        for i in range(count):
            j = (i + 0.44) / count
            v = start + (i + 0.48) * step
            t = r.trailing(v)
            a, b = r.trailing(max(0, v - step * 0.56)), r.trailing(min(1, v + step * 0.56))
            diff = (b[0] - a[0], b[1] - a[1])
            if row:
                s = r.lead(0.49 + 0.21 * j)
                stretch = 0.065 + (0.04 + 0.044 * r.power) * sin(j * pi) - 0.053 * closed
                tip = blend(s, t, 1 + stretch)
                shade = mix(primary, mid, 0.21 * (i % 2)) if detail else primary
            else:
                s = r.lead(0.085 + 0.51 * j)
                tip = blend(s, t, 1.018 + 0.036 * sin(pi * j))
                shade = mix(mid, ink, 0.26 + 0.105 * (i % 2)) if detail else mid
            feather(
                s,
                tip,
                diff,
                base,
                shade,
                lit,
                detail,
                (1.67 if row else 1.18) * (1 - closed * 0.65),
                row,
            )

    # The coverts ride above the shafts and follow the same chord during the fold.
    def border(v):
        return r.panel(
            v, 0.64 + 0.11 * sin(pi * (v + 0.05) / 0.79) - 0.18 * smooth((v - 0.53) / 0.22)
        )

    edge = [r.lead(i * 0.76 / 19) for i in range(20)]
    aft = [border(i * 0.747 / 19) for i in reversed(range(20))]
    cape = path(edge + aft)
    draw(cape, lin(*r.lead(0.4), *r.trailing(0.42), lit, base, mid))
    with clip(cape):
        if detail:
            for i in range(3):
                for j in range(9):
                    v = 0.027 + 0.072 * j + 0.021 * (i % 2)
                    a = r.panel(v - 0.056, 0.177 + i * 0.18)
                    b = r.panel(v, 0.293 + i * 0.18)
                    c = r.panel(v + 0.047, 0.157 + i * 0.18)
                    poly([a, (*b, *b, *c)], lit, 0.47 - i * 0.076, 0.91)
        for v in (0.425, 0.551):
            outer = [r.panel(v - 0.071 * n / 10, 0.087 + n * 0.081) for n in range(11)]
            inner = [
                r.panel(v - 0.071 * n / 10 + 0.035 + 0.035 * sin(n * 0.19), 0.083 + n * 0.081)
                for n in reversed(range(11))
            ]
            poly(outer + inner, ink, 0.83 if not white else 0.37)
        poly(edge, lit, 0.62, 3.32)
    poly(
        [r.a, (*r.e, *r.w), (*r.k, *r.d)],
        "ffe4aa" if near else lit,
        0.76,
        1.12 if level < 3 else 0.82,
    )
    if near and closed < 1:
        h = clamp((r.w[1] - r.a[1]) / 21, -1, 1)
        # The shoulder coverts sit across the seam at every elevation.
        m = blend(r.a, r.b, 0.495)
        pp = [
            r.b,
            (
                r.b[0] + 11.5 * (1 - closed),
                r.b[1] - 14 * h * (1 - closed),
                r.a[0] + 5 * (1 - closed),
                r.a[1] - 12 * h * (1 - closed),
                *r.a,
            ),
            (*plus(r.a, 0, 9 * h * (1 - closed)), *plus(m, 0, 12 * h * (1 - closed)), *r.b),
        ]
        poly(pp, lin(m[0], m[1] - 13, m[0], m[1] + 14, (base, 0.12), base, (mid, 0.18)), 1 - closed)
    if level == 3:
        poly(
            [r.a, (*r.panel(0.17, 0.026), *r.panel(0.37, 0.035), *r.panel(0.54, 0.079))],
            lit,
            0.6,
            0.7,
        )
