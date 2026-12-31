"""Rehearsal only: write the S and R files of a made-up reader, so the assembler and the closing check can be tried before a real one runs.
It marks every row seam but two, calls one row very close, asks one fact change and one boundary change, sends one question on, and rules on the open sentence end of packet 2.
usage: fake_reader.py OUT_PREFIX     (writes OUT_PREFIX1, 2, 3: one folder per sitting)"""
import json, sys
from pathlib import Path
H = Path(__file__).resolve().parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(H.parent / "tools")); import matt_lib
man = json.loads((H / "r1/packets/packets.json").read_text(encoding="utf-8")); rows = [json.loads(l) for l in (H / "r1/reviewed_rows.jsonl").read_text(encoding="utf-8").split("\n") if l]
W = matt_lib.load_witnesses(); web = sorted(W["web"]); cv = lambda s: tuple(int(x) for x in s.split(".")[1:]); i = 0  # noqa: E731
for p in man["packets"]:
    out = Path(sys.argv[1] + ("1" if p["n"] <= 4 else "2" if p["n"] <= 8 else "3")); out.mkdir(parents=True, exist_ok=True); mine = rows[i:i + p["rows"]]; i += p["rows"]; seams, R = [], []
    for r in mine:
        a, b = (cv(x) for x in r["span"].split("-")); n = int(r["decision_id"][-3:])
        if a != web[0] and n not in (30, 90): q = web[web.index(a) - 1]; seams.append("%d:%d/%d:%d" % (*q, *a))
        x = {"decision_id": r["decision_id"], "verdict": "keep", "closeness": "very close" if n == 60 else "clear", "strongest_rival": "%d:%d - a made-up rival" % a, "note": "",
             "checked": [{"claim": "the row opens with these words", "ref": "%d:%d" % a, "words": " ".join(W["rp"][a].split()[:4])}]}
        if n == 101: x.update(verdict="change", kind="fact", note="made up", claims_wrong=[{"field": "unit_type", "text": r["unit_type"], "why": "made up", "fix": "made up"}])
        if n == 120: m = web[web.index(a) + 1]; x.update(verdict="change", kind="boundary", note="made up", proposed=["Matt.%d.%d-Matt.%d.%d" % (*a, *a), "Matt.%d.%d-Matt.%d.%d" % (*m, *b)])
        R.append(x)
    for k, d in (("S", {"packet": p["n"], "seams": seams, "unsure": []}), ("R", {"packet": p["n"], "rows": R, "open_end_rulings": [{"span": x, "ruling": "accept", "reason": "made up"} for x in man["open_ends"]] if p["n"] == 2 else [], "end_review": [{"verse": "20:1", "what": "made up"}] if p["n"] == 8 else []})): (out / ("%s%02d.json" % (k, p["n"]))).write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
