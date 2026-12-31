"""v4 (mk_sample_v4.py): decision number by pattern. v3 of sample.py: for each copy, every place in the pool where the copied text stands (up to 6), with the place that belongs to the same decision flagged
('same_decision': its JSON place or its line's decision_id holds the decision's number), because the cover keeps only the first place found (070's story_by was credited to
034's identical field). Gaps are listed as [text, verdict]. usage (from SP): sample.v3.py JUDGE.json COVER.json PER_TIER OUT.json (create-only)"""
import collections, hashlib, json, random, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "campaign/decision_index")
import check_minimum_trail as CM  # noqa: E402
J, C = (json.loads(Path(p).read_text(encoding="utf-8")) for p in sys.argv[1:3]); k = int(sys.argv[3]); random.seed(205)
now = CM.leaves(json.loads(Path("Matt/disputes.json").read_text(encoding="utf-8")))[0]; old = CM.leaves(json.loads(Path(C["read_copy"]).read_text(encoding="utf-8")))[0]
S = []
def walk(v, at, f, did):
    if isinstance(v, str):
        if len(v) >= 40: S.append((f, at, did, v))
    elif isinstance(v, dict):
        d2 = v.get("decision_id", did); [walk(x, f"{at}/{kk}", f, d2) for kk, x in v.items()]
    elif isinstance(v, list): [walk(x, f"{at}/{i}", f, did) for i, x in enumerate(v)]
for f in C["pool_files"]:
    t = Path(f).read_text(encoding="utf-8")
    if f.endswith(".jsonl"): [walk(json.loads(l), f"line{i + 1}", f, None) for i, l in enumerate(t.splitlines()) if l.strip()]
    else: walk(json.loads(t), "", f, None)
cov = {v["path"]: v for v in C["values"]}; by = collections.defaultdict(list)
for v in J["values"]: by[v["verdict"]].append(v)
out = []
for t, L in sorted(by.items()):
    fz = [v for v in L if v["frozen"]]; nf = [v for v in L if not v["frozen"]]; a = min(len(fz), (k + 1) // 2)
    for v in random.sample(fz, a) + random.sample(nf, min(len(nf), k - a)):
        c = cov.get(v["path"], {}); u = (re.match(r"M8-Matt-(\d{3})", v["path"]) or [None, None])[1]; val = now.get(v["path"]); cps = []
        for x in [x for x in c.get("cover", []) if x[0] == "copy"]:
            txt = val[x[1]:x[1] + x[2]]
            places = [{"file": f, "place": at, "same_decision": bool(u) and (f"/{u}/" in at + "/" or (did or "").endswith(u))} for f, at, did, s in S if txt in s][:6]
            cps.append({"from_char": x[1], "chars": x[2], "first_found": {"file": x[3], "place": x[4]}, "all_places": places, "file_sha256": C["pool_files"][x[3]]})
        out.append({"tier": t, "path": v["path"], "frozen": v["frozen"], "now": val, "as_read": old.get(v["path"], "<absent>"), "copies": cps,
                    "as_read_pieces": [[x[1], x[2]] for x in c.get("cover", []) if x[0] == "as_read"], "gaps": v.get("gaps"), "basis": v.get("basis"), "items_checked": v.get("finish_v12")})
rep = {"schema": "m8_r205a_sample.v3", "judge": {"path": sys.argv[1], "sha256": hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest()}, "cover": {"path": sys.argv[2], "sha256": hashlib.sha256(Path(sys.argv[2]).read_bytes()).hexdigest()},
       "per_tier": k, "seed": 205, "sample": out}
Path(sys.argv[4]).open("x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False, indent=1) + "\n")
nsd = sum(1 for o in out for c in o["copies"] if c["all_places"] and not any(p["same_decision"] for p in c["all_places"]))
print(len(out), "sampled", dict(collections.Counter(o["tier"] for o in out)), "| copies with no same-decision place among those found:", nsd, "of", sum(len(o["copies"]) for o in out))
