import sys, re, json, os, hashlib
sys.path.insert(0, r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBF\work")
from wlib import *
D = os.path.join(SP, "Rev", "review", "coverage", "WBF")
b2 = open(os.path.join(D, "after_2.jsonl"), "rb").read()
assert hashlib.sha256(b2).hexdigest() == "b93d26f176a271af6712a85a569f28802b42cf7de54798c03abb7193e7b8fe37"
open(os.path.join(WORK, "after_2.jsonl"), "wb").write(b2)
assert hashlib.sha256(open(os.path.join(WORK, "after.jsonl"), "rb").read()).hexdigest() == "0b4825527a562ffff84d5ab7cc8fb3743ec6e4f8869cdc894c7088eb4714bc1f"
A1 = rows("after.jsonl"); A2 = rows("after_2.jsonl")
print("rows", len(A1), len(A2), "ids/order equal", [r["decision_id"] for r in A1] == [r["decision_id"] for r in A2], "keys equal", all(list(a) == list(b) for a, b in zip(A1, A2)))
diffs = [(a["decision_id"], a["span"], k) for a, b in zip(A1, A2) for k in a if a[k] != b.get(k)]
print("diffs", diffs)
pk = open(os.path.join(D, "F_followup.md"), encoding="utf-8").read()
secs = re.findall(r"## (V\d), (\S+), (\w+)\n\n\*\*Before \(AFTER of the first round\):\*\*\n\n(.*?)\n\n\*\*Now:\*\*\n\n(.*?)\n(?=\n## |\Z)", pk, re.S)
print("packet sections", [(s[0], s[1], s[2]) for s in secs])
want = {"V3": "W6-005", "V4": "W4-001", "V5": "W10-005"}
by1 = {r["decision_id"]: r for r in A1}; by2 = {r["decision_id"]: r for r in A2}
for vid, vs, fld, old, new in secs:
    rid = want[vid]; t1 = by1[rid][fld]; t2 = by2[rid][fld]
    old = old.strip(); new = new.strip()
    print(vid, rid, by2[rid]["span"], "old in A1:", t1.count(old), "new in A2:", t2.count(new), "A1 with old->new == A2:", t1.replace(old, new, 1) == t2, "old still in A2:", old in t2)
acc = json.load(open(os.path.join(WORK, "account.json"), encoding="utf-8"))
P = {}
for n in (1, 2, 3, 4):
    cur = None
    for ln in open(os.path.join(D, "F_%d.md" % n), encoding="utf-8").read().split("\n"):
        m = re.match(r"### (C\d+), field (\w+)", ln)
        if m: cur = m.group(1); continue
        if ln.startswith("- NEW: ") and cur: P[cur] = ln[7:]; cur = None
meta = {m["id"]: m for m in acc["packet_meta"]}
gone = [c for c in sorted(P) if P[c] not in by2[meta[c]["row"]][meta[c]["field"]]]
print("first-round NEW texts not found verbatim in after_2:", gone, "| of", len(P))
print("fields of the 87 identical in A1 and A2:", sum(1 for c in P if c not in ("C01", "C33", "C74") and by1[meta[c]["row"]][meta[c]["field"]] == by2[meta[c]["row"]][meta[c]["field"]]))
def around(rid, fld, pat, before, after):
    t = by2[rid][fld]; m = re.search(pat, t); print("---", rid, "\n" + t[max(0, m.start() - before): m.end() + after])
around("W6-005", "boundary_rationale", r"Both verb forms are singular", 700, 1150)
around("W4-001", "boundary_rationale", r"Onset, far side of 5:14/6:1", 0, 520)
around("W10-005", "boundary_rationale", r"The mark at 22:8 begins", 330, 330)
info(["22:8", "22:9", "22:10", "5:14", "13:1"])
import unicodedata
for v in ("13:2", "13:4"):
    print(v, "dragon slices in RP & SBL:", [(q in RP[v], q in SBL[v]) for q in re.findall(r"καὶ (?:ἔδωκεν αὐτῷ ὁ δράκων|προσεκύνησαν τῷ δράκοντι)", RP[v])])
print("13:1 rp verb:", RP["13:1"].split(" ")[1], "| sbl 12:18 verb:", SBL["12:18"].split(" ")[1])
