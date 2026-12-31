import collections, json, subprocess, sys
W = r"C:\wt\logos-t423-m8-fable"; P = ".ai/scratch/multi_model_bible_chunking/M8_fable/"
def g(*a): return subprocess.run(["git", "-C", W, *a], capture_output=True).stdout.decode("utf-8", "replace")
C = g("rev-parse", "origin/main").strip(); print("origin/main as last fetched", C[:12])
T = g("ls-tree", "-r", "--name-only", C, P).splitlines(); local = {"1Chr","1Cor","1Kgs","1Sam","2Chr","2Kgs","2Sam","Dan","Deut","Eccl","Esth","Exod","Ezek","Ezra","Gen","Isa","Jer","Job","John","Josh","Judg","Lam","Lev","Neh","Num","Prov","Ps","Ruth","Song"}
by = collections.defaultdict(list)
for t in T:
    s = t[len(P):].split("/")
    if s[0] == "book_chunks" and len(s) > 1: by[s[1].split(".")[0]].append(t)
new = sorted(b for b in by if b not in local); print("book folders on main", len(by), "| not on this branch", len(new)); tot = collections.Counter()
for b in new:
    R = []
    for t in by[b]:
        if t.endswith(".jsonl"):
            x = [json.loads(l) for l in g("show", "%s:%s" % (C, t)).splitlines() if l.strip()]
            if len(x) > len(R): R = x
    why = sum(bool(x.get("boundary_rationale")) for x in R); rej = sum(bool(x.get("strongest_rejected_alternative")) for x in R); cf = collections.Counter(str(x.get("confidence")) for x in R)
    oth = [t[len(P):] for t in T if ("/%s/" % b) in t or ("/%s_" % b) in t]; k = collections.Counter("/".join(o.split("/")[:2]) if o.startswith("sp_durable") else o.split("/")[0] for o in oth)
    print("%-6s rows %3d why %3d rejected %3d %s | files %d %s" % (b, len(R), why, rej, dict(cf.most_common()), len(oth), dict(k.most_common(4)))); tot["rows"] += len(R); tot["why"] += why; tot["rej"] += rej; tot["low"] += cf.get("low", 0); tot["ml"] += cf.get("medium_low", 0)
print(dict(tot)); print([t[len(P):] for t in T if "LEAN" in t or "INDEX" in t.upper()][:12])
