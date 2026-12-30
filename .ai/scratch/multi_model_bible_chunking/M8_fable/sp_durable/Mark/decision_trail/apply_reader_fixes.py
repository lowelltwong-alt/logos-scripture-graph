"""Correct the record of decisions after its two readers, and to the coordinating session's rule on open doubts: every change names its finding or that rule, and replaces words that stand once.
"REMOVE id list/n" takes one item out of a list; "ELSEWHERE id" + "WHY: what was done" is a finding answered in another file.
usage: apply_reader_fixes.py AS_READ.json REPORT.json=ANSWERS.txt ... [page=PAGE.txt] [rule=DOUBTS.txt] OUT_DISPUTES.json OUT_CHANGES.json
ANSWERS.txt: "FOLLOW id ..." takes the reader's own words; "AMEND id" + "N: words" + "WHY: reason" takes other words for the same finding; "NOT id" + "WHY: reason" changes nothing.
"PLACE id field" + "AFTER: sentence" + "WHY: reason" is for a finding about the reasons, which stand in a final row: the reader's own words are added to the entry after that sentence, and nothing of ours is taken out."""
import json, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
read, pairs, out, chg = sys.argv[1], [x.split("=") for x in sys.argv[2:-2] if not x.startswith(("page=", "rule="))], sys.argv[-2], sys.argv[-1]; page = next((x[5:] for x in sys.argv[2:-2] if x.startswith("page=")), None); rule = next((x[5:] for x in sys.argv[2:-2] if x.startswith("rule=")), None)
D = json.loads(Path(read).read_text(encoding="utf-8")); E = {e["decision_id"]: e for e in D["entries"]}; bad, C = [], {"changed": [], "not_followed": [], "other": [], "answers": []}


def put(x, path, old, new):
    k = path.split("/"); 
    for p in k[:-1]: x = x[int(p) if isinstance(x, list) else p]
    q = int(k[-1]) if isinstance(x, list) else k[-1]
    if not isinstance(x[q], str) or x[q].count(old) != 1: return False
    x[q] = x[q].replace(old, new); return True


for rep, ans in pairs:
    F = {f["id"]: f for f in json.loads(Path(rep).read_text(encoding="utf-8"))["findings"]}; A, cur = {}, None
    for l in Path(ans).read_text(encoding="utf-8").splitlines():
        if not l.strip() or l.startswith("#"): continue
        w = l.split()
        if w[0] == "FOLLOW": A.update({i: {"how": "followed"} for i in w[1:]}); cur = None
        elif w[0] in ("REMOVE", "ELSEWHERE"): cur = A[w[1]] = {"how": "followed: taken out" if w[0] == "REMOVE" else "followed elsewhere", "path": w[2] if len(w) > 2 else None}
        elif w[0] in ("AMEND", "NOT"): cur = A[w[1]] = {"how": "followed in other words" if w[0] == "AMEND" else "not followed"}
        elif w[0] == "PLACE": cur = A[w[1]] = {"how": "followed in the entry, the row unchanged", "field": w[2]}
        elif l.startswith("AFTER: ") and cur and "field" in cur: cur["old"] = l[7:]
        elif l.startswith("N: "): cur["new"] = l[3:]
        elif l.startswith("WHY: "): cur["why"] = l[5:]
        else: bad.append("not understood: " + l)
    if set(A) != set(F): bad.append("%s: no answer to %s; no such finding %s" % (rep, sorted(set(F) - set(A)), sorted(set(A) - set(F))))
    for i, a in A.items():
        f = F.get(i)
        if not f: continue
        C["answers"].append({"finding": i, "decision_id": f["decision_id"], "where": f["where"], "answer": a["how"], **({"why": a["why"]} if "why" in a else {})})
        if a["how"] == "not followed":
            C["not_followed"].append({"finding": i, "why": a["why"]}); continue
        if a["how"] == "followed elsewhere":
            C["other"].append({"finding": i, "done": a["why"]}); continue
        if a["how"] == "followed: taken out":
            l, k = a["path"].split("/"); L = E[f["decision_id"]][l]
            if L[int(k)] not in f["text"] and f["text"].rstrip(".") != L[int(k)]: bad.append("%s: %s isn't what it names: %s" % (i, a["path"], L[int(k)])); continue
            del L[int(k)]; C["changed"].append({"where": f["decision_id"] + "/" + l, "finding": i}); continue
        if "field" in a:
            if f["where"] != "reasons" or len(f["fixes"]) != 1 or not put(E[f["decision_id"]], a["field"], a["old"], a["old"] + " " + f["fixes"][0]["new"]): bad.append("%s: not about the reasons, or the sentence doesn't stand once" % i)
            C["changed"].append({"where": f["decision_id"] + "/" + a["field"], "finding": i}); C["answers"][-1]["where"] = a["field"]; continue
        e = E[f["decision_id"]] if f["decision_id"] in E else D
        fx = f["fixes"]
        if a["how"] != "followed" and len(fx) != 1: bad.append("%s has %d replacements, one new text" % (i, len(fx))); continue
        for x in fx:
            if not put(e, f["where"], x["old"], a.get("new", x["new"])): bad.append("%s: the words to replace don't stand once at %s/%s: %s" % (i, f["decision_id"], f["where"], x["old"][:80]))
        C["changed"].append({"where": f["decision_id"] + "/" + f["where"], "finding": i})
if page:     # findings about the record as a whole, which have no number in the reader's own report
    L = Path(page).read_text(encoding="utf-8").splitlines(); T = {}
    for l in L:
        if l.startswith("TOP "): T = {"id": l.split()[1], "where": l.split()[2]}
        elif l[:3] in ("O: ", "N: "): T[l[0]] = l[3:]
        elif l.startswith("FILE "): T = {"id": l.split()[1]}
        elif l.startswith("WHY: ") and "where" not in T: C["other"].append({"finding": T["id"], "done": l[5:]}); C["answers"].append({"finding": T["id"], "decision_id": None, "where": "another file", "answer": "followed elsewhere", "why": l[5:]})
        elif l.startswith("WHY: "):
            if not put(D, T["where"], T["O"], T["N"]): bad.append("%s: the words to replace don't stand once in %s" % (T["id"], T["where"]))
            C["changed"].append({"where": T["where"], "finding": T["id"]}); C["answers"].append({"finding": T["id"], "decision_id": None, "where": T["where"], "answer": "followed", "why": l[5:]})
if rule:     # one rule for doubts, over all entries; the sentence about first marks is made from the readers' own lists, never by hand
    sys.path.insert(0, str(Path(__file__).resolve().parent)); import first_marks as M
    NOTHING, T = "Nothing was left open by the writer or either reader.", {}

    def done(i, u, where, how, why): C["changed"].append({"where": u + "/" + where, "finding": i}); C["answers"].append({"finding": i, "decision_id": u, "where": where, "answer": how, "why": why})
    for l in Path(rule).read_text(encoding="utf-8").splitlines():
        w = l.split()
        if not w or l.startswith("#"): continue
        if w[0] == "HELD":
            u = w[1]; _, text, src = (x.strip() for x in l.split(" | ")); m = M.sentence(u, E[u])
            if not put(E[u], "still_open", NOTHING, text + (" " + m if m else "")): bad.append(u + ": still_open doesn't say Nothing")
            done("RULE-" + u, u, "still_open", "corrected by the rule", "The confidence is below high, so the entry has to say what holds it there. Taken from: " + src)
        elif w[0] == "MARKS":
            for u in w[1:]:
                m = M.sentence(u, E[u])
                if not m or not put(E[u], "still_open", NOTHING, "No question was sent on, and the confidence is high. " + m): bad.append(u + ": no first doubt, or still_open doesn't say Nothing")
                done("RULE-" + u, u, "still_open", "corrected by the rule", "A reader was unsure of an edge at first, so the entry has to say who, and that the section was kept.")
        elif w[0] == "LISTS":
            for u, e in E.items():
                for n, x in enumerate(e["before_after"]["changed"] if isinstance(e["before_after"], dict) else []):
                    if x["field"] == "strong_or_hebrew_tags_used" and {q: x[q] for q in ("before", "after")} != M.numbers(u):
                        e["before_after"]["changed"][n] = {"field": x["field"], **M.numbers(u)}; done("RULE-%s-list" % u, u, "before_after", "corrected by the rule", "Same fault as K2-T6: the entry showed only the word numbers that differ, so neither list was whole.")
        elif w[0] in ("BACK", "ALSO"): T = {"id": w[1] if w[0] == "BACK" else "RULE-%s-%s" % (w[1], w[2]), "u": w[-2], "where": w[-1], "back": w[0] == "BACK"}
        elif w[0] == "SAME":
            if w[1] == "HELD": C["answers"].append({"finding": T["id"], "decision_id": T["u"], "where": T["where"], "answer": "followed", "why": "The reader took this finding back; the rule on open doubts makes the same correction (RULE-%s)." % T["u"]})
            else:
                e = E[T["u"]]; x = next(c for c in e["before_after"]["changed"] if c["field"] == "strong_or_hebrew_tags_used"); r1 = M.numbers(T["u"]); e["before_after"]["changed"][e["before_after"]["changed"].index(x)] = {"field": x["field"], **r1}
                done(T["id"], T["u"], "before_after", "followed", "The reader took this finding back, and it was right: the entry left out the two numbers that stood in both lists after the change, so neither list was whole.")
        elif l[:3] in ("O: ", "N: "):
            T[l[0]] = l[3:]
            if l[0] == "N":
                if not put(E[T["u"]], T["where"], T["O"], T["N"]): bad.append("%s: the words to replace don't stand once in %s/%s" % (T["id"], T["u"], T["where"]))
                done(T["id"], T["u"], T["where"], "followed" if T["back"] else "corrected by the rule", "The reader took this finding back, and it was right." if T["back"] else "Found by the search over all entries.")
        else: bad.append("not understood: " + l)
    left = [u for u, e in E.items() if e["still_open"].startswith("Nothing") and (M.GRADE[u] != "high" or M.sentence(u, e))]
    if left: bad.append("still says nothing is open, against the rule: %s" % left)
if bad: print("REFUSED:"); print("\n".join(bad)); sys.exit(1)
for p, o in ((out, D), (chg, C)): Path(p).write_bytes((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
long = {e["decision_id"]: len(e["story"].split()) for e in D["entries"] if len(e["story"].split()) > 150}; print(len(C["changed"]), "changed,", len(C["not_followed"]), "not followed; stories over 150 words:", long)
