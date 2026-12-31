"""sweep_prose.py BOOK.jsonl OUT.json: every tiered sentence OUTSIDE the WARRANT entries that has no INFERRED and says a function word of class D. Same word list, splitter and quotation stripping as sweep.py; adds 'runs to', 'turns', 'closing', 'opening', 'ending'. Sentences of the ruling's class D list are left out by exact text."""
import collections, json, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; src = (H / "sweep.py").read_text(encoding="utf-8").split("H = collections")[0].replace("sys.argv[1]", "sys.argv[1]"); exec(compile(src, "sweep.py", "exec"))
DO2 = re.compile(DO.pattern[:-3].rstrip(")") + r"|runs? (?:to|on)|turns?|clos(?:ed|ing)|open(?:ed|ing)|ending|ended|resum(?:ed|ing)|complet(?:ed|ing)|begun|began|beginning)\b"); I = json.load(open(H / "class_ids.v1.json", encoding="utf-8")); listed = {(v["row_id"], v["sentence"]) for k, v in I.items() if k[0] == "D"}
out = []; C = collections.Counter(); W = collections.Counter()
for r in rows:
    for f, v in r.items():
        if f in NOT_SPEECH or not isinstance(v, (str, list)): continue
        for loc, s in ([(f, x) for x in sentences(v)] if isinstance(v, str) else [("%s[%d]" % (f, i), str(x)) for i, x in enumerate(v)]):
            if f == "boundary_evidence_refs" and "WARRANT" in s: continue
            t = sorted(set(TIER.findall(s))); bare = re.sub(r"“[^”]*”|[\u0370-\u03ff\u1f00-\u1fff][\u0370-\u03ff\u1f00-\u1fff\s,.·;’]*", " ", s); m = sorted(set(DO2.findall(bare)))
            if t and "INFERRED" not in t and m and (r["decision_id"], s) not in listed: out.append({"row": r["decision_id"], "span": r["span"], "field": loc, "tiers": t, "words": m, "sentence": s}); C[f] += 1; W.update(m)
json.dump(out, open(sys.argv[2], "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=0)
print(len(out), "sentences,", sum(len(x["sentence"]) for x in out), "characters |", dict(C), "| tiers", collections.Counter("+".join(x["tiers"]) for x in out)); print(W.most_common(40)); print(collections.Counter(x["row"].split("-")[0] for x in out))
