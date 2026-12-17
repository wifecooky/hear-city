"""Opt-in, lossless, per-layer reuse for independent source-over artwork."""

from collections import Counter
from contextlib import contextmanager
from hashlib import sha256
from pathlib import Path
from tempfile import NamedTemporaryFile
import json
import skia as sk
import ink


class Layers:
    """One instance per render. Inputs and dependencies are explicit, no closure guessing."""

    def __init__(self, folder, w, h, logical_width, fps, mode, *, fonts=(), sources=()):
        self.folder = Path(folder)
        self.w, self.h = w, h
        self.scale = w / logical_width
        self.stats = Counter()
        self.digests = {}
        self.base = [
            "hear-city-v2",
            sk.__version__,
            w,
            h,
            logical_width,
            fps,
            mode,
            self.hashes([__file__, ink.__file__, *sources, *fonts]),
            [f.getFamilyName() for f in ink.fonts.values()],
        ]

    def hashes(self, paths):
        result = []
        for path in paths:
            p = Path(path).resolve(strict=True)
            if p not in self.digests:
                self.digests[p] = sha256(p.read_bytes()).hexdigest()
            result.append(self.digests[p])
        return result

    def paint(self, name, frame, inputs, draw, *, sources=()):
        """Call at the root transform. Pass frame=None only for truly static layers."""
        key = json.dumps(
            [self.base, name, frame, inputs, self.hashes(sources)],
            ensure_ascii=False,
            allow_nan=False,
            sort_keys=True,
        ).encode()
        digest = sha256(key).hexdigest()
        file = self.folder / digest[:2] / (digest + ".png")
        picture = (
            sk.Image.MakeFromEncoded(sk.Data.MakeFromFileName(str(file)))
            if file.is_file()
            else None
        )
        if picture is None or picture.width() != self.w or picture.height() != self.h:
            with self._surface() as surface:
                draw()
                picture = surface.makeImageSnapshot()
            file.parent.mkdir(parents=True, exist_ok=True)
            with NamedTemporaryFile(dir=file.parent, delete=False) as f:
                tmp = Path(f.name)
            try:
                picture.save(str(tmp), sk.EncodedImageFormat.kPNG, 100)
                tmp.replace(file)
            finally:
                tmp.unlink(missing_ok=True)
            self.stats[name + ".draw"] += 1
        else:
            self.stats[name + ".hit"] += 1
        canvas = ink.C
        canvas.save()
        try:
            canvas.resetMatrix()
            canvas.drawImage(picture, 0, 0)
        finally:
            canvas.restore()

    @contextmanager
    def _surface(self):
        old = ink.C
        surface = sk.Surface(self.w, self.h)
        try:
            ink.C = surface.getCanvas()
            ink.C.clear(0)
            ink.C.scale(self.scale, self.scale)
            yield surface
        finally:
            ink.C = old
