"""Portable drawing primitives adapted from hear-city v1.6.0, src/film.py.
Coordinates use a logical canvas. A rendering process owns exactly one canvas.
"""

from contextlib import contextmanager
from functools import lru_cache
from pathlib import Path
import skia as sk

C = None
fonts = {}
_font_dir = None


def prepare(canvas, font_dir=None):
    global C, _font_dir
    C = canvas
    if fonts and font_dir == _font_dir:
        return
    fonts.clear()
    glyph_runs.cache_clear()
    regular = ([font_dir / "NotoSerifSC-Medium.otf"] if font_dir else []) + [
        Path("/System/Library/Fonts/Hiragino Sans GB.ttc"),
        Path("/System/Library/Fonts/STHeiti Medium.ttc"),
        Path("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"),
        Path("C:/Windows/Fonts/msyh.ttc"),
    ]
    fonts["text"] = next(
        (sk.Typeface.MakeFromFile(str(p)) for p in regular if p.is_file()), None
    )
    if not fonts["text"]:
        raise ValueError(
            "找不到中文字体，请用 --fonts 指向含 NotoSerifSC-Medium.otf 的目录"
        )
    brush = font_dir / "MaShanZheng-Regular.ttf" if font_dir else None
    fonts["brush"] = (
        sk.Typeface.MakeFromFile(str(brush))
        if brush and brush.exists()
        else fonts["text"]
    )
    _font_dir = font_dir


@lru_cache(maxsize=1024)
def glyph_runs(words, brush=False):
    """Use the other face for missing glyphs. Never silently draw the .notdef box."""
    primary, fallback = ("brush", "text") if brush else ("text", "brush")
    runs = []
    for char in words:
        face = next(
            (
                f
                for f in (primary, fallback)
                if fonts[f] and fonts[f].unicharToGlyph(ord(char))
            ),
            None,
        )
        if face is None:
            raise ValueError(f"字幕缺字 U+{ord(char):04X} {char!r}，请更换字体或文字")
        if runs and runs[-1][0] == face:
            runs[-1] = (face, runs[-1][1] + char)
        else:
            runs.append((face, char))
    return tuple(runs)


def text(words, x, y, size, color, center=False, alpha=1, brush=False, limit=None):
    def measure(s):
        spans = [
            (sk.Font(fonts[key], s), word) for key, word in glyph_runs(words, brush)
        ]
        return spans, sum(font.measureText(word) for font, word in spans)

    spans, width = measure(size)
    if limit and width > limit:
        spans, width = measure(size * limit / width)
    if center:
        x -= width / 2
    for font, word in spans:
        C.drawString(word, x, y, font, paint(color, alpha))
        x += font.measureText(word)


def clamp(x, a=0, b=1):
    return min(b, max(a, x))


def smooth(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def lerp(a, b, x):
    return a + (b - a) * x


def mix(a, b, t):
    t = clamp(t)
    return "".join(
        "%02x" % round(lerp(int(a[i : i + 2], 16), int(b[i : i + 2], 16), t))
        for i in [0, 2, 4]
    )


@lru_cache(4096)
def basecolor(c):
    return int(c, 16)


def co(c, a=1):
    return (basecolor(c) & 0xFFFFFF) | (int(clamp(a) * 255 + 0.5) << 24)


def cols(c):
    return [co(*z) if isinstance(z, tuple) else co(z) for z in c]


def lin(x, y, X, Y, *c, pos=None):
    return sk.GradientShader.MakeLinear([(x, y), (X, Y)], cols(c), pos)


def vert(y, Y, *c, pos=None):
    return lin(0, y, 0, Y, *c, pos=pos)


def rad(x, y, r, *c, pos=None):
    return sk.GradientShader.MakeRadial((x, y), r, cols(c), pos)


def paint(c, a=1, w=0, blur=0):
    p = sk.Paint(AntiAlias=True)
    if isinstance(c, str):
        p.setColor(co(c, a))
    else:
        p.setShader(c)
        p.setAlphaf(clamp(a))
    if w:
        p.setStyle(sk.Paint.kStroke_Style)
        p.setStrokeWidth(w)
        p.setStrokeCap(sk.Paint.kRound_Cap)
        p.setStrokeJoin(sk.Paint.kRound_Join)
    if blur > 0:
        p.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle, blur))
    return p


def rect(x, y, w, h, c, a=1, rounding=0):
    r = sk.Rect.MakeXYWH(x, y, w, h)
    if rounding:
        C.drawRoundRect(r, rounding, rounding, paint(c, a))
    else:
        C.drawRect(r, paint(c, a))


def oval(x, y, r, h, c, a=1, w=0, blur=0):
    if r <= 0 or h <= 0 or a <= 0:
        return
    C.drawOval(sk.Rect.MakeXYWH(x - r, y - h, 2 * r, 2 * h), paint(c, a, w, blur))


def dot(x, y, r, c, a=1, w=0, blur=0):
    oval(x, y, r, r, c, a, w, blur)


def line(x, y, X, Y, c, w=1, a=1):
    C.drawLine(x, y, X, Y, paint(c, a, w))


def path(pts, close=True):
    p = sk.Path()
    p.moveTo(*pts[0])
    for pt in pts[1:]:
        if len(pt) == 2:
            p.lineTo(*pt)
        elif len(pt) == 4:
            p.quadTo(*pt)
        else:
            p.cubicTo(*pt)
    if close:
        p.close()
    return p


def draw(p, c, a=1, w=0, blur=0):
    C.drawPath(p, paint(c, a, w, blur))


def poly(pts, c, a=1, w=0, blur=0):
    draw(path(pts, not w), c, a, w, blur)


def glow(x, y, r, col, a=1, s=1):
    with move(x, y, 1, s):
        dot(
            0, 0, r, rad(0, 0, r, (col, a), (col, a * 0.42), (col, 0), pos=[0, 0.34, 1])
        )


@contextmanager
def move(x=0, y=0, sc=1, sy=None, rot=0):
    C.save()
    C.translate(x, y)
    if rot:
        C.rotate(rot)
    C.scale(sc, sc if sy is None else sy)
    try:
        yield
    finally:
        C.restore()


@contextmanager
def clip(p):
    C.save()
    C.clipPath(p, True)
    try:
        yield
    finally:
        C.restore()
