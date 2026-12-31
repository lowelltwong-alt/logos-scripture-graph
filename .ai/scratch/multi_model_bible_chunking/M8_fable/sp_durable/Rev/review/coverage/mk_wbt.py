"""mk_wbt.py: reading files for WBT, the run that says for each hard passage of the trail that lacks it what would change the decision. Per passage: the row's edges and reasons, the rival it sets aside, its confidence, and what the trail records of the dispute and the ruling."""
import json, re, shutil
from pathlib import Path
H = Path(__file__).resolve().parent; O = H / "WBT"; shutil.rmtree(O, ignore_errors=True); O.mkdir(); L = json.loads((H.parent / "disputes_try.json").read_text(encoding="utf-8")); L = L if isinstance(L, list) else L.get("disputes") or L["entries"]
R = {}
for l in (H / "draft_book.jsonl").open(encoding="utf-8"): r = json.loads(l); R[r["span"]] = r
def wrap(l): l = re.sub(r"\s+", " ", l); return [l[i:i + 1150] for i in range(0, len(l), 1150)] or [""]
def flat(o): return o if isinstance(o, str) else json.dumps(o, ensure_ascii=False)
blocks = []
for x in L:
    if "UNAVAILABLE" not in flat(x["would_change_it"]): continue
    k = "T%02d" % (len(blocks) + 1); b = ["", "## %s. %s" % (k, x["title"]), ""]
    for s in x["spans"]:
        r = R[s]; b += ["### The row %s (%s, confidence %s)" % (s.replace("Rev.", "").replace(".", ":"), r["unit_type"], r["confidence"]), ""] + ["- " + y if i == 0 else "  " + y for f in ("boundary_rationale", "strongest_rejected_alternative") for i, y in enumerate(wrap(f + ": " + r[f]))]
    b += ["", "### What the trail records", ""] + [y for f in ("listed_because", "positions", "ruling", "outcome", "still_open", "later_rulings") if x.get(f) for y in wrap("- %s: %s" % (f, flat(x[f])))]
    blocks.append((k, x["spans"], b))
n, buf, size, idx, pk = 1, [], 0, [], []
def flush():
    global n, buf, size, idx
    p = O / ("T_%d.md" % n); t = "# Hard passages of Revelation whose record does not say what would change the decision, file %d\n" % n + "\n".join(buf) + "\n"; p.write_text(t, encoding="utf-8", newline="\n"); pk.append({"file": p.name, "covers": "passages " + ", ".join(idx), "ids": idx, "characters": len(t)}); n += 1; buf = []; size = 0; idx = []
for k, sp, b in blocks:
    z = sum(map(len, b)) + len(b)
    if size + z > 36000 and buf: flush()
    buf += b; size += z; idx.append(k)
flush(); (O / "packets.json").write_text(json.dumps({"schema": "m8.packets.v1", "lane": "WBT", "passages": {k: s for k, s, _ in blocks}, "packets": pk}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n"); print(len(blocks), "passages;", [(p["file"], len(p["ids"]), p["characters"]) for p in pk], sum(p["characters"] for p in pk))
