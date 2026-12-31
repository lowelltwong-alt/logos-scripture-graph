"""Byte check of row 181's two marks claims (the confirm lane FC, sitting 4, item R010: cannot_tell only because pmarks_Matt.json was not among its inputs), against pmarks_Matt.json:
 (1) 'RP pilcrow at 26:36; none again until 26:47': Matt.26.36 in rp_paragraph_starts, none of 26:37..26:46 there or in rp_paragraph_midverse, and Matt.26.47 there;
 (2) 'WEB paragraph starts 26:36, 26:39 and 26:40 in the first prayer round, and a new one at 26:42': within 26:36-26:41 the WEB starts are exactly 26:36, 26:39, 26:40, and 26:42 is one;
     other starts in 26:43-26:46 are reported for information (the claim says nothing of them); mid-verse WEB marks reported. (v2; the first draft counted 26:43 against the claim.)
usage: check_r181_marks.py PMARKS ROWS OUT.json (create-only)"""
import hashlib, json, sys
pm = json.load(open(sys.argv[1], encoding="utf-8")); R = [json.loads(l) for l in open(sys.argv[2], encoding="utf-8") if '"M8-Matt-181"' in l][0]
S = R["observed_substrate_signals"]; c1, c2 = "RP pilcrow at 26:36; none again until 26:47 (EXTRACTED)", "WEB paragraph starts 26:36, 26:39 and 26:40 in the first prayer round, and a new one at 26:42, where the second begins (EXTRACTED)"
assert c1 in S and c2 in S
v = lambda n: "Matt.26.%d" % n; rp = set(pm["rp_paragraph_starts"]); rpm = set(pm.get("rp_paragraph_midverse", {})); web = set(pm["web_paragraph_starts"]); webm = pm.get("web_paragraph_midverse", [])
r1 = {"claim": c1, "26:36 in rp_paragraph_starts": v(36) in rp, "none of 26:37-26:46 (starts or mid-verse)": not any(v(n) in rp or v(n) in rpm for n in range(37, 47)), "26:47 in rp_paragraph_starts": v(47) in rp}
want = {36, 39, 40, 42}; got = {n for n in range(36, 47) if v(n) in web}
r2 = {"claim": c2, "web_paragraph_starts in 26:36-26:46": sorted("26:%d" % n for n in got), "first round 26:36-26:41 exactly 26:36, 26:39, 26:40": {n for n in got if n <= 41} == {36, 39, 40}, "26:42 a start": 42 in got, "other starts in 26:43-26:46 (information)": sorted("26:%d" % n for n in got if n > 42), "web mid-verse marks in 26:36-26:46": [m for m in webm if any(str(m).startswith(v(n)) or (isinstance(m, (list, dict)) and v(n) in json.dumps(m)) for n in range(36, 47))]}
ok = all(x for k, x in r1.items() if k != "claim") and r2["first round 26:36-26:41 exactly 26:36, 26:39, 26:40"] and r2["26:42 a start"]
rep = {"schema": "m8_fc_r010_marks_check.v1", "item": "R010 (row M8-Matt-181 observed_substrate_signals)", "pmarks": {"path": "Matt/pmarks_Matt.json", "sha256": hashlib.sha256(open(sys.argv[1], "rb").read()).hexdigest()}, "rows": {"path": "Matt/review/r1/rows_fixed.b8.jsonl", "sha256": hashlib.sha256(open(sys.argv[2], "rb").read()).hexdigest()}, "checks": [r1, r2], "verdict": "PASS" if ok else "FAIL"}
open(sys.argv[3], "x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False, indent=1) + "\n"); print(rep["verdict"], json.dumps(rep["checks"], ensure_ascii=False)[:600])
