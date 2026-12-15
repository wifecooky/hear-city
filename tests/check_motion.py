import film as f
from math import dist

contacts = []
for s, sz, direction, pace, phase, small in [
    (368, 0.985, 1, 36, 0.05, 0),
    (405.5, 0.704, 1, 36, 0.28, 1),
    (963, 1.08, -1, 36, 0.14, 0),
    (1075, 1.035, -1, 38, 0.38, 0),
    (1500, 1.02, -1, 33, 0.53, 0),
]:
    for side in [0, 0.5]:
        prev = None
        for n in range(502, 646):
            u = n / 24 - 64 / 3
            x = s + direction * pace * u
            (dx, dy), swing, p = f.stepfoot(x, direction, sz, u, pace, phase + side, small)
            if swing < 0.0001:
                pt = (x + direction * sz * dx, f.crest(x) - 3.1 + sz * dy)
                if prev:
                    contacts.append(dist(prev, pt))
                prev = pt
            else:
                prev = None
assert max(contacts) < 0.001
print("Bridge stationary foot intervals", len(contacts), "max drift", max(contacts))
for u0, off in [(0, -0.12), (0, 0.48)]:
    old = f.plucking_hand
    old2 = f.openhand
    handpos = []
    palms = []

    def hand(p, angle, close, carry, budtilt):
        handpos.append((p, close, carry))

    def palm(x, y, t, collect):
        palms.append((x, y, collect))

    f.plucking_hand = hand
    f.openhand = palm
    f.S = 0.1
    for n in range(281, 424):
        f.frame(lambda t: f.picker(500, 500, 1.0, t, "b22211", 1, off), n / 24 - 12)
    f.plucking_hand = old
    f.openhand = old2
    dd = []
    for k in range(1, len(handpos)):
        if handpos[k - 1][2] and not handpos[k][2]:
            x, y, c = palms[k]
            dd.append((281 + k, dist(handpos[k][0], (x + 12, y - 2))))
    assert len(dd) == 2 and max(d for n, d in dd) < 2.5
    print("Tea transfers", dd)
