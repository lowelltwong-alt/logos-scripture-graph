"""Rehearsal only: write the D and R files of a made-up reader, so the assembler and the closing check can be tried before a real one runs.
It marks every row seam but two, calls one row very close, asks one fact change and one boundary change, and sends one question on.
usage: fake_reader.py OUT_PREFIX     (writes OUT_PREFIX1, 2, 3: one folder per sitting)"""
import json, sys
from pathlib import Path
H = Path(__file__).resolve().parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(H.parent / "tools")); import acts_lib
man = json.loads((H / "r1/packets/packets.json").read_text(encoding="utf-8")); rows = [json.loads(l) for l in (H / "r1/reviewed_rows.jsonl").read_text(encoding="utf-8").split("\n") if l]
W = acts_lib.load_witnesses(); web = sorted(W["web"]); cv = lambda s: tuple(int(x) for x in s.split(".")[1:]); i = 0  # noqa: E731
cut = []
for p in man["packets"]:
    out = Path(sys.argv[1] + ("1" if p["n"] <= 4 else "2" if p["n"] <= 8 else "3")); out.mkdir(parents=True, exist_ok=True); mine = rows[i:i + p["rows"]]; i += p["rows"]; R = []
    for r in mine:
        a, b = (cv(x) for x in r["span"].split("-")); n = int(r["decision_id"][-3:])
        if a != web[0] and n not in (30, 90): q = web[web.index(a) - 1]; cut.append("%d:%d/%d:%d" % (*q, *a))
        x = {"decision_id": r["decision_id"], "verdict": "keep", "closeness": "very close" if n == 60 else "clear", "strongest_rival": "%d:%d - a made-up rival" % a, "note": "",
             "checked": [{"claim": "the row opens with these words", "ref": "%d:%d" % a, "words": " ".join(W["rp"][a].split()[:4])}]}
        if n == 100: x.update(verdict="change", kind="fact", note="made up", claims_wrong=[{"field": "unit_type", "text": r["unit_type"], "why": "made up", "fix": "made up"}])
        if n == 120: m = web[web.index(a) + 1]; x.update(verdict="change", kind="boundary", note="made up", proposed=["Acts.%d.%d-Acts.%d.%d" % (*a, *a), "Acts.%d.%d-Acts.%d.%d" % (*m, *b)])
        R.append(x)
    for k, d in [("R", {"packet": p["n"], "rows": R, "open_end_rulings": [], "end_review": [{"verse": "15:8", "what": "made up"}] if p["n"] == 8 else []})]: (out / ("%s%02d.json" % (k, p["n"]))).write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
import re
for t in json.loads((H / "r1/texts/texts.json").read_text(encoding="utf-8"))["texts"]:
    V = re.findall(r"(?m)^## (\d+:\d+)$", (H / "r1/texts" / t["file"]).read_text(encoding="utf-8")); two = {"%s/%s" % x for x in zip(V, V[1:])}
    (Path(sys.argv[1] + str(t["sitting"])) / ("D%02d.json" % t["n"])).write_text(json.dumps({"file": "T%02d" % t["n"], "seams": [c for c in cut if c in two], "unsure": []}), encoding="utf-8")
