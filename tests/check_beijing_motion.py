"""Check the edit, footing and the final approach without rendering a film."""

from math import atan, cos, pi, radians, sin

from beijing import walk
from beijing.arrival import TOUCH, Arrival
from beijing.timeline import FPS, FRAMES, SHOTS, STARTS
from beijing.wing import geometry
from film import between, clamp

EPS = 1e-6


def check_edit():
    assert STARTS[0] == 0 and STARTS[-1] == FRAMES
    assert len({shot.name for shot in SHOTS}) == len(SHOTS)
    for shot, end in zip(SHOTS, STARTS[1:], strict=True):
        assert 0 <= shot.pad and shot.cut + shot.pad <= shot.key < end, shot
    print(f"{len(SHOTS)} scenes, {FRAMES} ticks at {FPS} fps")


def check_walk():
    def sole_point(ft, u):
        x, y = ft.ankle
        c, s = cos(ft.angle), sin(ft.angle)
        return x + u * c - walk.SOLE * s, y + u * s + walk.SOLE * c

    # The heel and the toe must stay above the paving even during toe-off.
    for small in (False, True):
        for step in (23.2, 26.05, 31.4, 33.4):
            for grade in (-0.17, 0, 0.14):
                for i in range(1001):
                    phase = i / 1000
                    ft = walk.foot(phase, step, grade, small)
                    for u in (walk.HEEL, walk.TOE):
                        x, y = sole_point(ft, u)
                        assert y - grade * x < EPS, (phase, step, grade)
                    if phase <= walk.TOE_OFF:
                        # Undo the walker's forward motion to measure the same
                        # point on the pavement throughout each contact.
                        u = walk.HEEL if phase < 0.12 else walk.TOE if phase > 0.34 else 0
                        x, y = sole_point(ft, u)
                        assert abs(y - grade * x) < EPS
                        target = 0.475 * step + u * cos(atan(grade))
                        assert abs(x + 2 * phase * step - target) < EPS
    print("Walking: heel strike, flat support, toe-off and swing passed")


def clearance(t):
    """Check both projected wings, including the delayed primary tips."""
    s = Arrival(t)
    angle = radians(s.pitch * 0.61 * (1 - s.steady))

    def height(p):
        return s.y + s.z * (cos(angle) * p[1] + sin(angle) * p[0])

    rim = []
    for side in (-1, 1):
        closing = clamp(s.fold - (1 - side) * 0.021 * sin(pi * s.fold))
        for offset in (-1, 0, 1):
            wave = s.wave - offset * 0.081 * (1 - s.flare * 0.68) * (1 - s.steady)
            wing = geometry(wave, side, s.strength, s.bank, s.flare, closing, s.yaw)
            for j in range(21):
                u = j / 20
                extent = 1.065 + (0.04 + 0.044 * wing.power) * sin(u * pi) - 0.053 * wing.folded
                tip = between(wing.lead(0.49 + 0.21 * u), wing.trailing(0.61 + 0.39 * u), extent)
                rim.extend((height(tip), height(wing.trailing(u)), height(wing.lead(u))))
    pitch = radians(s.pitch)
    tail = s.y + s.z * (-(123 - 10 * s.fan) * sin(pitch) + (s.drop + 10 + 20 * s.fan) * cos(pitch))
    return min(rim), s.rail_y - max(rim), s.rail_y - tail


def check_landing():
    lower = [min(values) for values in zip(*(clearance(i / 96) for i in range(208)))]
    print("Minimum clearance at top, rail and tail", lower)
    assert min(lower) > 0
    for side in (1, -1):
        first = round(48 * TOUCH) + 1 - side
        contacts = []
        for i in range(first, 224):
            bird = Arrival(i / 48)
            x, y, opened, curl = bird.contact(side)
            assert opened == 1 and curl == 0
            contacts.append(
                (
                    (bird.x + bird.z * x - bird.rail_x) / bird.zoom,
                    (bird.y + bird.z * y - bird.rail_y) / bird.zoom,
                )
            )
        slip = max(max(coords) - min(coords) for coords in zip(*contacts))
        assert slip < EPS, (side, slip)
    assert 0 < Arrival(1.48).fold < 1 and Arrival(2.06).fold == 1
    print("Landing: feet planted and wings folded")


if __name__ == "__main__":
    check_edit()
    check_walk()
    check_landing()
