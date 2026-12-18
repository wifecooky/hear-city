"""Start a city film and compile its editable brief into one frame clock."""

import argparse
import json
from fractions import Fraction
from pathlib import Path
import re
import shutil

from framing import LANDSCAPE, add_aspect, layout, size
import travel

# Replace the beats, not just the place names. The example is opt-in.
BEATS = [
    ("哪一声让人停下", 4),
    ("谁想去哪里", 6),
    ("什么引他出发", 7),
    ("走进当地人的日常", 6),
    ("意外发现", 8),
    ("做出选择", 7),
    ("亲自体验", 10),
    ("愿望有了回应", 9),
    ("落款与余韵", 8),
]


def start(folder, city, title=None, motif="", example=False, aspect=LANDSCAPE):
    size(aspect, 900)
    if folder.exists():
        raise ValueError(f"已有路径，保留原稿。请选择新目录：{folder}")
    if not example and not (city and city.strip()):
        raise ValueError("请提供 --city 或 --example")
    folder.mkdir(parents=True)
    for d in ("audio", "build", "exports", "sources"):
        (folder / d).mkdir()
    if example:
        src = Path(__file__).resolve().parents[1] / "examples"
        draft = json.loads((src / "film.json").read_text(encoding="utf8"))
        for filename in ("porcelain.py", "porcelain_story.py", "porcelain_guide.py"):
            shutil.copyfile(src / filename, folder / filename)
        shutil.copyfile(src / "porcelain.wav", folder / "audio/porcelain.wav")
    else:
        draft = {
            "city": city,
            "title": title or f"听见{city}",
            "motif": motif,
            "experience": "",
            "visitor": {"reason": "", "first_time": "", "highlight": ""},
            "story": {"logline": "", "identity": "", "payoff": ""},
            "duration": 65,
            "fps": 48,
            "music": "",
            "shots": [
                {
                    "id": f"s{i:02}",
                    "beat": beat,
                    "seconds": duration,
                    "why": "",
                    "visit": "",
                    "themes": [],
                    "view": "",
                    "cut": "",
                    "sound": "",
                    "cue": "",
                    "events": [],
                }
                for i, (beat, duration) in enumerate(BEATS, 1)
            ],
        }
        draft["shots"][0]["stop"] = {"place": "", "time": "", "season": ""}
    draft["aspect"] = aspect
    (folder / "film.json").write_text(
        json.dumps(draft, indent=2, ensure_ascii=False) + "\n", encoding="utf8"
    )
    (folder / "sources" / "记录.md").write_text(
        "# 制作记录\n\n## 取材\n\n逐站核实位置、交通起终点、时间、季节和游客参与条件。"
        "记录来源、核实日期和片中省略的路程，标明仍待核实的信息。\n\n"
        "## 文旅自审记录\n\n看完本画幅的分镜，在这里记下版本、秒数、没看懂的原因和改法。\n\n"
        "## 音乐\n\n记录每条实际输入的 Prompt、生成工具、模型、参数、曲目来源、日期、用途和使用授权。"
        "标出原长与成片的差别、剪点和尾奏处理。\n\n## 定稿\n\n记录母片、音效、版本、校验值及选版理由。\n",
        encoding="utf8",
    )
    print(folder / "film.json")


def require(obj, fields, label):
    if not isinstance(obj, dict):
        raise ValueError(f"{label} 需要 JSON 对象")
    missing = [
        s for s in fields if not isinstance(obj.get(s), str) or not obj[s].strip()
    ]
    if missing:
        raise ValueError(f"{label} 请填写 {', '.join(missing)}")


def timeline(plan):
    require(plan, ["city", "title", "motif", "experience"], "创意")
    size(plan.get("aspect", LANDSCAPE), 900)
    fps = plan.get("fps")
    if type(fps) is not int or not 1 <= fps <= 120:
        raise ValueError("fps 需为 1 到 120 的整数")
    if not isinstance(plan.get("shots"), list) or not plan["shots"]:
        raise ValueError("shots 至少需要一个镜头")
    if not isinstance(plan.get("music", ""), str):
        raise ValueError("music 应为文字")
    ids = set()
    elapsed = Fraction(0)
    rows = []
    for i, shot in enumerate(plan["shots"], 1):
        require(shot, ["id", "view", "sound", "cut"], f"镜头 {i}")
        if not isinstance(shot.get("cue", ""), str):
            raise ValueError(f"镜头 {i} cue 应为文字")
        if not isinstance(shot.get("events", []), list):
            raise ValueError(f"镜头 {i} events 应为数组")
        for event in shot.get("events", []):
            require(event, ["file"], f"镜头 {i} 音效")
            if type(event.get("at")) not in (int, float):
                raise ValueError(f"镜头 {i} 音效需要 at 秒数")
        name = shot["id"]
        if name in ids or not re.fullmatch(r"[A-Za-z0-9_-]+", name):
            raise ValueError(f"镜头标识重复或无效：{name}")
        ids.add(name)
        begin = round(elapsed * fps)
        elapsed += Fraction(str(shot.get("seconds", 0)))
        end = round(elapsed * fps)
        if end <= begin:
            raise ValueError(f"{name} 时长不足一帧")
        rows.append(dict(shot, first=begin, end=end))
    if (
        Fraction(str(plan.get("duration", 0))) != elapsed
        or (elapsed * fps).denominator != 1
    ):
        raise ValueError(
            f"时长核对失败。镜头合计 {float(elapsed):g} 秒，需等于 duration，且总帧数须为整数"
        )
    return rows


def load(folder):
    plan = json.loads((folder / "film.json").read_text(encoding="utf8"))
    return plan, timeline(plan)


def styles(plan, rows):
    music = plan.get("music")
    if not isinstance(music, str) or not music.strip():
        return ""
    events = []
    for row in rows:
        if cue := row.get("cue", "").strip():
            start = row["first"] / plan["fps"]
            events.append(f"{start:.2f}s {cue.rstrip('. ')}.")
    return " ".join(
        [
            f"Original {plan['duration']}-second instrumental documentary score.",
            music.strip().rstrip(".") + ".",
            *events,
            "Leave room for separately recorded effects. No voices, choir, narration, sound effects or field recordings.",
        ]
    )


def compile_plan(folder, aspect=None, *, compat=False):
    p, rows = load(folder)
    p, b = layout(folder, p, aspect)
    travel.audit(p, rows, b, compat=compat)
    fps = p["fps"]
    aspect = p["aspect"]
    w, h = size(aspect, 1080)
    lines = [
        f"# {p['title']}",
        "",
        p["experience"],
        "",
        f"以「{p['motif']}」贯穿全片。{aspect}，{w} × {h}，{p['duration']} 秒，{fps} fps，共 {rows[-1]['end']} 帧。",
        "",
    ]
    if not travel.legacy(p):
        lines += [
            p["story"]["logline"],
            "",
            "[旅行体验、逐镜动机与六项自审](文旅自审.md)",
            "",
        ]
    lines += [
        "| 秒 | 帧区间（不含末帧） | 镜头 | 画面 | 声音 | 接续 |",
        "|---|---|---|---|---|---|",
    ]
    for row in rows:
        a, z = row["first"], row["end"]
        cells = [
            f"{a / fps:.3f}–{z / fps:.3f}",
            f"[{a}, {z})",
            row["id"],
            row["view"],
            row["sound"],
            row["cut"],
        ]
        lines.append(
            "| "
            + " | ".join(x.replace("|", r"\|").replace("\n", " ") for x in cells)
            + " |"
        )
    (b / "分镜.md").write_text("\n".join(lines) + "\n", encoding="utf8")
    (b / "timeline.json").write_text(
        json.dumps(
            dict(p, shots=rows),
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf8",
    )
    draft = styles(p, rows)
    path = b / "Suno-Styles.txt"
    if draft:
        path.write_text(draft + "\n", encoding="utf8")
    else:
        path.unlink(missing_ok=True)
    print(
        lines[4],
        f"配乐草案 {len(draft)} 字符" if draft else "未填写 music，不生成配乐草案。",
    )
    print(
        "先按文旅自审表复核六个问题。故事成立后，用 render.py animatic 交付全片有声彩色动态分镜。"
        "用户确认故事、镜头和动作后再精渲。"
    )
    if (rows[-1]["end"] - rows[-1]["first"]) / fps < 4:
        print("审片提醒：末镜不足 4 秒，复核落款阅读时间及尾奏。")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    new = actions.add_parser("init")
    new.add_argument("folder", type=Path)
    args = new.add_mutually_exclusive_group(required=True)
    args.add_argument("--example", action="store_true")
    args.add_argument("--city")
    new.add_argument("--title")
    new.add_argument("--motif", default="")
    add_aspect(new, LANDSCAPE)
    pitch = actions.add_parser("pitch", help="先回答游客的四个问题，镜头与时长可以后填")
    pitch.add_argument("folder", type=Path)
    add_aspect(pitch)
    plan = actions.add_parser("plan")
    plan.add_argument("folder", type=Path)
    add_aspect(plan)
    travel.add_legacy(plan)
    a = parser.parse_args()
    if a.action == "init":
        start(a.folder, a.city, a.title, a.motif, a.example, a.aspect)
    elif a.action == "pitch":
        draft = json.loads((a.folder / "film.json").read_text(encoding="utf8"))
        require(draft, ["city"], "选题")
        travel.pitch(*layout(a.folder, draft, a.aspect))
    else:
        compile_plan(a.folder, a.aspect, compat=a.legacy)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, ZeroDivisionError) as e:
        raise SystemExit(str(e)) from None
