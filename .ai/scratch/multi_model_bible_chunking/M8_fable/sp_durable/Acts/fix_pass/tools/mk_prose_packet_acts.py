"""The corrected prose of the Acts record, laid out for fresh readers who did not write it (R13, R253; skill careful-record-edits: changed prose is read by someone who did not write the script).
usage (from sp_durable): mk_prose_packet_acts.py PROSE_SET.json DISPUTES_IN_FORCE.json OUTDIR --readers V1,V2 --files 4 --skip M8-Acts-109,M8-Acts-114
Every passage whose prose changed stands once, with its whole entry as it is now. New words stand between the marks << and >>; the words taken out are listed below the entry.
Beside every text that holds words no reader wrote stands what those words rest on: the routed end-review line without its `what`, or the first marks and the judge's own record."""
import argparse, difflib, hashlib, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
ap = argparse.ArgumentParser(); [ap.add_argument(x) for x in ("prose", "disputes", "outdir")]; ap.add_argument("--readers", required=True); ap.add_argument("--files", type=int, required=True); ap.add_argument("--skip", default=""); ap.add_argument("--marks"); a = ap.parse_args()
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest(); load = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); P, D = load(a.prose), load(a.disputes); O = Path(a.outdir)
assert P["after_sha256"] == sha(a.disputes), "the prose set was not made on this record"
E = {e["decision_id"]: e for e in D["entries"]}; skip = set(filter(None, a.skip.split(","))); ch = {}
MECH = lambda f: f == "ruling/reason_written_by" or re.fullmatch(r"end_review_items/\d+/(item|file|sha256)", f)  # checked by check_prose_mech_acts.py
for x in P["items"]:
    if x["decision_id"] not in skip: ch.setdefault(x["decision_id"], {})[x["field"]] = x
mech = sum(1 for v in ch.values() for f in v if MECH(f)); ch = {k: {f: x for f, x in v.items() if not MECH(f)} for k, v in ch.items()}; only_mech = [k for k, v in ch.items() if not v]; ch = {k: v for k, v in ch.items() if v}
ITEMS = {}
for f in sorted(Path("Acts/fable_end_review").glob("routed_items.*.jsonl")):
    for l in f.read_text(encoding="utf-8").splitlines():
        if l.strip(): r = json.loads(l); ITEMS[r["id"]] = r
marks = Path(a.marks).read_text(encoding="utf-8")
def marked(x):
    """the new text with the words the correction put in between << and >>; taking the marks out gives the text back (asserted)"""
    new = str(x["new"]); assert "<<" not in new and ">>" not in new
    if x["old"] is None: return "<<" + new + ">>", []
    A, B = str(x["old"]).split(), new.split(); out, gone = [], []; assert " ".join(B) == re.sub(r"\s+", " ", new).strip(), "white space"
    for k, i, j, m, n in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        w = " ".join(B[m:n])
        if w: out.append(w if k == "equal" else "<<" + w + ">>")
        if k != "equal" and A[i:j]: gone.append(" ".join(A[i:j]))
    t = " ".join(out); assert t.replace("<<", "").replace(">>", "") == " ".join(B); return t, gone
def one(k):
    e, C = E[k], ch[k]; used = set(); under = []; n = [0]
    def show(label, field, text):
        if field not in C: return "- %s: %s" % (label, text)
        used.add(field); n[0] += 1; x = C[field]; t, gone = marked(x); assert x["new"] == text, (k, field); c = "C%d" % n[0]; who = ", ".join(x["findings"])
        under.append("- %s (%s): %s%s" % (c, field, "a record reader's correction, " + who if who else "put in by script on a ruling, not on a reader's finding", "".join("; taken out: “%s”" % g for g in gone)))
        return "- %s [%s]: %s" % (label, c, t)
    L = ["## %s, Acts %s" % (k, e["passage"] if isinstance(e["passage"], str) else json.dumps(e["passage"], ensure_ascii=False)), "", show("About", "about", e["about"])]
    L += [show("Listed because, %d" % (i + 1), "listed_because/%d" % i, v) for i, v in enumerate(e["listed_because"])]
    for i, p in enumerate(e["positions"]):
        for w in ("view", "evidence"):
            f = "positions/%d/%s" % (i, w)
            if f in C: L.append(show("Position of %s, its %s" % (p["who"], w), f, p[w]))
    L += [show("Escalation", "escalation", e["escalation"]), "- Decision: %s (by %s)" % (e["ruling"]["decision"], e["ruling"]["by"]), show("Reason", "ruling/reason", e["ruling"]["reason"]), show("Outcome", "outcome", e["outcome"]), show("Still open", "still_open", e["still_open"]), show("What would change it", "would_change_it", e["would_change_it"])]
    rest = []
    for i, x in enumerate(e.get("end_review_items") or []):
        f = "end_review_items/%d/words" % i; L.append(show("Sent to the end review, %s" % x["item"], f, x["words"]))
        if f in C:
            R_ = ITEMS[x["item"]]; assert k in json.dumps(R_), (k, x["item"]); r = {a_: ([{q: w for q, w in z.items() if q != "source"} for z in b_] if a_ == "reader_words" else b_) for a_, b_ in R_.items() if a_ not in ("what", "id", "book", "routed_by", "set_right_in_the_entry_by")}; rest.append("- C%d, the routed line it comes from, without its words: %s" % (n[0], json.dumps(r, ensure_ascii=False)))
    L += ["", "**The story.** " + show("s", "story", e["story"]).split(" ", 2)[2].replace("s [", "[", 1) if "story" in C else "**The story.** " + e["story"]]
    if k == "M8-Acts-121":
        rest.append("- The sentence in the reason that no reader wrote, “The edge 22:5/22:6, which this reason calls undisputed, is one the judge had cut though neither blind reader drew it on its own.”, rests on the first marks: " + " ".join(l for l in marks.splitlines() if "22:5/22:6" in l) + " and on the judge's own record: " + " ".join(json.dumps(p, ensure_ascii=False) for p in e["positions"] if "judge" in p["who"].lower() or "ruling" in p["who"].lower()))
    miss = set(C) - used; assert not miss, (k, sorted(miss)); return "\n".join(L + ["", "What changed here (%d):" % n[0], *under] + (["", "What the words no reader wrote rest on:", *rest] if rest else []) + [""]), n[0]
B = {k: one(k) for k in sorted(ch)}; R = a.readers.split(","); size = {k: len(v[0]) for k, v in B.items()}; total = sum(size.values()); O.mkdir(parents=True, exist_ok=True)
parts = [[] for _ in range(len(R) * a.files)]; run = 0
for k in B: parts[min(int(run / total * len(parts)), len(parts) - 1)].append(k); run += size[k]
for r, name in enumerate(R):
    todo = {"schema": "m8_acts_prose_todo.v1", "reader": name, "disputes_sha256": P["after_sha256"], "before_sha256": P["before_sha256"], "prose_set_sha256": sha(a.prose), "rows_sha256": D["rows_sha256"], "files": {}, "parts": [], "characters": 0}
    for n, ids in enumerate(parts[r * a.files:(r + 1) * a.files], 1):
        f = "%s_P%d.md" % (name, n); t = "# Acts, the corrected record: %s, file %d of %d (%d passages)\n\n" % (name, n, a.files, len(ids)) + "\n".join(B[k][0] for k in ids); (O / f).write_text(t, encoding="utf-8", newline="\n")
        todo["files"][f] = sha(O / f); todo["parts"].append({"part": n, "file": f, "answer": "A%d.json" % n, "ids": ids, "changed": {k: B[k][1] for k in ids}}); todo["characters"] += len(t)
    (O / ("todo_%s.json" % name)).write_text(json.dumps(todo, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(name, "passages", sum(len(p["ids"]) for p in todo["parts"]), "changed texts", sum(sum(p["changed"].values()) for p in todo["parts"]), "characters", todo["characters"], [len((O / p["file"]).read_text(encoding="utf-8")) for p in todo["parts"]])
print("mechanical fields left to the script check:", mech, "passages with nothing else:", only_mech, "skipped:", sorted(skip))
