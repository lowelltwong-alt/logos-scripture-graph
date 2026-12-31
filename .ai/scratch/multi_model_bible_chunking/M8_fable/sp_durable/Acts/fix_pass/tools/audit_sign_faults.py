"""Audit every row for the faults the confirm readers found in the orchestrator's scripted sign rewrite and tag pass (Acts, 2026-12-22; I006, I069, I113, I127).
Over every string field and list element of NEW (fix_pass/applied/rows_after_fix_lanes.v2.jsonl), sentence by sentence:
  A doubled tag: one verse tag right after another.
  B bare tag: a verse tag with no quotation right before it.
  C repeated quotation: the same «...» twice in one sentence.
For every (row, field) the sign rewrite touched (fix_pass/trial/sign_rewrite_changes.jsonl), against OLD (review/r1/reviewed_rows.jsonl):
  D lost quotation: a «...» of OLD's field that NEW's field no longer holds (tags stripped).
  E lost words: words outside quotations and tags in an OLD changed sentence that are not in its NEW sentence, beyond the description the rewrite replaced;
    listed when 3 or more are lost.
Prints counts and every case (cut to W), writes OUT.json (create-only). usage, from sp_durable: audit_sign_faults.py OUT.json [W]"""
import difflib, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); OUT = sys.argv[1]; W = int(sys.argv[2]) if len(sys.argv) > 2 else 200
OLD, NEW, SIGN = "Acts/review/r1/reviewed_rows.jsonl", "Acts/fix_pass/applied/rows_after_fix_lanes.v2.jsonl", "Acts/fix_pass/trial/sign_rewrite_changes.jsonl"
if len(sys.argv) > 3: NEW = sys.argv[3]  # v4: audit another rows file (usage: audit_sign_faults.py OUT.json W ROWS.jsonl)
rd = lambda p: [json.loads(l) for l in Path(p).read_text(encoding="utf-8").splitlines() if l.strip()]  # noqa: E731
T = r"\((?:rp|sbl|web):Acts\.\d+\.\d+\)"; TAG = re.compile(" " + T); SPLIT = re.compile(r"(?<=[.!?])\s+(?![^«]*»)"); Q = re.compile(r"«[^»]+»")
WORD = re.compile(r"[A-Za-z']+")


def texts(r):
    for k, v in r.items():
        if isinstance(v, str): yield k, v
        elif isinstance(v, list): yield from (("%s[%d]" % (k, i), x) for i, x in enumerate(v) if isinstance(x, str))


old = {r["decision_id"]: r for r in rd(OLD)}; new = rd(NEW); cases = {k: [] for k in "ABCDEF"}
for r in new:
    rid = r["decision_id"]
    for f, v in texts(r):
        for s in SPLIT.split(v):
            if re.search(T + r"\s*" + T, s): cases["A"].append((rid, f, s))
            if re.search(r"(?<![»”])" + " " + T, s): cases["B"].append((rid, f, s))  # v2: a tag after a WEB quotation (”) is right
            qs = re.findall(r"«[^»]+» " + T, s)  # v2: the same quotation with the same tag; the same words at two verses or in both editions are right
            if len(qs) != len(set(qs)): cases["C"].append((rid, f, s))
            pq = [(m[1], m[2]) for m in re.finditer(r"«([^»]+)» (" + T + ")", s)]  # v3: F, a quotation inside another of the same sentence and tag (I113)
            if any(a != b and ta == tb and a in b for a, ta in pq for b, tb in pq): cases["F"].append((rid, f, s))
sign = {}
for x in rd(SIGN): sign.setdefault((x["row"], x["field"].split("/")[1]), []).append(x.get("old_description", ""))
for (rid, top), descs in sorted(sign.items()):
    o, n = old[rid].get(top), next(r for r in new if r["decision_id"] == rid).get(top)
    ov = " ".join(o) if isinstance(o, list) else str(o or ""); nv = " ".join(n) if isinstance(n, list) else str(n or "")
    nq = set(TAG.sub("", nv) and Q.findall(TAG.sub("", nv)))
    for q in sorted(set(Q.findall(TAG.sub("", ov))) - nq): cases["D"].append((rid, top, q))
    os_, ns_ = SPLIT.split(ov), SPLIT.split(nv); dw = {w.lower() for d in descs for w in WORD.findall(d)}
    sm = difflib.SequenceMatcher(None, [TAG.sub("", s) for s in os_], [TAG.sub("", s) for s in ns_], autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal": continue
        ow = [w.lower() for s in os_[i1:i2] for w in WORD.findall(Q.sub(" ", TAG.sub("", s)))]
        nw = {w.lower() for s in ns_[j1:j2] for w in WORD.findall(Q.sub(" ", TAG.sub("", s)))}
        lost = [w for w in dict.fromkeys(ow) if w not in nw and w not in dw]
        if len(lost) >= 3: cases["E"].append((rid, top, "LOST %s || OLD: %s" % (" ".join(lost), " ".join(os_[i1:i2]))))
with open(OUT, "x", encoding="utf-8", newline="\n") as fh: fh.write(json.dumps({k: [list(c) for c in v] for k, v in cases.items()}, ensure_ascii=False, indent=1) + "\n")
print(json.dumps({k: len(v) for k, v in cases.items()}))
for k, v in cases.items():
    for rid, f, s in v: print(k, rid[-3:], f, "|", s[:W])
