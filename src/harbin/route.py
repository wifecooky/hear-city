"""Visible walkable ground in each background, including steps and lamp plinths."""

from math import sin


def path_y(place, j):
    if place == "square":
        return 699 + 13 * (j % 3)
    if place == "music":
        return 699 + 11 * (j % 3)
    if place == "market":
        return 721 + 13 * (j % 3)
    if place == "riverbank":
        return 686 + 6 * sin(21 * j)
    raise ValueError(place)


def cabin_turn(t, s):
    from design import E, bell

    return 0.81 - 0.83 * bell(t, 34.56, 0.76) if s < 0 else -0.62 + 1.45 * E(t, 33.8, 35.4)


def travel_turn(t, glance, girl):
    from design import bell

    return 0.79 - (0.53 if girl else 1.33) * bell(t, glance, 0.81)
