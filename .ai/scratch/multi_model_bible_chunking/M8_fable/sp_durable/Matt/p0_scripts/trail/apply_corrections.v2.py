"""v2 (mk_apply_v2.py): a bare 'Nothing is open.' with no sources may be replaced. Put the hand corrections into the merged stories. usage: apply_corrections.py CORRECTIONS.json OUT.json STORIES.json ...   (OUT is create-only)"""
import json, re, sys
C = json.load(open(sys.argv[1], encoding="utf-8")); M = {}; SPL = lambda s: [x for x in re.split(r"(?<=[.?!])\s+", s.strip()) if x]  # noqa: E731
for p in sys.argv[3:]:
    for k, v in json.load(open(p, encoding="utf-8")).items():
        if k[-3:] in M: sys.exit("REFUSED: %s stands twice" % k)
        M[k[-3:]] = v
for c in C["corrections"]:
    e, f = M[c["decision"]], c["field"]; s, src = SPL(e[f]), e["sources"][f]
    if s == ["Nothing is open."] and src == [] and c.get("old") == "Nothing is open.": src.append([])  # v2: the bare convention sentence has no sources
    if len(s) != len(src) or len(SPL(c["new"])) != 1: sys.exit("REFUSED: sentences and sources of %s %s do not match" % (c["decision"], f))
    if c.get("after_last"): s.append(c["new"]); src.append(c["sources"])
    elif s.count(c["old"]) == 1: i = s.index(c["old"]); s[i] = c["new"]; src[i] = c["sources"]
    else: sys.exit("REFUSED: the old sentence is not in %s %s" % (c["decision"], f))
    e[f] = " ".join(s)
open(sys.argv[2], "xb").write((json.dumps(M, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print(len(M), "stories,", len(C["corrections"]), "corrections, most sentences in a corrected story:", max(len(SPL(M[c["decision"]]["story"])) for c in C["corrections"]))
