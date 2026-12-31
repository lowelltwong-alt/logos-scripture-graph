"""build_stories_c13.py for corrections.v16: the same, except that a correction marked "own_words" (one reader's own replacement text for its false finding, R208) does not change the story's "by",
since that reader's read holds only while nothing else in the entry differs; such a correction stands in the corrections file, which names the reader. A story with both kinds is refused.
The count in "by" is of sentences changed or added. A story no correction touches is written back as it was (asserted).
usage: build_stories_c16.py APPLY_CORRECTIONS.v3.py CORRECTIONS.json STORIES_DIR OUTDIR   (OUTDIR create-only)"""
import json, subprocess, sys
from pathlib import Path
AP, CF, SD, O = [Path(a) for a in sys.argv[1:5]]; O.mkdir(parents=True)
B = sorted(SD.glob("b[0-9][0-9].json")); tmp = O.with_name(O.name + "_merged.json")
r = subprocess.run([sys.executable, "-B", str(AP), str(CF), str(tmp)] + [str(b) for b in B], capture_output=True, text=True, encoding="utf-8")
if r.returncode or not tmp.exists(): raise SystemExit("apply_corrections refused: " + (r.stdout + r.stderr)[-800:])
M = json.load(open(tmp, encoding="utf-8")); C = json.load(open(CF, encoding="utf-8"))["corrections"]; seen = 0
for b in B:
    old = json.load(open(b, encoding="utf-8")); out = {}; own = []
    for k, v in old.items():
        mine = [x for x in C if x["decision"] == k[-3:]]; w = M[k[-3:]]; seen += len(mine)
        if not mine:
            assert json.dumps(w, ensure_ascii=False) == json.dumps(v, ensure_ascii=False), k
            out[k] = v; continue
        kinds = {bool(x.get("own_words")) for x in mine}; assert len(kinds) == 1, ("both kinds", k)
        out[k] = {f: w[f] for f in v}
        if kinds == {True}: own.append(k); assert out[k]["by"] == v["by"] and out[k]["sources"] == v["sources"], k; continue
        n = sum(1 + len(x.get("then") or []) - (0 if x.get("old") != x["new"] else 1) for x in mine)
        out[k]["by"] = v["by"] + "; %d sentence%s corrected or added afterwards in decision_trail/stories/%s" % (n, "s" if n > 1 else "", CF.name)
    (O / b.name).open("x", encoding="utf-8", newline="\n").write(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print(b.name, len(out), "changed", [k[-3:] for k in out if out[k] != old[k]], "of them a reader's own words", [k[-3:] for k in own])
assert seen == len(C), (seen, len(C)); print(r.stdout.strip())
