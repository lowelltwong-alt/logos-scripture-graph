"""mk_fc_s4.v5.py from mk_fc_s4.v4.py. Adds: (1) every E item: the entry_attachments records for its passage; escalation items: the row's strongest_rejected_alternative;
(2) E items of other classes found inside positions[k]: the whole position is shown, and the witness adds the entry's other sentences that share 40 characters (case ignored) with it;
(3) an id 'XNNNs' not in packets.v1 whose 'XNNN' is a delta row: a new story item from that delta (a correction found from that item), its witness the entry's sentences sharing 40 characters with
the old or new sentence plus the RP and SBLGNT lines of the verses it names. usage: fix_s4v5.py IN OUT"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, (old[:60], t.count(old)); t = t.replace(old, new)
rep('cut = lambda s, n: s if len(s) <= n else s[:n] + " [...]"\n', '''cut = lambda s, n: s if len(s) <= n else s[:n] + " [...]"
ATT = json.load(open(B / "decision_trail/entry_attachments.v1.json", encoding="utf-8"))["attach"]
def tsv(n): return {tuple(map(int, a.split(".")[1:])): b for a, b in (l.split("\\t", 1) for l in (B / n).read_text(encoding="utf-8").splitlines() if "\\t" in l)}
RPV, SBV = tsv("Matt_rp.txt"), tsv("Matt_sbl.txt")
def verses(s):
    vs = list(dict.fromkeys((int(c), int(v)) for c, v in re.findall(r"\\b(\\d+):(\\d+)\\b", s)))[:6]
    return ["rp:Matt.%d.%d %s" % (c, v, RPV[(c, v)]) for c, v in vs if (c, v) in RPV] + ["sbl:Matt.%d.%d %s" % (c, v, SBV[(c, v)]) for c, v in vs if (c, v) in SBV]
def walk(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from walk(v, p + "." + k)
    elif isinstance(o, list):
        for j, v in enumerate(o): yield from walk(v, p + "[%d]" % j)
    elif isinstance(o, str): yield p, o
def shared(s, e, skip=""):
    win = {s.lower()[k:k + 40] for k in range(0, max(1, len(s) - 39), 20)}; out = []
    for p, txt in walk(e):
        if skip and p.startswith(skip): continue
        for z in re.split(r"(?<=[.;])\\s+", txt):
            if any(wd in z.lower() for wd in win) and z not in s: out.append("entry %s, a sentence sharing its words: %s" % (p.lstrip("."), cut(z, 1500)))
    return list(dict.fromkeys(out))[:8]
''')
rep('''    x = dict(its[i]); d = x["decision"]; w = list(x["witness"]); note = "shown again in sitting 4"''', '''    if i not in its and i.endswith("s") and i[:-1] in D:
        z = D[i[:-1]]; d = z["decision"]; st = " ".join(str(E[d].get(k, "")) for k in ("story", "still_open", "would_change_it", "outcome")); assert z["new"] in st, (i, "new sentence not in the installed entry")
        out.append({"id": i, "kind": "S", "decision": d, "where": "story %s (a correction found from item %s, shown in sitting 4)" % (z["field"], i[:-1]), "now": z["new"], "witness": [cut(s, 3000) for s in shared(z["was"] + " " + z["new"], E[d], ".story") + verses(z["new"])]}); continue
    x = dict(its[i]); d = x["decision"]; w = list(x["witness"]); note = "shown again in sitting 4"''')
rep('''            now = t = hit[0][1]; note += "; the whole text of the entry's %s" % hit[0][0].lstrip(".")''', '''            m = re.match(r"\\.positions\\[(\\d+)\\]", hit[0][0])
            if m: pos = E[d]["positions"][int(m.group(1))]; now = json.dumps(pos, ensure_ascii=False); t = " ".join(str(pos.get(k, "")) for k in ("view", "evidence")); note += "; the whole position %s of the entry" % m.group(1); w += shared(t, E[d], ".positions[%s]" % m.group(1))
            else: now = t = hit[0][1]; note += "; the whole text of the entry's %s" % hit[0][0].lstrip(".")''')
rep('''        if now != x["now"]: note += "; the part as it now stands, whole"''', '''        if now != x["now"]: note += "; the part as it now stands, whole"
        w += ["decision_trail/entry_attachments.v1.json: %s" % json.dumps(r, ensure_ascii=False) for r in ATT if r.get("decision") == d]
        if x["where"] == "escalation": w += ["row M8-Matt-%s strongest_rejected_alternative: %s" % (d, cut(R[d].get("strongest_rejected_alternative", ""), 2000))]''')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
