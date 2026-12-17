import film as f
import skia as sk
from film import move, poly, rect, paint
from pathlib import Path

font_dir = Path(__file__).resolve().parent / "assets" / "fonts"
serif = font_dir / "NotoSerifSC-Medium.otf"
didot = Path("/System/Library/Fonts/Supplemental/Didot.ttc")
FONT = {
    i: sk.Typeface.MakeFromFile(str(path))
    for i, path in {
        0: font_dir / "MaShanZheng-Regular.ttf",
        1: serif,
        3: didot if didot.is_file() else serif,
    }.items()
}
if not all(FONT.values()):
    raise RuntimeError("Could not load title fonts. Check assets/fonts.")


@f.lru_cache(80)
def font(i, sz):
    ft = sk.Font(FONT[i], sz)
    ft.setSubpixel(True)
    ft.setEdging(sk.Font.Edging.kAntiAlias)
    ft.setHinting(sk.FontHinting.kNone)
    return ft


def label(s, x, y, i, sz, c, op=1, track=0, center=False, shadow=0, stroke=0):
    if op < 0.002:
        return
    ft = font(i, sz)
    w = sum(ft.measureText(a) for a in s) + (len(s) - 1) * track
    if center:
        x -= w / 2
    for char in s:
        if shadow:
            f.C.drawString(
                char, x, y + 2.45, ft, paint("001021", 0.78 * shadow * op, 1.45, 2.9)
            )
        if stroke:
            f.C.drawString(char, x, y, ft, paint(c, op, stroke))
        f.C.drawString(char, x, y, ft, paint(c, op))
        x += ft.measureText(char) + track


def seal(x, y, z, a, txt="杭州"):
    with move(x, y, z, z, -3.6):
        rect(-18, -32, 36, 65, "c13621", a, 4)
        poly(
            [(-15, -28), (-14, 29), (14, 28), (14, -28), (-15, -28)],
            "ffeab6",
            a * 0.86,
            1.26,
        )
        for k, ch in enumerate(txt):
            label(ch, 0, -3 + 26 * k, 0, 25, "fff0c1", a, 0, True)
