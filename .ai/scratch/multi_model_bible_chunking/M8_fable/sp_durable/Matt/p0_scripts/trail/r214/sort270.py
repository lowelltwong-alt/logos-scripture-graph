"""R214 item 3: sort the 270 story values by what led to the rewrite. For each value: every correction of v13-v15 on that decision and field, split into
  K   = names a record reader Kn 'on M8-Matt-nnn' and that reader's own landed report (record_check_Kn.json) marks that same decision short on some layer;
  R   = names an end-review item id (or class id) and an item with that id, naming this decision, stands in the filed routed items;
  FC  = names an item of the confirm lane FC;  X = anything else (a script's form rule, an id whose item doesn't name the decision).
usage: sort270.py MATT OUT.json (create-only)"""
import json, sys, re, glob, collections as C
sys.stdout.reconfigure(encoding="utf-8"); M = sys.argv[1]; J = lambda p: json.load(open(M + "/" + p, encoding="utf-8"))
V = [v["path"] for v in J("decision_trail/checks/r205p/stages.v2.json")["values"] if any(s.startswith("STORIES") for s in v["stages"]) and not v["frozen"]]
K = C.defaultdict(list)
for n in (13, 14, 15):
    for c in J("decision_trail/stories/corrections.v%d.json" % n)["corrections"]: K["M8-Matt-" + c["decision"], c["field"]].append((n, c))
rep = {}
for f in glob.glob(M + "/decision_trail/readers/K*/record_check_K*.json"):
    r = json.load(open(f, encoding="utf-8")); k = re.search(r"record_check_(K\d+)", f).group(1); rep[k] = {d["decision_id"]: d for d in r["decisions"]}
ro = C.defaultdict(list)
for f in sorted(glob.glob(M + "/fable_end_review/*.jsonl")):
    for l in open(f, encoding="utf-8"):
        if l.strip():
            o = json.loads(l); ro[str(o.get("id") or o.get("item_id"))].append(o)
def names(o): return {str(x) for k in ("decision_id", "unit", "unit_id", "row_id") for x in [o.get(k)] if x} | {str(x) for k in ("decision_ids", "rows") for x in o.get(k) or []}
def kind(u, c):
    s = c["finding"]; m = re.match(r"(K\d+) on (M8-Matt-\d+)", s)
    if m:
        d = rep.get(m[1], {}).get(u); return ("K", m[1], {k: d.get(k) for k in ("grade", "entry", "story") if k in d}) if m[2] == u and d else ("X", s, "reader or decision doesn't match")
    ids = re.findall(r"\b[A-Z]{3,}-?[A-Z]*-\d+\b", s)
    if "FC" == (re.search(r"confirm lane (FC)", s) or [0, 0])[1]: return ("FC", s, None)
    if ids: return ("R", ids, sorted(i for i in ids if any(u in names(o) for o in ro.get(i, []))))
    return ("X", s, None)
out, cnt = [], C.Counter()
for p in V:
    a = p.split("/"); u = a[0]; f = a[2] if a[1] == "sources" else a[1]
    if u == "records": out.append({"path": p, "class": "FILE_DIGEST"}); cnt["FILE_DIGEST"] += 1; continue
    ks = [(n, *kind(u, c), c) for n, c in K[u, f]]; t = "+".join(sorted({k[1] for k in ks})); cnt[t] += 1
    out.append({"path": p, "class": t, "corrections": [{"v": k[0], "kind": k[1], "by": k[2], "detail": k[3], "finding": k[4]["finding"], "index": k[4].get("index"), "sources": k[4].get("sources")} for k in ks]})
json.dump({"values": out, "counts": cnt}, open(sys.argv[2], "x", encoding="utf-8"), ensure_ascii=False, indent=1)
print(cnt); 
for t in cnt:
    if t in ("K", "FILE_DIGEST"): continue
    print("\n", t, sorted({o["path"].split("/")[0][-3:] + "/" + o["path"].split("/", 1)[1].replace("sources/", "s:") for o in out if o["class"] == t}))
print("\nR ids not naming", [(o["path"], c["by"], c["detail"]) for o in out for c in o.get("corrections", []) if c["kind"] == "R" and not c["detail"]])
print("K with no short mark", [(o["path"], c["by"], c["detail"]) for o in out for c in o.get("corrections", []) if c["kind"] == "K" and not any(v in ("thin", "false", "incomplete") for v in c["detail"].values())][:10]); print("routed ids", len(ro))
