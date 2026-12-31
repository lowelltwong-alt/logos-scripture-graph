"""corrections.v13 (stories) from item files, in order. Each item: decision, field, index (or null to append), must_hold (words the old sentence must hold), new (one sentence), sources (fact ids, each checked against IDS), reason, finding.
The old sentence is read from the filed story, never typed. Several items on one story apply in file order; an index counts in the story as the earlier items left it.
usage: mk_c13.v2.py STORIES_DIR IDS.json OUT.json ITEMS.json [ITEMS.json ...]   (OUT create-only)"""
import json, re, sys
from pathlib import Path
M = {}
for p in sorted(Path(sys.argv[1]).glob("b[0-9][0-9].json")): M.update({k[-3:]: {f: (v if f != "sources" else {a: list(b) for a, b in v.items()}) for f, v in e.items()} for k, e in json.load(open(p, encoding="utf-8")).items()})
IDS = json.load(open(sys.argv[2], encoding="utf-8")); SPL = lambda x: [y for y in re.split(r"(?<=[.?!])\s+", x.strip()) if y]
out, why = [], []
for f_ in sys.argv[4:]:
    I = json.load(open(f_, encoding="utf-8")); why.append(I["why"])
    for it in I["items"]:
        d, f = it["decision"], it["field"]; s = SPL(M[d][f]); src = M[d]["sources"][f]
        if s == ["Nothing is open."] and src == [] and it.get("index") == 0: src.append([])
        if len(SPL(it["new"])) != 1: raise SystemExit("REFUSED %s %s: the new text is not one sentence: %s" % (d, f, it["new"][:90]))
        bad = [z for z in it["sources"] if z not in IDS[d]["facts"]]
        if bad: raise SystemExit("REFUSED %s %s: source ids not among its facts: %s" % (d, f, bad))
        c = {"decision": d, "field": f}
        if it.get("index") is None: c["after_last"] = True; s.append(it["new"]); src.append(it["sources"])
        else:
            old = s[it["index"]]
            if it["must_hold"] not in old: raise SystemExit("REFUSED %s %s [%d]: old sentence lacks %r: %s" % (d, f, it["index"], it["must_hold"], old[:140]))
            c["old"] = old; s[it["index"]] = it["new"]; src[it["index"]] = it["sources"]
        M[d][f] = " ".join(s); c.update({"new": it["new"], "sources": it["sources"], "reason": it["reason"], "finding": it["finding"]}); out.append(c)
Path(sys.argv[3]).open("x", encoding="utf-8", newline="\n").write(json.dumps({"schema": "m8_story_corrections.v1", "why": " ".join(dict.fromkeys(why)), "corrections": out}, ensure_ascii=False, indent=1) + "\n"); print(len(out), "corrections from", len(sys.argv) - 4, "item files")
