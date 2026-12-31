"""Stories after one more correction file, built on the filed third-writing b-files: the campaign's apply_corrections.py makes the merged stories (old sentence must match, one sentence in, one out, or appended after the last),
then each b-file is written again with the corrected fields, and every story a correction touched adds, as mk_story_files.v5 does, "; N sentence(s) corrected afterwards in decision_trail/stories/<file>" to its 'by'.
A story no correction touches is written back byte for byte (asserted). usage: build_stories_c13.py APPLY_CORRECTIONS.py CORRECTIONS.json STORIES_DIR OUTDIR   (OUTDIR create-only)"""
import json, subprocess, sys
from pathlib import Path
AP, CF, SD, O = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4]); O.mkdir(parents=True)
B = sorted(SD.glob("b[0-9][0-9].json")); tmp = O / "_merged.json"
r = subprocess.run([sys.executable, "-B", str(AP), str(CF), str(tmp)] + [str(b) for b in B], capture_output=True, text=True, encoding="utf-8")
if r.returncode or not tmp.exists(): raise SystemExit("apply_corrections refused: " + (r.stdout + r.stderr)[-800:])
M = json.load(open(tmp, encoding="utf-8")); C = json.load(open(CF, encoding="utf-8"))["corrections"]; tmp.unlink()
n_all = 0
for b in B:
    old = json.load(open(b, encoding="utf-8")); out = {}
    for k, v in old.items():
        n = sum(x["decision"] == k[-3:] for x in C); w = M[k[-3:]]
        if not n: assert json.dumps(w, ensure_ascii=False) == json.dumps(v, ensure_ascii=False), k; out[k] = v; continue
        out[k] = {**{f: w[f] for f in v}, "by": v["by"] + "; %d sentence%s corrected afterwards in decision_trail/stories/%s" % (n, "s" if n > 1 else "", CF.name)}; n_all += n
    (O / b.name).open("x", encoding="utf-8", newline="\n").write(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print(b.name, len(out), "corrected stories", sum(out[k] != old[k] for k in out))
assert n_all == len(C), (n_all, len(C)); print(r.stdout.strip())
