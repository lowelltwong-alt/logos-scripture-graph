"""Every text the corrections change, old beside new, for a fresh reader of the corrected prose. usage (from sp_durable): mk_prose_set.py DISPUTES_BEFORE.json DISPUTES_AFTER.json ANSWERS.json FINDINGS.json OUT.json
own_wording is true where the new text is not what the readers' own old and new words give when put in as they stand (a join, a case change, an added full stop, an entry or line no reader wrote).
put_in and taken_out show the differing words, so the reader can find them."""
import difflib, itertools
import hashlib, json, re, sys
from collections import Counter, defaultdict
from pathlib import Path
load = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); A, B = ({e["decision_id"]: e for e in load(p)["entries"]} for p in sys.argv[1:3])
fix = defaultdict(list)
for f in load(sys.argv[4]) if isinstance(load(sys.argv[4]), list) else load(sys.argv[4])["findings"]:
    for x in f["fixes"]: fix[f["id"]].append((x["old"], x["new"]))
ed = defaultdict(list)
for e in load(sys.argv[3])["edits"]: ed[("M8-Acts-" + e["id"][-3:], e["field"])].append(e)
def readers_words(old, new, F):
    """True when some order of the readers' own replacements, put in word for word, gives the new text"""
    if not isinstance(old, str) or not isinstance(new, str) or not F: return False
    ps = [x for q in F for x in fix[q] if x[0] and x[0] in old or x[1] in new]
    for order in itertools.islice(itertools.permutations(ps), 200):
        s = old
        for a, b in order: s = s.replace(a, b, 1) if a and a in s else s
        if s == new: return True
    return False
def moved(old, new):
    a, b = str(old or "").split(), str(new or "").split(); o = [(k, " ".join(a[i:j]), " ".join(b[x:y])) for k, i, j, x, y in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if k != "equal"]
    return [x[1] for x in o if x[1]], [x[2] for x in o if x[2]]
def leaves(v, at=""):
    if isinstance(v, dict): return [q for k, w in v.items() for q in leaves(w, at + "/" + k)]
    if isinstance(v, list): return [q for n, w in enumerate(v) for q in leaves(w, at + "/" + str(n))]
    return [(at[1:], v)]
items = []
for i in sorted(B):
    a, b = dict(leaves(A.get(i, {}))), dict(leaves(B[i]))
    for f in [k for k in b if a.get(k) != b[k]] + [k for k in a if k not in b]:
        E = [e for (j, g), es in ed.items() if j == i and (g == f or f.startswith(g + "/")) for e in es]; F = sorted({q for e in E for q in re.findall(r"[KP]\d+-\d+", json.dumps(e["because"]))}); out, put = moved(a.get(f), b.get(f))
        items.append({"decision_id": i, "field": f, "old": a.get(f), "new": b.get(f), "findings": F, "own_wording": not readers_words(a.get(f), b.get(f), F), "taken_out": out, "put_in": put})
o = {"schema": "m8_acts_prose_set.v1", "before_sha256": hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest(), "after_sha256": hashlib.sha256(Path(sys.argv[2]).read_bytes()).hexdigest(), "items": items}
Path(sys.argv[5]).write_text(json.dumps(o, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
top = lambda f: re.sub(r"/\d+", "/n", f); print("entries", len({x["decision_id"] for x in items}), "items", len(items), "chars old", sum(len(str(x["old"] or "")) for x in items), "new", sum(len(str(x["new"] or "")) for x in items))
print("fields", Counter(top(x["field"]) for x in items).most_common()); print("own wording", Counter(top(x["field"]) for x in items if x["own_wording"]).most_common())
