import json, collections
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W10"
d = json.load(open(OUT + r"\work\W10_rows.jsonl.validator_report.json", encoding="utf-8"))
print("summary", json.dumps(d["summary"], ensure_ascii=False)[:700])
for m in ("universals", "register"):
    v = d[m]
    print("##", m, {k: (x if not isinstance(x, (list, dict)) else "%s%d" % (type(x).__name__[0], len(x))) for k, x in v.items()})
    for k, x in v.items():
        if isinstance(x, list) and x and isinstance(x[0], dict):
            c = collections.Counter()
            for it in x:
                c[" | ".join("%s=%s" % (kk, str(it[kk])[:50]) for kk in it if kk in ("rule", "check", "kind", "class", "term", "word", "pattern", "universal", "code", "family"))] += 1
            print("  ", k, len(x))
            for kk, n in c.most_common(14): print("     ", n, kk)
            print("      eg", json.dumps(x[0], ensure_ascii=False)[:380])
rm = d["refs_mirror"]
print("## refs_mirror worklist")
for it in rm.get("worklist_citations", [])[:15]:
    print("   ", json.dumps(it, ensure_ascii=False)[:230])
print("   orphan warns", rm.get("orphan_ref_warn_count"), "disagreements", rm["mirror_reading"].get("disagreement_count"))
s5 = open(OUT + r"\work\s5_out.txt", encoding="utf-8").read().split("\n")
print("## s5")
for l in s5:
    if "no-tier-end" in l: continue
    print(l[:190])
print("no-tier-end count", sum("no-tier-end" in l for l in s5))
for l in s5:
    if "no-tier-end" in l and "Greek witnesses" not in l and "World English" not in l: print(l[:170])
