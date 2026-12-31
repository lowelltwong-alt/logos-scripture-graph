"""v3 (--so-far checks what is saved and writes nothing, so a fault is seen while the part is still in front of the reader), made by port_v5.py from assemble_record_check_acts_v2.py sha256 54705dbec0b6a6b813220d589fba340ab7436e71f62605b3fc85fa8ff52e085c.
v2 (R231: reviewer_model claude-sonnet-5-6), made by port_v4.py from assemble_record_check_acts.py sha256 31ece0020112af2280094f19cea45e470d35df231b9f03c97506f383cc7dec9b.
Acts: made from Mark/review/assemble_record_check.py (sha256 25704db8ac20ff18b5f0e277d2991d430a09789c8949f861ed2ebf3dc58cd92f) by S/acts_p0/trail1/port_assembler.py. Acts has no opening page in the packet, so there are no page faults to answer.
Check one record-check reader's answer files and write its report. It refuses unless every passage of its parts has one grade and one record verdict, every quoted text stands where the
reader says, every fault is a finding with the words to put there, and, for the reader who has the last part, the list and the Greek words are answered too.
usage: assemble_record_check.py --todo todo_K1.json --packet DIR --dir OUT --attempt ID --out record_check_K1.json"""
import argparse, hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
ap = argparse.ArgumentParser(); [ap.add_argument("--" + x, required=True) for x in ("todo", "packet", "dir", "attempt", "out")]; ap.add_argument("--so-far", action="store_true"); a = ap.parse_args(); left = []
bad = []; sq = lambda s: re.sub(r"\s+", " ", str(s)).strip(); T = json.loads(Path(a.todo).read_text(encoding="utf-8")); P, O = Path(a.packet), Path(a.dir); MODEL = "claude-sonnet-5-6"  # noqa: E731
WHERE = ("reasons", "listed_because", "escalation", "ruling/reason", "ruling/by", "outcome", "still_open", "would_change_it", "story", "about", "positions", "before_after", "end_review_items"); txt = {}; ansh = {}
for f, h in T["files"].items():
    b = (P / f).read_bytes(); txt[f] = b.decode("utf-8")
    if hashlib.sha256(b).hexdigest() != h: bad.append("%s is not at its packet digest" % f)


def load(n):
    p = O / n
    if not p.is_file(): bad.append("%s is missing" % n); return {}
    b = p.read_bytes(); ansh[n] = hashlib.sha256(b).hexdigest()
    try: d = json.loads(b.decode("utf-8"))
    except ValueError as e: bad.append("%s is not JSON: %s" % (n, e)); return {}
    if d.get("reviewer_model") != MODEL: bad.append("%s: reviewer_model must be %s" % (n, MODEL))
    return d


def block(t, k):     # the lines of one passage in a packet file
    m = re.search(r"(?ms)^## %s, .*?(?=^## |\Z)" % re.escape(k), t); return sq(m.group(0).split("### What was changed since")[0]) if m else ""


said = lambda s, n=8: isinstance(s, str) and len(s.split()) >= n; G, REC, F, ROWF, BW = [], [], {}, [], []  # noqa: E731
for p in T["parts"]:
    n = p["part"]; ft, fr = (txt[f] for f in p["files"]); half = a.so_far and not (O / ("E%02d.json" % n)).is_file()
    if half: left.append("E%02d.json" % n)
    if half and not (O / ("G%02d.json" % n)).is_file(): left.insert(-1, "G%02d.json" % n); continue
    g, e = load("G%02d.json" % n), {} if half else load("E%02d.json" % n); want = [k for k in p["ids"] if k not in p["no_entry"]]
    for x in e.get("findings") or []:
        i, k = str(x.get("id")), x.get("decision_id"); b = block(fr, k); at = "E%02d %s" % (n, i)
        if i in F or not re.fullmatch(re.escape(T["reader"]) + r"-\d+", i): bad.append("%s: the id must be %s- and a number used once" % (at, T["reader"]))
        F[i] = x
        if k not in p["ids"]: bad.append("%s: %s is not a passage of this part" % (at, k)); continue
        if x.get("where") not in WHERE or x.get("kind") not in ("false", "missing", "thin"): bad.append("%s: where or kind is not one of the allowed words" % at)
        if not said(x.get("why"), 5) or not said(x.get("record"), 2): bad.append("%s: why and record need words" % at)
        if x.get("kind") == "false" and sq(x.get("text")) not in (b if x.get("where") != "reasons" else block(ft, k)): bad.append("%s: its text does not stand word for word in the %s of %s" % (at, "reasons" if x.get("where") == "reasons" else "record", k))
        if not x.get("fixes"): bad.append("%s: no fixes" % at)
        for y in x.get("fixes") or []:
            if not said(y.get("new"), 1): bad.append("%s: a fix has no new words" % at)
            if y.get("old") and sq(y["old"]) not in b: bad.append("%s: old does not stand word for word in the entry or story of %s: %s" % (at, k, sq(y["old"])[:80]))
            if "old" not in y: bad.append("%s: a fix needs old, empty if nothing is replaced" % at)
    if [x.get("decision_id") for x in g.get("grades") or []] != p["ids"]: bad.append("G%02d: the grades are not one for each passage of the part, in its order" % n)
    for x in g.get("grades") or []:
        k = x.get("decision_id"); at = "G%02d %s" % (n, k)
        if x.get("grade") not in ("real", "thin", "false") or not said(x.get("why")): bad.append("%s: grade must be real, thin or false, with a why of a sentence" % at)
        for q in x.get("seam_words") or [None]:
            if not q or sq(q) not in sq(ft): bad.append("%s: seam words not in the reasons file: %s" % (at, str(q)[:60]))
        f = F.get(str(x.get("finding")))
        if x.get("grade") != "real" and not half and (not f or f.get("decision_id") != k or f.get("where") != "reasons"): bad.append("%s: a grade of thin or false needs a finding about its reasons" % at)
        G.append(x)
    if not half and [x.get("decision_id") for x in e.get("records") or []] != want: bad.append("E%02d: the records are not one for each passage with an entry, in order: %s" % (n, want))
    for x in e.get("records") or []:
        k = x.get("decision_id"); at = "E%02d %s" % (n, k); mine = {i for i, y in F.items() if y.get("decision_id") == k and y.get("where") != "reasons"}; st = {i for i in mine if F[i].get("where") == "story"}
        for w, z in (("entry", mine - st), ("story", st)):
            if x.get(w) not in ("true", "false", "incomplete"): bad.append("%s: %s must be true, false or incomplete" % (at, w))
            elif (x[w] == "true") == bool(z): bad.append("%s: %s is %s, but it has %d findings" % (at, w, x[w], len(z)))
        if not isinstance(x.get("statements_checked"), int) or x["statements_checked"] < 1: bad.append("%s: statements_checked must be a count" % at)
        REC.append(x)
    for x in e.get("row_statements_false") or []:
        if sq(x.get("text")) not in block(ft, str(x.get("decision_id"))): bad.append("E%02d: a row statement is not quoted word for word: %s" % (n, sq(x.get("text"))[:60]))
        ROWF.append(x)
    BW += e.get("boundary_wrong") or []
L = {}
if T.get("others"):     # corrections that belong to no single entry
    L = load("L.json"); w = L.get("others") or []
    if [x.get("n") for x in w] != list(range(1, T["others"] + 1)) or any(x.get("verdict") not in ("true", "false") or not said(x.get("why"), 4) for x in w): bad.append("L.json: others must hold 1 to %d in order, each true or false with a why" % T["others"])
if T["last_part"] and a.so_far and not (O / "L.json").is_file(): left.append("L.json")
elif T["last_part"]:
    L = load("L.json"); w = L.get("words") or []
    if [x.get("n") for x in w] != list(range(1, T["words"] + 1)) or any(x.get("verdict") not in ("true", "false") or not said(x.get("why"), 4) for x in w): bad.append("L.json: words must hold 1 to %d in order, each true or false with a why" % T["words"])
    if not isinstance(L.get("missing_from_list"), list): bad.append("L.json: missing_from_list must be a list")
    for x in L.get("missing_from_list") or []:
        if x.get("decision_id") not in T["not_listed"]: bad.append("L.json: %s is not among the passages that are not listed" % x.get("decision_id"))
if bad: print("REFUSED: %d" % len(bad)); print("\n".join(bad[:40])); sys.exit(1)
if a.so_far: print("SO FAR: no fault in what is saved; nothing was written. Still to come: %s" % (", ".join(left) or "nothing: run it once more without --so-far")); sys.exit(0)
c = lambda v: sum(x["grade"] == v for x in G); ok = not (F or ROWF or BW or L.get("missing_from_list") or any(x["verdict"] == "false" for x in (L.get("words") or []) + (L.get("others") or [])))  # noqa: E731
d = {"schema": "m8_record_check.v1", "book": "Acts", "reader": T["reader"], "attempt_id": a.attempt, "reviewer_model": MODEL, "rows_sha256": T["rows_sha256"], "disputes_sha256": T["disputes_sha256"], "greek_sha256": T["greek_sha256"], "verdict": "pass" if ok else "fail",
     "counts": {"decisions": len(G), "real": c("real"), "thin": c("thin"), "false": c("false"), "findings": len(F)}, "grades": G, "records": REC, "findings": list(F.values()), "row_statements_false": ROWF, "boundary_wrong": BW, **{k: L[k] for k in ("words", "others", "missing_from_list") if k in L}, "answers_sha256": ansh, "assembled_by": "Acts/fix_pass/tools/assemble_record_check_acts_v3.py"}
b = (json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8"); Path(a.out).write_bytes(b)
print(json.dumps({"status": "WRITTEN", "sha256": hashlib.sha256(b).hexdigest(), "verdict": d["verdict"], **d["counts"], "entries_not_true": [x["decision_id"] for x in REC if x["entry"] != "true"], "stories_not_true": [x["decision_id"] for x in REC if x["story"] != "true"]}))
