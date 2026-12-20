"""Preflight the exact face used to draw each inscription and its anchor track."""

import math
from pathlib import Path

import skia

from audit_common import frame_id, inside, label, number, parser, read, records, run


def check(data, fonts):
    faces, groups, review, details = {}, {}, [], []
    for item in records(data["labels"]):
        text = label(item["text"])
        lang, role, font = (label(item[k]) for k in ("lang", "role", "font"))
        key = (lang, role)
        ref = groups.setdefault(key, font)
        if ref != font:
            review.append(
                dict(
                    kind="mixed_face",
                    text=text,
                    expected=ref,
                    font=font,
                    lang=lang,
                    role=role,
                )
            )
        if font not in faces:
            face = skia.Typeface.MakeFromFile(str(inside(fonts, font)))
            if face is None:
                raise ValueError(f"无法打开字体 {font}")
            faces[font] = face
        face = faces[font]
        missing = sorted(
            {ch for ch in text if not ch.isspace() and not face.unicharToGlyph(ord(ch))}
        )
        if missing:
            review.append(
                dict(
                    kind="missing_glyph",
                    text=text,
                    font=font,
                    missing=[f"{ch} U+{ord(ch):04X}" for ch in missing],
                )
            )
        row = dict(
            text=text,
            lang=lang,
            role=role,
            font=font,
            family=face.getFamilyName(),
            tracking="not_sampled",
        )
        # Compare the same pivot in output pixels after applying the camera transform.
        if "positions" in item:
            first = frame_id(item["first"])
            limit = number(item.get("tolerance", 0.5))
            pairs = records(item["positions"])
            if len(pairs) < 2 or limit < 0:
                raise ValueError("文字跟踪至少两帧，容差不能为负数")
            errors = []
            for sample in pairs:
                x, y, ax, ay = map(number, sample)
                errors.append(math.hypot(x - ax, y - ay))
            peak = max(errors)
            row.update(tracking=len(errors), max_error=round(peak, 4))
            if peak > limit:
                review.append(
                    dict(
                        kind="anchor_drift",
                        text=text,
                        frame=first + errors.index(peak),
                        pixels=round(peak, 4),
                    )
                )
        details.append(row)
    return dict(labels=details, review=review)


if __name__ == "__main__":
    cli = parser("核对语种与用途、缺字、相对锚点的文字抖动")
    cli.add_argument("manifest", type=Path)
    cli.add_argument("--fonts", type=Path, required=True)
    run(cli, lambda args: check(read(args.manifest), args.fonts))
