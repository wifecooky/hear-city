"""Outlines for traditional inscriptions and the four seasons' location cards."""

from pathlib import Path
from functools import lru_cache
import skia as sk
from light import ink, draw, move, fog, rect, glow


@lru_cache(1)
def _asakusa():
    src = (
        Path(__file__).resolve().parents[2]
        / "assets"
        / "fonts"
        / "YujiSyuku-Regular.ttf"
    )
    face = sk.Typeface.MakeFromFile(str(src))
    if not face:
        raise FileNotFoundError(src)
    return face


@lru_cache(160)
def _outline(style, face_id, ch):
    # Keep a single face for the entire inscription. Extract without pixel
    # hinting so small changes in camera position move the whole glyph.
    face = _asakusa() if style == "temple" else ink.fonts[style]
    glyph = face.unicharToGlyph(ord(ch))
    if not glyph:
        raise ValueError(f"{face.getFamilyName()} 缺字 {ch} U+{ord(ch):04X}")
    font = sk.Font(face, 1000)
    font.setHinting(sk.FontHinting.kNone)
    font.setLinearMetrics(True)
    p = font.getPath(glyph)
    if p is None:
        raise ValueError(f"{face.getFamilyName()} 无轮廓 {ch}")
    return p, p.computeTightBounds(), font.measureText(ch)


def outlines(style, ch):
    face = _asakusa() if style == "temple" else ink.fonts[style]
    return _outline(style, face.uniqueID(), ch)


def _cell(style, ch, x, y, size, color, weight=0, rim=0, alpha=1):
    glyph, b, _ = outlines(style, ch)
    scale = size / max(b.width(), b.height())
    with move(x, y, scale), move(-b.centerX(), -b.centerY()):
        if rim:
            draw(glyph, "fff0d2", 0.98, weight + 2 * rim / scale)
        if weight:
            draw(glyph, color, alpha, weight)
        draw(glyph, color, alpha)


def sign(words, x, y, size, pitch, color, vertical=True, weight=10, rim=0, alpha=1):
    """Centre the ink in each cell, with optical sizes in the sign's units."""
    sizes = (size,) * len(words) if isinstance(size, (int, float)) else size
    for i, (ch, s) in enumerate(zip(words, sizes, strict=True)):
        offset = (i - (len(words) - 1) / 2) * pitch
        dx, dy = (0, offset) if vertical else (offset, 0)
        _cell("temple", ch, x + dx, y + dy, s, color, weight, rim, alpha)


def shop_letter(ch, x, y, size, color):
    # The contemporary Shibuya shop panels use a printed baseline.
    glyph, _, advance = outlines("text", ch)
    with move(x, y, size / 1000), move(-advance / 2, 0):
        draw(glyph, color)


def location(place, season, alpha):
    # Keep the paper seal, shadow and letters on the same fractional transform.
    if alpha < 0.003:
        return
    span = sum(11 if c == " " else 48 for c in place)
    with move(57, 63 + 12 * (1 - alpha)), fog(alpha):
        glow(
            36 + span * 0.5,
            28,
            288 + span * 0.53,
            "19162b",
            0.64,
            107 / (288 + span * 0.53),
        )
        rect(0, 0, 55, 57, "b93726", 0.98, 6)
        _cell("brush", season, 27.5, 28.5, 39, "fff2ce")
        x = 79
        for ch in place:
            if ch == " ":
                x += 11
                continue
            glyph, _, advance = outlines("text", ch)
            with move(x + 24, 45, 0.047), move(-advance / 2, 0):
                with move(21, 41):
                    draw(glyph, "341c2b", 0.65, 32)
                    draw(glyph, "341c2b", 0.67)
                draw(glyph, "fff9e6", 1, 8)
                draw(glyph, "fff9e6")
            x += 48
