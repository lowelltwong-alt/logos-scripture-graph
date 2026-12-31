import json, sys
sp = sys.argv[1] + "/Acts/"
pm = json.load(open(sp + "pmarks_Acts.json", encoding="utf-8"))
for k in ("none_prints_verses", "sbl_renumbered", "rp_separate_file", "rp_paragraph_midverse", "web_empty_verse_markers", "sbl_absent_verses", "numbering"):
    print(k, "=", json.dumps(pm[k], ensure_ascii=False)[:300])
print("web_paragraph_midverse", type(pm["web_paragraph_midverse"]).__name__, len(pm["web_paragraph_midverse"]))
vi = json.load(open(sp + "verse_inventory.json", encoding="utf-8"))
print("vi keys", sorted(vi), {k: vi[k] for k in vi if k != "chapters"})
for f in ("Acts_rp.txt", "Acts_sbl.txt"):
    L = [x for x in open(sp + f, encoding="utf-8").read().split("\n") if x.strip()]
    print(f, len(L), repr(L[0][:30]), [x.split("\t")[0] for x in L if x.startswith(("Acts.24.6", "Acts.24.7", "Acts.24.8", "Acts.19.4", "Acts.28.29"))])
W = open(sp + "Acts_web_clean.txt", encoding="utf-8").read().split("\n")
print("web lines", len(W), [x[:40] for x in W[:3]], [x[:30] for x in W if "[fn]" in x and len(x) < 20][:5])
