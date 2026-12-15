"""Draw representative frames without encoding the intermediate movies."""

import film
from build import names
from finish import overlay

for scene, n in zip(names, (25, 124, 228, 328, 455, 565, 710, 810, 1005), strict=True):
    frame = film.frame(getattr(film, scene), n / film.FPS)
    film.fx.printgrain(film.ptr(frame), 1920, 1080, n)
    overlay(frame, n)
    film.jpeg(frame, f"../outputs/{scene}.jpg")
