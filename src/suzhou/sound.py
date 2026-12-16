"""Place all 36 effects from the final edit, independent of the music."""

import json
import subprocess as sp
from cues import stem
from story import load
from media import FF, PCM
from locations import BUILD, PROJECT

plan, rows = load(PROJECT)
audio = stem(BUILD, plan, rows)
tmp = BUILD / "course.part.wav"
sp.run(
    [*FF, "-y", *PCM, "-i", "-", "-c:a", "pcm_f32le", tmp],
    input=audio.astype("<f4", copy=False).tobytes(),
    check=True,
)
tmp.replace(BUILD / "course.wav")
(BUILD / "cue-sheet.json").write_text(
    json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf8"
)
