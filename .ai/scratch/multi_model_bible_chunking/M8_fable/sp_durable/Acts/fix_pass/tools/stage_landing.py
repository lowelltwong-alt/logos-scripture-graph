"""Stage one landed record-check reader for filing: LF copies of its answers (its own bytes otherwise unchanged; both digests listed in lf_copies.json), the landing
measurements and the per-part verdicts (part_windows). Refuses if a copy differs from the original in anything but line ends.   usage: stage_landing.py LANE_OUT LND_DIR PW.json DEST"""
import hashlib, json, sys
from pathlib import Path
O, M, PW, D = map(Path, sys.argv[1:5]); D.mkdir(parents=True, exist_ok=False); h = lambda b: hashlib.sha256(b).hexdigest(); lf = {}  # noqa: E731
for f in sorted(O.glob("[GE][0-9][0-9].json")) + sorted(O.glob("L.json")) + sorted(O.glob("record_check_*.json")):
    b = f.read_bytes(); c = b.replace(b"\r\n", b"\n"); assert b"\r" not in c and json.loads(b) == json.loads(c), f
    (D / f.name).write_bytes(c); lf[f.name] = {"as_the_reader_wrote_it": h(b), "lf_copy": h(c), "line_ends_changed": b.count(b"\r")}
for n in ("cover.json", "call_gap.json", "usage.out"): (D / ("landing_" + n)).write_bytes((M / n).read_bytes().replace(b"\r\n", b"\n"))
(D / "landing_part_windows.json").write_bytes(PW.read_bytes().replace(b"\r\n", b"\n"))
(D / "lf_copies.json").write_bytes((json.dumps({"note": "The digests of the answer files inside record_check_*.json are those of the bytes as the reader wrote them.", "files": lf}, indent=1) + "\n").encode())
print(D.name, len(lf), "answers;", sum(1 for x in lf.values() if x["line_ends_changed"]), "with line ends changed")
