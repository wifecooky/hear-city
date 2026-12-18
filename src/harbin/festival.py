from cross import *

from exhibit import people_behind, display_base


def lit_arch(t):
    a = t - 40.5
    off = 156 + 84 * a
    park(t, off)
    people_behind(t, False)
    # Faceted gateway with a back-lit plaque.
    gate = 1 + 0.176 * a
    for s in [-1, 1]:
        with move(800, 438, s * gate, gate):
            with move(0, -14):
                points = [
                    (268, -575),
                    (962, -575),
                    (960, 503),
                    (570, 464),
                    (572, -30),
                    (569, -221, 382, -269),
                    (268, -301),
                ]
                poly(
                    points,
                    lin(385, -353, 886, 248, "1d4587", "37c3ef", "267ae7", "172c85", "9bdbff"),
                )
                with clip(path(points)):
                    for m in range(-9, 8):
                        y = 69 * m
                        line(246, y, 920, y, "bdffff", 3, 0.78)
                        for n in range(4):
                            line(
                                299 + 154 * n + m % 2 * 77,
                                y,
                                299 + 154 * n + m % 2 * 77,
                                y + 69,
                                "eafaff",
                                3,
                                0.67,
                            )
                curve([(566, 416), (565, -25), (568, -206, 371, -269), (210, -312)], "bbfdff", 18)
                curve([(583, 416), (583, -32), (581, -216, 383, -282), (245, -326)], "4ce6ff", 7)
                for k in [0, 1, 2]:
                    with move(653 + k * 88, 439):
                        tower(0, 0, 74, 395 + 116 * k, "84d8ff" if k != 1 else "d79fff", 2)
                flake(613, -237, 59, "fff8c5", 0.94, 12)
    with move(800, 117 - 118 * max(0, a - 1.05) ** 1.3, 1 + 0.07 * a):
        rect(-476, -102, 952, 172, vert(-98, 62, "1b759c", "16225d", "214ba4"), 1, 24)
        for n in [0, 1]:
            line(-452, -91 + n * 148, 452, -91 + n * 148, "f9ea9d", 4)
        title("哈尔滨冰雪大世界", 0, 17, 82, 1, True, 10, "fff6c5")
        for j in [-1, 1]:
            flake(j * 411, -17, 29, cream)
    visitors(t, 602 + 89 * a, 822, 0.86, 42.65)
    with move(1465 - 84 * a, 687, 0.41 + 0.027 * a):
        oval(-12, 302, 407, 37, "0b2246", 0.71)
        display_base()
        roseice(t, True)
    snowing(t, 137)
