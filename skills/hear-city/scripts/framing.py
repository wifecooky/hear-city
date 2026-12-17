"""Project defaults and alternate compositions. Sizes are always (width, height)."""

LANDSCAPE = "16:9"
PORTRAIT = "9:16"
ASPECTS = (LANDSCAPE, PORTRAIT)


def add_aspect(parser, default=None):
    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "--aspect", choices=ASPECTS, help="影片画幅，横屏 16:9 或竖屏 9:16"
    )
    group.add_argument(
        "--portrait",
        dest="aspect",
        action="store_const",
        const=PORTRAIT,
        help="等同于 --aspect 9:16",
    )
    parser.set_defaults(aspect=default)


def size(aspect, short):
    if aspect not in ASPECTS:
        raise ValueError("aspect 请选择 16:9 或 9:16")
    if short <= 0 or short % 9:
        raise ValueError("短边需要是 9 的正整数倍")
    long = short * 16 // 9
    return (short, long) if aspect == PORTRAIT else (long, short)


def layout(folder, plan, override=None):
    """Preserve the primary build and film.json when trying another framing."""
    primary = plan.get("aspect", LANDSCAPE)
    aspect = override or primary
    canvas = size(aspect, 900)
    output = folder / "build"
    if aspect != primary:
        output /= aspect.replace(":", "x")
    output.mkdir(parents=True, exist_ok=True)
    return dict(plan, aspect=aspect, canvas=canvas), output
