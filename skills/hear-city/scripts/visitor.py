"""Editorial prompts and internal consistency checks for a visitor's journey."""

import re

THEMES = ("自然风光", "人文历史", "特色美食", "市井生活", "参与体验")
TIMES = ("清晨", "上午", "中午", "下午", "傍晚", "夜晚", "深夜")


def filled(value):
    if not isinstance(value, str):
        return False
    # Only catch unambiguous placeholders. Narrative quality needs a viewer.
    value = re.sub(r"[\W_]+", "", value).casefold()
    return value not in {"", "todo", "tbd", "待填", "待定", "待补", "待补充", "待填写"}


def cell(text):
    if not isinstance(text, str):
        return "—"
    return " ".join(text.split()).replace("|", r"\|") or "—"


def questions(plan):
    story = plan.get("story")
    guest = plan.get("visitor")
    story = story if isinstance(story, dict) else {}
    guest = guest if isinstance(guest, dict) else {}
    return (
        ("为什么值得专程去一趟？", "visitor.reason", guest.get("reason")),
        ("换一座城，什么体验就不成立了？", "story.identity", story.get("identity")),
        ("哪幅画面会让人想出发？", "experience", plan.get("experience")),
        (
            "第一次来的人凭什么看懂并产生兴趣？",
            "visitor.first_time",
            guest.get("first_time"),
        ),
    )


def route(rows):
    """Compare adjacent stops in screen order. A flashback or change of day can be intentional."""
    problems, lines = [], []
    previous = None
    for i, row in enumerate(rows):
        if i and "stop" not in row:
            continue
        key, stop = row["id"], row.get("stop")
        if not isinstance(stop, dict):
            problems.append(
                f"{key} 要填写 stop。首镜定位置，换地点、时段或季节时再写。"
            )
            continue
        place, time, season = (stop.get(k) for k in ("place", "time", "season"))
        for name in ("place", "season"):
            if not filled(stop.get(name)):
                problems.append(f"{key} 请补 stop.{name}。")
        if time not in TIMES:
            problems.append(f"{key} 的 stop.time 请选择{'、'.join(TIMES)}。")
        if previous is not None:
            last = previous.get("place")
            if not filled(stop.get("from")) or stop["from"] != last:
                problems.append(
                    f"{key} 的 stop.from 应衔接上一站「{last}」，请检查行进方向。"
                )
            if not filled(stop.get("via")):
                problems.append(f"{key} 缺少 stop.via，请交代怎么到达或怎样省略路程。")
            before = previous.get("time")
            earlier = (
                time in TIMES
                and before in TIMES
                and TIMES.index(time) < TIMES.index(before)
            )
            if (earlier or season != previous.get("season")) and not filled(
                stop.get("jump")
            ):
                problems.append(
                    f"{key} 时段倒退或换季，请用 stop.jump 交代换日、倒叙或跨季线索。"
                )
        previous = stop
        lines.append(
            (
                key,
                stop.get("from"),
                place,
                season,
                time,
                stop.get("via"),
                stop.get("jump"),
            )
        )
    return problems, lines


def inspect(plan, rows):
    """Return structural gaps, editorial reminders, category coverage and route."""
    issues, notes = [], []
    visits = {name: [] for name in THEMES}
    guest = plan.get("visitor")
    for _, field, value in questions(plan):
        if not filled(value):
            issues.append(f"游客视角缺少 {field}。")
    target = guest.get("highlight") if isinstance(guest, dict) else None
    highlight = next((row for row in rows if row["id"] == target), None)
    if not highlight or not filled(highlight.get("visit")):
        issues.append("visitor.highlight 要指向一处写有 visit 的真实镜头 ID。")
    for row in rows:
        kinds = row.get("themes", [])
        if not isinstance(kinds, list) or any(k not in THEMES for k in kinds):
            issues.append(
                f"{row['id']} 的 themes 请用列表，按需选择{'、'.join(THEMES)}。"
            )
            continue
        if kinds and not filled(row.get("visit")):
            issues.append(f"{row['id']} 标了体验类别，请补充 visit。")
        if filled(row.get("visit")) and not kinds:
            notes.append(f"{row['id']} 的体验未分类，可按需标注 themes。")
        for name in dict.fromkeys(kinds):
            visits[name].append(row["id"])
    if not any(visits.values()):
        issues.append("请用 themes 标出本片最有代表性的体验，可只选一类。")
    if (
        highlight
        and "first" in highlight
        and highlight["end"] - highlight["first"] < 2 * plan["fps"]
    ):
        notes.append(
            f"{target} 动心的一幕短于两秒，按原速检查人物反应和景色是否来得及看清。"
        )
    problems, stops = route(rows)
    return issues + problems, notes, visits, stops, highlight


def pitch_lines(plan):
    lines = ["## 游客视角选题", ""]
    for question, _, answer in questions(plan):
        lines.append(f"- **{question}**　{cell(answer)}")
    return lines + [""]


def worksheet(plan, visits, stops, highlight, stamp):
    lines = pitch_lines(plan)
    if highlight:
        lines += [
            f"**最想亲历的一幕**　{stamp(highlight)}　{cell(highlight.get('visit'))}",
            "",
            f"画面　{cell(highlight['view'])}",
            "",
            "从前一镜的期待看到后一镜的反应。原速看得清、来得及动心吗？",
            "",
        ]
    lines += ["## 本片带游客体验什么", ""]
    for theme, keys in visits.items():
        if keys:
            lines.append(f"- **{theme}**　{'、'.join(keys)}")
    left = [theme for theme, keys in visits.items() if not keys]
    if left:
        lines += ["", "未选" + "、".join(left) + "。只补对这趟旅行有帮助的内容。"]
    lines += [
        "",
        "## 按镜头顺序核对行程",
        "",
        "| 镜头 | 上一站 | 当前地点 | 季节 | 时段 | 交通与省略 | 时间跳转 |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    lines += ["| " + " | ".join(map(cell, stop)) + " |" for stop in stops]
    return lines + [
        "",
        "此表只核对填入的行程。对照地图、运营信息和季节资料复核地点、方向、时间与可参与性，"
        "把来源和待核实处写进 sources/记录.md。",
        "",
    ]
