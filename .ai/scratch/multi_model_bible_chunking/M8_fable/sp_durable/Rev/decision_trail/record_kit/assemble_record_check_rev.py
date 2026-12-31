"""assemble_record_check_rev.py --todo todo_R1.json --packet DIR --dir OUT --attempt ID --out record_check_R1.json
Checks one record reader's answer files for Revelation and writes the report. It refuses unless every passage has one grade, every decision one verdict on its entry and its story, every quoted text stands where the reader says, and every fault carries the words to put there."""
import argparse, hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
ap = argparse.ArgumentParser(); [ap.add_argument("--" + x, required=True) for x in ("todo", "packet", "dir", "attempt", "out")]; a = ap.parse_args()
T = json.loads(Path(a.todo).read_text(encoding="utf-8")); P, O = Path(a.packet), Path(a.dir); bad, txt, ansh = [], {}, {}; sha = lambda b: hashlib.sha256(b).hexdigest(); sq = lambda s: re.sub(r"\s+", " ", str(s)).strip()  # noqa: E731
WHERE = ("reasons", "listed_because", "rival", "positions", "escalation", "ruling/reason", "ruling/by", "ruling/decision", "before_after", "outcome", "still_open", "would_change_it", "story"); WHO = T["reader"]
if T["attempt"] != a.attempt: sys.exit("REFUSED: this list belongs to attempt %s" % T["attempt"])
for f in T["reasons"] + T["records"]:
    b = (P / f["file"]).read_bytes(); txt[f["file"]] = b.decode("utf-8")
    if sha(b) != f["sha256"]: bad.append("%s is not at its digest" % f["file"])
def load(n):
    p = O / n
    if not p.is_file(): bad.append("%s is missing" % n); return {}
    b = p.read_bytes(); ansh[n] = sha(b)
    try: return json.loads(b.decode("utf-8"))
    except ValueError as e: bad.append("%s is not JSON: %s" % (n, e)); return {}
def block(t, i):                                              # the lines under the heading that names this id
    for m in re.finditer(r"(?ms)^## [^\n]*\(([^()\n]*)\)\n.*?(?=^## |\Z)", t):
        if i in re.split(r"[,\s]+", m[1]): return sq(m[0])
    return ""
said = lambda s, n=8: isinstance(s, str) and len(s.split()) >= n; G, REC, F, ROWF, BW = [], [], {}, [], []; RE_ = {}; RR = {}  # noqa: E731
for f in T["records"]: RE_.update({i: txt[f["file"]] for ids in f["ids"] for i in ids})
for f in T["reasons"]: RR.update({i: txt[f["file"]] for i in f["ids"]})
for n, f in enumerate(T["records"], 1):
    nm = "E%02d" % n; e = load(nm + ".json"); mine = {i for ids in f["ids"] for i in ids}; last = n == len(T["records"])
    for x in e.get("findings") or []:
        i, k = str(x.get("id")), x.get("decision_id"); at = "%s %s" % (nm, i)
        if i in F or not re.fullmatch(re.escape(WHO) + r"-\d+", i): bad.append("%s: the id must be %s- and a number used once" % (at, WHO))
        F[i] = x; re_only = x.get("where") == "reasons" and last and k in RR
        if k not in mine and not re_only: bad.append("%s: %s is not in this file" % (at, k)); continue
        if x.get("where") not in WHERE or x.get("kind") not in ("false", "missing", "thin"): bad.append("%s: where or kind is not one of the allowed words" % at)
        if not said(x.get("why"), 5) or not said(x.get("record"), 2): bad.append("%s: why and record need words" % at)
        src = block(RR[k], k) if x.get("where") == "reasons" else block(RE_[k], k)
        if x.get("kind") == "false" and (not sq(x.get("text")) or sq(x.get("text")) not in src): bad.append("%s: its text does not stand word for word in the %s of %s" % (at, "reasons" if x.get("where") == "reasons" else "record", k))
        if not x.get("fixes"): bad.append("%s: no fixes" % at)
        for y in x.get("fixes") or []:
            if "old" not in y or not said(y.get("new"), 1): bad.append("%s: a fix needs old (empty if nothing is replaced) and new" % at)
            elif y["old"] and sq(y["old"]) not in block(RE_.get(k, ""), k) + " " + block(RR.get(k, ""), k): bad.append("%s: old does not stand word for word there: %s" % (at, sq(y["old"])[:80]))
    if [sorted(x.get("decision_ids") or []) for x in e.get("records") or []] != [sorted(i) for i in f["ids"]]: bad.append("%s: the records are not one for each heading, in order: %s" % (nm, f["ids"]))
    for x in e.get("records") or []:
        ids = x.get("decision_ids") or ["?"]; at = "%s %s" % (nm, ids[0]); own = {i for i, y in F.items() if y.get("decision_id") in ids and y.get("where") != "reasons"}; st = {i for i in own if F[i].get("where") == "story"}
        for w, z in (("entry", own - st), ("story", st)):
            if x.get(w) not in ("true", "false", "incomplete"): bad.append("%s: %s must be true, false or incomplete" % (at, w))
            elif (x[w] == "true") == bool(z): bad.append("%s: %s is %s, but it has %d findings" % (at, w, x[w], len(z)))
        if not isinstance(x.get("statements_checked"), int) or x["statements_checked"] < 1: bad.append("%s: statements_checked must be a count" % at)
        REC += [dict({k: v for k, v in x.items() if k != "decision_ids"}, decision_id=i, span=T["span"].get(i)) for i in ids]          # one for each passage of a joined decision
    for x in e.get("row_statements_false") or []:
        if not sq(x.get("text")) or sq(x.get("text")) not in block(RR.get(str(x.get("decision_id")), ""), str(x.get("decision_id"))): bad.append("%s: a row statement is not quoted word for word: %s" % (nm, sq(x.get("text"))[:60]))
        ROWF.append(x)
    BW += e.get("boundary_wrong") or []
for n, f in enumerate(T["reasons"], 1):
    nm = "G%02d" % n; g = load(nm + ".json")
    if [x.get("decision_id") for x in g.get("grades") or []] != f["ids"]: bad.append("%s: the grades are not one for each passage of the file, in its order: %s" % (nm, f["ids"]))
    for x in g.get("grades") or []:
        k = str(x.get("decision_id")); at = "%s %s" % (nm, k); t = block(RR.get(k, ""), k)
        if x.get("grade") not in ("real", "thin", "false") or not said(x.get("why")): bad.append("%s: grade must be real, thin or false, with a why of a sentence" % at)
        for q in x.get("seam_words") or [None]:
            if not q or sq(q) not in t: bad.append("%s: seam words not in the reasons file: %s" % (at, str(q)[:60]))
        y = F.get(str(x.get("finding")))
        if x.get("grade") != "real" and (not y or y.get("decision_id") != k or y.get("where") != "reasons"): bad.append("%s: a grade of thin or false needs a finding with where reasons" % at)
        G.append(dict(x, span=T["span"].get(k)))
if bad: print("REFUSED: %d" % len(bad)); print("\n".join(bad[:40])); sys.exit(1)
c = lambda v: sum(x["grade"] == v for x in G); ok = not (F or ROWF or BW)  # noqa: E731
d = {"schema": "m8_record_check.v1", "book": "Rev", "reader": WHO, "attempt_id": a.attempt, "rows_sha256": T["rows_sha256"], "disputes_sha256": T["disputes_sha256"], "verdict": "pass" if ok else "fail",
     "counts": {"passages": len(G), "real": c("real"), "thin": c("thin"), "false": c("false"), "findings": len(F)}, "grades": G, "records": REC, "findings": list(F.values()), "row_statements_false": ROWF, "boundary_wrong": BW, "answers_sha256": ansh, "assembled_by": "assemble_record_check_rev.py"}
b = (json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8"); Path(a.out).write_bytes(b)
print(json.dumps({"status": "WRITTEN", "sha256": sha(b), "verdict": d["verdict"], **d["counts"], "entries_not_true": sorted({x["decision_id"] for x in REC if x["entry"] != "true"}), "stories_not_true": sorted({x["decision_id"] for x in REC if x["story"] != "true"})}))
