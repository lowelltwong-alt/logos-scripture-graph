"""Exact edits to the hand-written stories: OPEN.json {id: new still_open}, STORY.json [[id, old sentence, new sentence]]. Each old sentence stands once in that story. The old files stay beside as .pre_<sha12>.
usage, from SP: apply_story_edits.py OPEN.json STORY.json [--dry OUT_DIR]"""
import hashlib, json, os, sys
from pathlib import Path
O = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); W = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8")); D = Path("Luke/decision_trail/stories"); dry = Path(sys.argv[4]) if len(sys.argv) > 4 else None; done, new = set(), {}
js = lambda t: json.dumps(t, ensure_ascii=False)[1:-1]  # noqa: E731
for p in sorted(D.glob("b0[1-8].json")):
    raw = p.read_bytes(); t = raw.decode("utf-8"); want = json.loads(t); ids = list(want)
    for i in ids:
        E = [(want[i]["still_open"], O[i], "o")] if i in O else []; E += [(a, b, k) for k, (j, a, b) in enumerate(W) if j == i]
        for a, b, k in E:
            x = t.index('"%s": {' % i); n = ids.index(i) + 1; y = t.index('"%s": {' % ids[n]) if n < len(ids) else len(t); seg = t[x:y]; assert a != b and seg.count(js(a)) == 1, (i, a); t = t[:x] + seg.replace(js(a), js(b)) + t[y:]
            f = "still_open" if k == "o" else "story"; assert want[i][f].count(a) == 1; want[i][f] = want[i][f].replace(a, b); done.add(i if k == "o" else ("s", k))
    assert json.loads(t) == want, p.name; new[p] = (raw, t.encode("utf-8"))
assert done == set(O) | {("s", k) for k in range(len(W))}, "an edit found no place"
for p, (raw, b) in new.items():
    if raw == b: continue
    if dry: dry.mkdir(parents=True, exist_ok=True); (dry / p.name).write_bytes(b); continue
    with open(p.with_name(p.name + ".pre_" + hashlib.sha256(raw).hexdigest()[:12]), "xb") as h: h.write(raw)
    t = p.with_name(p.name + ".new"); t.write_bytes(b); os.replace(t, p)
print(len(O), "open points and", len(W), "sentences set")
