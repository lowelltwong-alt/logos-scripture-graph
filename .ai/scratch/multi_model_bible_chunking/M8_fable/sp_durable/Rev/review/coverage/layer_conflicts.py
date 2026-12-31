"""layer_conflicts.py: every claim a Greek reviewer marked CONFLICTS against the word layer: do its words still stand in the draft book, and does the part's judge name it?"""
import json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; B = {}
for l in (H / "draft_book.jsonl").open(encoding="utf-8"): r = json.loads(l); B[r["decision_id"]] = r
def find(o, row=None):
    if isinstance(o, dict):
        row = o.get("row_id") or o.get("decision_id") or row
        for k, v in o.items():
            if "recheck" in k: yield row, v
            yield from find(v, row)
    elif isinstance(o, list):
        for v in o: yield from find(v, row)
out = []
for w in range(1, 11):
    J = {p.name: json.loads(p.read_text(encoding="utf-8")) for p in Path("landed").glob("ruling_PB*_W%d.json" % w)}; txt = " ".join(json.dumps(x, ensure_ascii=False) for x in J.values())
    for L in ("L2", "L2O"):
        d = json.load(open("landed/lens_%s_W%d.json" % (L, w), encoding="utf-8"))
        for row, v in find(d):
            for e in v if isinstance(v, list) else [v]:
                if not isinstance(e, dict) or not str(e.get("verdict")).startswith("CONFLICTS"): continue
                rid = e.get("row_id") or row; lab = e.get("label") or e.get("claim") or {}; lab = lab if isinstance(lab, dict) else {"text": str(lab)}
                s = lab.get("text") or ""; f = lab.get("field") or ""; cur = json.dumps(B.get(rid, {}), ensure_ascii=False).replace('\\"', '"'); core = re.sub(r"\s+", " ", s).strip(" .…"); std = bool(core) and core in cur
                toks = [t for t in re.findall(r"(?:rp|sbl):Rev\.\d+\.\d+:\d+", json.dumps(e))]; named = any(t in txt for t in toks) or (core[:40] in txt if core else False); out.append((L, "W%d" % w, rid, f, std, named, core[:150], re.sub(r"\s+", " ", str(e.get("note") or e.get("why") or e.get("detail") or ""))[:230], sorted(e)))
print(len(out), "conflicts; words still in the draft:", sum(x[4] for x in out), "; still there and not named by a judge:", sum(x[4] and not x[5] for x in out), "; no row found:", sum(x[2] not in B for x in out)); print(out[0][8])
for x in out:
    if x[4] or x[2] not in B: print(x[:6], x[6], "||", x[7])
