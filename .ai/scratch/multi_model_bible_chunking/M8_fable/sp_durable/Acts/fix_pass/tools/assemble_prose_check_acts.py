"""Check one prose reader's answer files (A1.json ...) against its packet and write its report. The reader never writes the report by hand.
usage: assemble_prose_check_acts.py --todo todo_V1.json --packet DIR --dir OUT --attempt ID --out OUT/prose_check_V1.json [--so-far]"""
import argparse, hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
ap = argparse.ArgumentParser(); [ap.add_argument("--" + x, required=True) for x in ("todo", "packet", "dir", "attempt", "out")]; ap.add_argument("--so-far", action="store_true"); a = ap.parse_args()
MODEL = "claude-sonnet-5-6"; sq = lambda s: re.sub(r"\s+", " ", str(s)).strip(); T = json.loads(Path(a.todo).read_text(encoding="utf-8")); P, O = Path(a.packet), Path(a.dir); bad, left, F, READ, ansh = [], [], {}, [], {}
WHERE = ("listed_because", "escalation", "ruling/reason", "outcome", "still_open", "would_change_it", "story", "about", "positions", "end_review_items"); KIND = ("false", "missing", "repeat", "unclear")
LABEL = {"listed_because": "- Listed because", "escalation": "- Escalation", "ruling/reason": "- Reason", "outcome": "- Outcome", "still_open": "- Still open", "would_change_it": "- What would change it", "story": "**The story.**", "about": "- About", "positions": "- Position of", "end_review_items": "- Sent to the end review"}
txt = {}
for f, h in T["files"].items():
    b = (P / f).read_bytes(); txt[f] = b.decode("utf-8")
    if hashlib.sha256(b).hexdigest() != h: bad.append("%s is not at its packet digest" % f)
def lines(t, k, where):     # the passage's own lines of one kind, without the marks
    m = re.search(r"(?ms)^## %s, .*?(?=^What changed here )" % re.escape(k), t); return [sq(re.sub(r"^.*?(?:\[C\d+\])?: |^\*\*The story\.\*\* (?:\[C\d+\]: )?", "", l, count=1).replace("<<", "").replace(">>", "")) for l in m.group(0).splitlines() if l.startswith(LABEL[where])] if m else []
said = lambda s, n: isinstance(s, str) and len(s.split()) >= n
for p in T["parts"]:
    n = p["answer"]; q = O / n
    if a.so_far and not q.is_file(): left.append(n); continue
    if not q.is_file(): bad.append("%s is missing" % n); continue
    b = q.read_bytes(); ansh[n] = hashlib.sha256(b).hexdigest()
    try: d = json.loads(b.decode("utf-8"))
    except ValueError as e: bad.append("%s is not JSON: %s" % (n, e)); continue
    if d.get("reviewer_model") != MODEL: bad.append("%s: reviewer_model must be %s" % (n, MODEL))
    if [x.get("decision_id") for x in d.get("read") or []] != p["ids"]: bad.append("%s: read must hold one line for each passage of the file, in its order" % n)
    for x in d.get("findings") or []:
        i, k = str(x.get("id")), x.get("decision_id"); at = "%s %s" % (n, i)
        if i in F or not re.fullmatch(re.escape(T["reader"]) + r"-\d+", i): bad.append("%s: the id must be %s- and a number used once" % (at, T["reader"]))
        F[i] = x
        if k not in p["ids"]: bad.append("%s: %s is not a passage of this file" % (at, k)); continue
        if x.get("where") not in WHERE or x.get("kind") not in KIND: bad.append("%s: where or kind is not one of the allowed words" % at); continue
        L = lines(txt[p["file"]], k, x["where"])
        if not said(x.get("why"), 5) or not said(x.get("record"), 2): bad.append("%s: why and record need words" % at)
        if x["kind"] != "missing" and not any(sq(x.get("text")) and sq(x.get("text")) in l for l in L): bad.append("%s: its text does not stand word for word in the %s of %s" % (at, x["where"], k))
        if not x.get("fixes"): bad.append("%s: no fixes" % at)
        for y in x.get("fixes") or []:
            if "old" not in y or "new" not in y or not (sq(y["old"]) or sq(y["new"])): bad.append("%s: a fix needs old and new (one of them may be empty, not both)" % at); continue
            if "<<" in y["new"] + y["old"] or ">>" in y["new"] + y["old"]: bad.append("%s: leave the marks << and >> out of old and new" % at)
            c = sum(l.count(sq(y["old"])) for l in L) if sq(y["old"]) else 1
            if c != 1: bad.append("%s: old stands %d times in the %s of %s, and must stand once: %s" % (at, c, x["where"], k, sq(y["old"])[:80]))
    for x in d.get("read") or []:
        k = x.get("decision_id"); mine = sorted(i for i, y in F.items() if y.get("decision_id") == k)
        if x.get("changed_texts_read") != p["changed"].get(k): bad.append("%s %s: changed_texts_read must be the number the packet gives (%s)" % (n, k, p["changed"].get(k)))
        if sorted(x.get("findings") or []) != mine: bad.append("%s %s: its findings are %s, the file holds %s" % (n, k, x.get("findings"), mine))
        if not said(x.get("note"), 4): bad.append("%s %s: note needs a few words on what you compared" % (n, k))
        READ.append(x)
if bad: print("REFUSED: %d" % len(bad)); print("\n".join(bad[:40])); sys.exit(1)
if a.so_far: print("SO FAR: no fault in what is saved; nothing was written. Still to come: %s" % (", ".join(left) or "nothing: run it once more without --so-far")); sys.exit(0)
d = {"schema": "m8_acts_prose_check.v1", "book": "Acts", "reader": T["reader"], "attempt_id": a.attempt, "reviewer_model": MODEL, "rows_sha256": T["rows_sha256"], "disputes_sha256": T["disputes_sha256"], "before_sha256": T["before_sha256"], "prose_set_sha256": T["prose_set_sha256"],
     "counts": {"passages": len(READ), "changed_texts": sum(x["changed_texts_read"] for x in READ), "findings": len(F)}, "read": READ, "findings": list(F.values()), "answers_sha256": ansh, "assembled_by": "Acts/fix_pass/tools/assemble_prose_check_acts.py"}
b = (json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8"); Path(a.out).write_bytes(b); print(json.dumps({"status": "WRITTEN", "sha256": hashlib.sha256(b).hexdigest(), **d["counts"], "passages_with_findings": sorted({x["decision_id"] for x in F.values()})}))
