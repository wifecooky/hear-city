"""Optional city-source integration check. Only edited copies in a temporary folder are imported."""

import argparse
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess as sp
from math import sin
from render import surface
from ink import move
import skia as sk
import study
from story import load


def replace_span(s, start, end, patch):
    i = s.index(start)
    return s[:i] + patch + (s[s.index(end, i) :] if end else "")


def adapt(src, tmp, name):
    """Preserve original scenery, actor, camera clock and props. Replace only the arm pass."""
    if name in ("sugar", "tea"):
        s = (src / "tourist.py").read_text()
        s = replace_span(
            s,
            "        grip = hx - x",
            "        if tassel:",
            """        import costume, poses
        pressure=.75*expulse(t,16.14,.71)+.52*expulse(t,17.77,.52) if not tassel else 0.
        params=(-4 + cos(tau*q-.4)*(1-b)*5,-312-2*E(14.1,15.52,t),hx-x,hy-y,r,fx-x,fy-y,pressure)
        arm=poses.visitor("tea" if tassel else "sugar",params)[0][0]
        costume.far(arm)
""",
        )
        s = replace_span(
            s,
            "        with move(*grip[:2],rot=r):",
            None,
            "        costume.near(arm,costume.JADE)\n",
        )
        (tmp / "tourist.py").write_text(s)
    if name == "silk":
        s = (src / "walk.py").read_text()
        s = replace_span(
            s,
            "        grip = hx - x",
            "        # Only one tassel;",
            """        import costume, poses
        params=(-4 + cos(tau*q-.4)*(1-b)*5,-312-2*E(14.1,15.52,t),hx-x,hy-y,r,fx-x,fy-y,0)
        arm=poses.visitor("silk",params)[0][0]
        costume.far(arm)
""",
        ).replace(
            "        hold(*grip, True)", "        costume.near(arm,costume.APRICOT)"
        )
        (tmp / "walk.py").write_text(s)
    if name == "oar":
        s = (src / "skiff.py").read_text()
        s = replace_span(s, "        # The near hand", "        with move(px, py", "")
        s = replace_span(
            s,
            "        grip = (hx",
            "    def cabin(",
            """        import capture,poses,costume
        # The reflected image is never used for grip measurements.
        live=Paint(self.b,False) if self.ref else self
        (far,shaft),(near,rope)=poses.boat(capture.boat(live))
        with move(nx,ny,z,z*self.sign):
            costume.far(far)
            costume.far(near)
            line(*shaft.top,*shaft.bottom,self.dark,8.8)
            line(*shaft.top,*shaft.bottom,self.rail,5)
            line(*shaft.top,*shaft.bottom,self.edge,1.2)
            line(*rope.top,*rope.bottom,self.edge,2.5)
            pin_end=live.at(-206,56,52)
            base=live.at(*neck)
            line(*rope.bottom,*[(x-a)/z for x,a in zip(pin_end,base)],self.edge,2.5)
            costume.near(far,costume.RIVER)
            costume.near(near,costume.RIVER)

""",
        )
        (tmp / "skiff.py").write_text(s)


def location(left, name, n, t, solved):
    import art

    if name in ("sugar", "tea"):
        with study.panel(left, 450, 780 if name == "sugar" else 692, 0.75):
            art.draw_portrait({}, {}, 0, t)
    elif name == "silk":
        import aperture
        import walk

        x, y = walk.girl_pos(t)[:2]
        a, b, r, u, v = aperture.sightline(t)[0]
        with study.panel(left, (x + 62 - a) * r + u, (y - 292 - b) * r + v, 1.82 / r):
            art.lane(t)
    else:
        from skiff import Paint
        from course import route, oar

        hull = Paint(route(t), False)
        q = sin(oar(t)[0] - 0.22)
        x, y = hull.at(-211 + 7 * q, 43 + 10 * q, 91)
        with study.panel(left, x, y, 3.06 / hull.z):
            art.river(t, 0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("shot", choices=list(study.CAPTIONS))
    parser.add_argument("src", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--fonts", type=Path)
    parser.add_argument("--samples", action="store_true")
    a = parser.parse_args()
    folder = Path(__file__).resolve().parent
    plan, rows = load(folder)
    row = next(r for r in rows if r["id"] == a.shot)
    plan.update(canvas=(1600, 900), aspect="16:9")
    a.output.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory() as tmp:
        adapt(a.src, Path(tmp), a.shot)
        sys.path[:0] = [tmp, str(a.src.resolve())]
        buf, surf = surface(1600, 900, 1, a.fonts)

        def paint(i):
            with move():
                study.paper(plan, False)
                study.models(plan, row, i, "proof", location)
                study.caption(plan, row)
            surf.getCanvas().flush()

        count = row["end"] - row["first"]
        if a.samples:
            for i in (0, count // 2, count - 1):
                paint(i)
                surf.makeImageSnapshot().save(
                    str(a.output / f"{a.shot}-{i}.png"), sk.EncodedImageFormat.kPNG, 100
                )
            return
        file = a.output / (a.shot + ".mp4")
        cmd = [
            "ffmpeg",
            "-nostdin",
            "-v",
            "error",
            "-y",
            "-f",
            "rawvideo",
            "-pix_fmt",
            "rgba",
            "-s",
            "1600x900",
            "-r",
            "48",
            "-i",
            "-",
            "-an",
            "-vf",
            "scale=out_color_matrix=bt709,format=yuv420p,setsar=1",
            "-colorspace",
            "bt709",
            "-color_trc",
            "bt709",
            "-color_primaries",
            "bt709",
            "-c:v",
            "libx264",
            "-preset",
            "veryfast",
            "-threads",
            "4",
            "-crf",
            "15",
            "-movflags",
            "+faststart",
            file,
        ]
        with sp.Popen(cmd, stdin=sp.PIPE) as proc:
            for i in range(count):
                paint(i)
                proc.stdin.write(buf.data)
        if proc.returncode:
            raise SystemExit(proc.returncode)
        print(file)


if __name__ == "__main__":
    main()
