"""lean_sizes with decision 113 measured again through the fixed viewer, in sizes.py's own form (per part: chars, lines, lines of 25+ chars), totals and min/median/max redone;
every other entry kept. usage (from SP): resize_113.py SIZES.json OUT.json (create-only)"""
import json, subprocess, sys
S = json.load(open(sys.argv[1], encoding="utf-8")); x = {}
for c in ("text", "reasons", "readers", "changes", "endreview", "entry", "story"):
    r = subprocess.run([sys.executable, "-B", "Matt/p0_scripts/trail/rc_view.v3.py", c, "113"], capture_output=True, text=True, encoding="utf-8"); o = r.stdout
    assert r.returncode == 0 and o.strip(), c; x[c] = [len(o), o.count("\n"), sum(1 for l in o.split("\n") if len(l.strip()) >= 25)]
old = S["per"]["113"]; S["per"]["113"] = {"chars": sum(v[0] for v in x.values()), "lines": sum(v[1] for v in x.values()), "parts": x}
c = sorted(v["chars"] for v in S["per"].values()); S["chars"] = sum(c); S["lines"] = sum(v["lines"] for v in S["per"].values()); S["chars_min_median_max"] = [c[0], c[len(c) // 2], c[-1]]
S["note_113"] = "113 measured again after the viewer fix (its text part had failed on SBLGNT's missing 17:21); before: chars %d, lines %d, text %s" % (old["chars"], old["lines"], old["parts"]["text"])
open(sys.argv[2], "x", encoding="utf-8", newline="\n").write(json.dumps(S, ensure_ascii=False, indent=1) + "\n"); print("113", old["chars"], old["parts"]["text"], "->", S["per"]["113"]["chars"], x["text"])
