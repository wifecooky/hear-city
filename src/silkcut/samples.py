"""Download only the CC0 orchestral samples used by this cut and check the Git blobs."""

import hashlib
import json
import re
import subprocess as sp
from pathlib import Path
from urllib.parse import quote
from concurrent.futures import ThreadPoolExecutor

COMMIT = "440300901dfe9275fd84e0b7763af1f8443ae62e"
REPO = "sgossner/VSCO-2-CE"
BASE = Path("silkcut")
DEST = BASE / "samples"


def name(p):
    d, fn = p.rsplit("/", 1)
    fn = fn[:-4]
    if d.endswith("/NepaleseBells") and fn in (
        "fx1_short_r01_main",
        "fx1_short_r04_main",
        "fx2_short_r02_main",
        "fx3_short_r02_main",
    ):
        return fn[:3] + fn[11:13]
    if d == "Keys/Upright Nr1" and re.fullmatch("UR1_[CG][1-5]_(mf|pp)_RR1", fn):
        return "key_" + fn[4:-4]
    if d == "Strings/Harp" and re.fullmatch("KSHarp_[A-G][2-5]_mf", fn):
        return "harp_" + fn[7:-3]
    for path, kind, names in [
        ("Cello Section/susvib", "cello", "C1 E1 G1 B1 D2 F2 A2 C3 E3 G3"),
        ("Cello Section/pizzT", "bass", "C1 E1 G1 B1 D2 F2 A2 C3 E3 G3"),
        ("Viola Section/susvib", "viola", "C2 E2 G2 B2 D3 F3 A3 C4"),
        ("Violin Section/susVib", "ensemble", "G2 B2 D3 F#3 A3 C4 E4 G4"),
        ("Violin Section/Pizz", "pizz", "G2 B2 D3 F#3 A3 C4 E4 G4"),
        ("Viola Section/spic", "spic", "C2 E2 G2 B2 D3 F3 A3 C4"),
    ]:
        if (
            d == "Strings/" + path
            and (m := re.search(r"_([A-G]#?\d+)_v1(_1|_rr1)?$", fn, re.I))
            and m[1] in names.split()
        ):
            return kind + "_" + m[1].replace("#", "s")
    if d.startswith("VSCO 1 Percussion/") and fn in [
        "bdrum_pp_1",
        "bdrum_f_1",
        "bdrum_mp_1",
        "bdrum_roll_short_1",
        "EthnicLargeHand_hit_mp_1",
        "EthnicLargeHand_hit_pp_2",
        "EthnicLargeSticks_hit_mf_1",
        "EthnicLargeSticks_hit_p_1",
        "susp_hit_softmall_p",
        "susp_hit_softmall_roll2_cresc",
        "bdrum_muted_mf_1",
    ]:
        return fn


def grab(item):
    k, meta = item
    f = DEST / (k + ".wav")

    def correct(t):
        if not t.is_file() or t.stat().st_size != meta["size"]:
            return False
        return (
            hashlib.sha1(f"blob {meta['size']}\0".encode() + t.read_bytes()).hexdigest()
            == meta["sha"]
        )

    if not correct(f):
        tmp = f.with_suffix(".tmp")
        url = f"https://raw.githubusercontent.com/{REPO}/{COMMIT}/" + quote(meta["path"])
        sp.run(
            [
                "curl",
                "-fsSL",
                "--retry",
                "3",
                "--connect-timeout",
                "15",
                "--max-time",
                "100",
                url,
                "-o",
                tmp,
            ],
            check=True,
        )
        if not correct(tmp):
            raise ValueError(k)
        tmp.replace(f)
    return k


if __name__ == "__main__":
    DEST.mkdir(exist_ok=True, parents=True)
    tree = BASE / "tree.json"
    if not tree.exists():
        sp.run(
            [
                "curl",
                "-fsSL",
                "--retry",
                "3",
                f"https://api.github.com/repos/{REPO}/git/trees/{COMMIT}?recursive=1",
                "-o",
                tree,
            ],
            check=True,
        )
    index = {
        name(i["path"]): i
        for i in json.loads(tree.read_text())["tree"]
        if i["path"].endswith(".wav") and name(i["path"])
    }
    print(len(index), sum(i["size"] for i in index.values()) / 1e6, "MB", list(index), flush=True)
    (BASE / "index.json").write_text(json.dumps(index, indent=2))
    with ThreadPoolExecutor(max_workers=6) as ex:
        for k in ex.map(grab, index.items()):
            print(k, flush=True)
