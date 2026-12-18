"""Turn travel plans into shot-specific questions. Never record viewer approval."""

import visitor
from visitor import cell, filled


def legacy(plan):
    return "story" not in plan and not any(
        "why" in row or "visit" in row for row in plan["shots"]
    )


def add_legacy(parser):
    parser.add_argument(
        "--legacy",
        action="store_true",
        help="仅复现 v2.2.0 或更早的原项目，不能用于新片和重制",
    )


def story_issues(plan, compat):
    if compat and (
        "visitor" in plan
        or any("stop" in row or "themes" in row for row in plan["shots"])
    ):
        return ["当前项目已有新版游客或行程字段，请去掉 --legacy 并完成自审。"]
    if legacy(plan):
        if compat:
            return []
        return ["新片和重制须填写 story、why 和 visit。只有复现旧项目才用 --legacy。"]
    story = plan.get("story")
    if not isinstance(story, dict):
        return ["请填写 story 对象中的 logline、identity 和 payoff。"]
    problems = []
    for key, prompt in (
        ("logline", "谁为何出发，途中做了什么选择，结果如何？"),
        ("identity", "遮住片名，哪些画面和声音能认出这座城？"),
        ("payoff", "哪个收尾动作回应出发时的愿望？"),
    ):
        if not filled(story.get(key)):
            problems.append(f"story.{key} 缺少内容。{prompt}")
    if str(story.get("identity", "")).strip() == plan["city"].strip():
        problems.append("story.identity 只写了城市名。请指出能认出这座城的画面或声音。")
    if not filled(plan["experience"]):
        problems.append("experience 要写出观众想亲自去哪里、做什么。")
    if not filled(plan["motif"]):
        problems.append("motif 要写清有当地声源的线索。")
    for i, row in enumerate(plan["shots"]):
        label = row["id"]
        if not filled(row.get("why")):
            prompt = (
                "什么引人进入故事？" if not i else "前面发生了什么，让人想看这一镜？"
            )
            problems.append(f"{label} 缺少 why。{prompt}")
        visit = row.get("visit", "")
        if not isinstance(visit, str) or (visit.strip() and not filled(visit)):
            problems.append(f"{label} 的 visit 请写当地体验，过渡镜可留空。")
    if not any(filled(row.get("visit")) for row in plan["shots"]):
        problems.append("至少在一个镜头的 visit 里写清游客在哪里、能亲自做什么。")
    return problems


def reminders(rows):
    """Surface possible list-like edits without ruling out intentional repetition."""
    for i, row in enumerate(rows):
        reason = row.get("why")
        if not filled(reason):
            continue
        reason = reason.strip()
        if any(
            isinstance(s, str) and reason == s.strip()
            for s in (row.get("visit"), row["view"])
        ):
            yield f"{row['id']} 的动机重复了景点或画面。再想想是什么吸引人物来到这里。"
        if not i:
            continue
        prev = rows[i - 1]
        pair = f"{prev['id']} → {row['id']}"
        if reason == prev["cut"].strip():
            yield f"{pair} 的动机照抄了剪法。看画面能否理解为什么要去下一站。"
        elif isinstance(prev.get("why"), str) and reason == prev["why"].strip():
            yield f"{pair} 的动机重复。核对人物在这两镜间有什么新发现。"


def issues(plan, compat=False):
    problems = story_issues(plan, compat)
    if not compat:
        problems += visitor.inspect(plan, plan["shots"])[0]
    return problems


def require_complete(problems):
    if problems:
        raise ValueError("请先补齐旅行故事。\n" + "\n".join(problems))


def pitch(plan, out):
    """An early decision before timing shots or creating any artwork."""
    path = out / "游客视角.md"
    lines = [f"# {plan['city']} · 选题草案", "", *visitor.pitch_lines(plan)]
    path.write_text("\n".join(lines), encoding="utf8")
    print(f"游客视角 · {path.resolve()}")
    require_complete(
        [
            f"{name}　{question}"
            for question, name, answer in visitor.questions(plan)
            if not filled(answer)
            or (name == "story.identity" and answer.strip() == plan["city"].strip())
        ]
    )


def audit(plan, rows, out, *, compat=False):
    """Write a generated worksheet beside this aspect's timeline, also on errors."""
    problems = story_issues(plan, compat)
    notes = list(reminders(rows))
    story = plan.get("story")
    if not isinstance(story, dict):
        story = {}
    fps = plan["fps"]

    def stamp(row):
        start, end = row["first"] / fps, row["end"] / fps
        return f"{start:g}–{end:g} 秒 · {row['id']}"

    visits = [
        f"- {stamp(row)}　{cell(row['visit'])}"
        for row in rows
        if filled(row.get("visit"))
    ]
    lines = [
        f"# {plan['title']} · 文旅自审",
        "",
        f"{plan['aspect']} · {plan['duration']} 秒 · {len(rows)} 镜",
        "",
        "先读故事，再遮住片名静音看一遍，最后开声复看。脚本只整理线索，六项由创作者判断。",
        "发现观众难以理解的地方，记下秒数和要补的动作，先改故事再送看。此表不记录用户确认。",
        "",
    ]
    if compat and legacy(plan):
        lines += ["旧项目沿用原字段。请结合下方画面和剪点逐项复核，原稿保持不变。", ""]
    if not compat:
        errors, reminders_for_trip, visits_by_theme, stops, highlight = visitor.inspect(
            plan, rows
        )
        problems += errors
        notes += reminders_for_trip
        lines += visitor.worksheet(plan, visits_by_theme, stops, highlight, stamp)
    elif not problems:
        print("复现旧项目，保留原有字段和时间线。")
    if problems or notes:
        lines += ["## 先看这些地方", ""]
        lines += [f"- **待补**　{x}" for x in problems]
        lines += [f"- **复看**　{x}" for x in notes]
        lines.append("")
    lines += [
        "## 六个问题",
        "",
        "### 1. 故事性 · 一句话能讲清谁为何出发、怎样选择、最后有何收获吗？",
        "",
        cell(story.get("logline")),
        "",
        "### 2. 城市辨识度 · 遮住片名能认出哪里？换座城市，哪些情节就不成立了？",
        "",
        cell(story.get("identity")),
        "",
        f"声音线索　{plan['motif']}",
        "",
        "### 3. 文旅价值 · 观众能看见哪些当地生活，又能亲自体验什么？",
        "",
        *(visits or ["请在下表找出具体地点和参与动作。"]),
        "",
        "### 4. 连贯性 · 为什么接到下一幕？调换两个地点，故事还说得通吗？",
        "",
        "对照上一镜的剪法和下一镜的动机。若两站可以随意互换，先找角色的选择、视线或声源。",
        "",
        "| 时间与镜头 | 为什么看这一镜 | 观众能看到什么 | 声音 | 怎样接下去 |",
        "| --- | --- | --- | --- | --- |",
    ]
    for row in rows:
        data = (stamp(row), row.get("why"), row["view"], row["sound"], row["cut"])
        lines.append("| " + " | ".join(map(cell, data)) + " |")
    lines += [
        "",
        "### 5. 吸引力 · 看完最想去哪里做一件什么事？哪一秒让人产生这个念头？",
        "",
        plan["experience"],
        "",
        "### 6. 可理解性 · 拿掉旁白和解释性字幕，能从开场看到结尾的变化吗？",
        "",
        f"- 开场　{stamp(rows[0])}　{cell(rows[0]['view'])}",
        f"- 结尾　{stamp(rows[-1])}　{cell(rows[-1]['view'])}",
        f"- 呼应　{cell(story.get('payoff'))}",
        "",
        "复看时只凭片中线索复述旅程。若需要借助上面的文字才能解释，就回到对应镜头补画。",
    ]
    path = out / "文旅自审.md"
    path.write_text("\n".join(lines) + "\n", encoding="utf8")
    print(f"文旅自审 · {path.resolve()}")
    for note in notes:
        print(f"复看　{note}")
    require_complete(problems)
