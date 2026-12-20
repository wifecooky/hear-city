"""Final 48 fps shot boundaries and source time in seconds."""

# Name, exclusive out, local source time. New scenes begin at local time zero.
edits = [
    ("moat", 3.375, 0),
    ("sakura", 6.25, 1.125),
    ("photographer", 9, 5.75),
    ("first", 13.5, 10.125),
    ("asakusa", 15.625, 33.5),
    ("snack", 17.25, 29.75),
    ("pagoda", 18.75, 26),
    ("fu", 20.625, 21.125),
    ("fireworks", 27.125, 23.0),
    ("second", 31.25, 30.125),
    ("scramble", 33.625, 0),
    ("ginza", 35.25, 0),
    ("ginkgo", 38.75, 35.0),
    ("table", 40.625, 40.0),
    ("third", 44.5, 43.625),
    ("station", 47.5, 0),
    ("lights", 52.75, 47.5),
    ("reverse", 56.5, 52.75),
    ("album", 61.75, 56.5),
    ("both", 67.5, 61.75),
    ("end", 72, 67.5),
]
start = {key: (edits[i - 1][1] if i else 0) for i, (key, _, _) in enumerate(edits)}
source = {k: t for k, _, t in edits}


def local(k, t):
    return t - start[k] + source[k]


def screen(k, t):
    return t - source[k] + start[k]
