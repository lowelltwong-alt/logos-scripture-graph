"""Write decision_trail/trail_reader_test.v1.json for Mark: the readers of the disputes record in their two rounds, with their own marks and findings, what was changed after each round, each change tied to the finding that
asked for it, and the find test. It judges nothing and hides nothing: a finding that wasn't followed must stand in NOT_FOLLOWED with a reason, or the script stops.
usage (from SP): gen_reader_test.py CHANGES.json FIND_TEST.json OUT.json --reports K1.json K2.json [--reports2 K3.json K4.json --read2 AS_READ_2.json] [--taken-back WITHDRAWN.json] --read AS_READ.json --final disputes.json
CHANGES.json: {"changed": [{"where": "W5-001/story", "finding": "K1-01"}], "not_followed": [{"finding": "K1-02", "why": "..."}], "other": [{"finding" or "what", "done": "..."}]}"""
import argparse, hashlib, json, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
ap = argparse.ArgumentParser(); [ap.add_argument(x) for x in ("changes", "find", "out")]; ap.add_argument("--reports", nargs="+", required=True); ap.add_argument("--read", required=True); ap.add_argument("--reports2", nargs="*", default=[]); ap.add_argument("--read2"); ap.add_argument("--taken-back"); ap.add_argument("--doubts", nargs="*", default=[]); ap.add_argument("--later"); ap.add_argument("--final", required=True); a = ap.parse_args()
J = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest(); C, FT, F = J(a.changes), J(a.find), J(a.final); bad = []  # noqa: E731
RP = [(p, J(p)) for p in a.reports + a.reports2]; ROUND = {J(p)["reader"]: (1 if p in a.reports else 2) for p in a.reports + a.reports2}; FI = {f["id"]: (d["reader"], f) for _, d in RP for f in d["findings"]}
for _, d in RP:     # what a reader says about the record as a whole has no number in its report; it gets one here, with its own words
    FI.update({"%s-P%d" % (d["reader"], n): (d["reader"], {"decision_id": None, "where": "the page", "kind": "false", "why": x["why"], "text": x["text"]}) for n, x in enumerate(d.get("page_faults") or [], 1)})
    FI.update({"%s-O%d" % (d["reader"], x["n"]): (d["reader"], {"decision_id": None, "where": "Q_others.md, correction %d" % x["n"], "kind": "false", "why": x["why"]}) for x in d.get("others") or [] if x["verdict"] != "true"})
    FI.update({"%s-W%d" % (d["reader"], x["n"]): (d["reader"], {"decision_id": None, "where": "greek_disagreements, word %d" % x["n"], "kind": x["verdict"], "why": x["why"]}) for x in d.get("words") or [] if x["verdict"] != "true"})

if a.taken_back:     # findings K2 wrote down and then took back: the coordinating session had every one of them followed
    for n, x in enumerate(J(a.taken_back), 1): FI["K2-T%d" % n] = ("K2", {**{q: x[q] for q in ("decision_id", "where", "why", "text")}, "kind": x["kind"], "taken_back": "K2 wrote this finding down and took it back before it finished. It isn't in its report; its words are kept in %s." % Path(a.taken_back).as_posix()})
for x in C.get("answers", []):     # the coordinating session's one rule for open doubts, and faults of the same kind found by search
    if x["finding"].startswith("RULE-"): FI[x["finding"]] = ("the closing gate for moved boundaries (G8)" if x["finding"].endswith("-spans") else "our own search of all 97 entries after K3-12 and K3-18, approved by the coordinating session" if "-low" in x["finding"] else "our own correction after K4-14, approved by the coordinating session" if x["finding"].endswith("-open") else "the coordinating session's ruling R82", {"decision_id": x["decision_id"], "where": x["where"], "kind": "missing", "why": x["why"]})


def leaves(x, p=""):
    if isinstance(x, dict): return {k2: v2 for k, v in x.items() for k2, v2 in leaves(v, (p + "/" if p else "") + str(k)).items()}
    if isinstance(x, list): return {k2: v2 for i, v in enumerate(x) for k2, v2 in leaves(v, (p + "/" if p else "") + str(i)).items()}
    return {p: x}


O, N = ({e["decision_id"]: leaves({k: v for k, v in e.items() if k != "decision_id"}) for e in J(p)["entries"]} for p in (a.read, a.final)); diff = {k + "/" + f for k in O.keys() | N.keys() for f in O.get(k, {}).keys() | N.get(k, {}).keys() if O.get(k, {}).get(f) != N.get(k, {}).get(f)}
diff |= {k for k in (lambda x, y: {q for q in x.keys() | y.keys() if x.get(q) != y.get(q)})(*(leaves({k: v for k, v in J(p).items() if k != "entries"}) for p in (a.read, a.final)))}
cov = set()
for c in C["changed"]:
    hit = {k for k in diff if k == c["where"] or k.startswith(c["where"] + "/")}; cov |= hit
    if not hit: bad.append("%s is listed as changed and isn't" % c["where"])
    if c["finding"] not in FI: bad.append("%s names no finding: %s" % (c["where"], c["finding"]))
    elif FI[c["finding"]][1]["decision_id"] and FI[c["finding"]][1]["decision_id"] != c["where"].split("/")[0]: bad.append("%s was not found about that decision: %s" % (c["finding"], c["where"]))
if diff - cov: bad.append("changed and not listed: %s" % sorted(diff - cov)[:8])
done = {c["finding"] for c in C["changed"]} | {c["finding"] for c in C["not_followed"]} | {c.get("finding") for c in C.get("other", [])}
if set(FI) - done: bad.append("findings with no answer: %s" % sorted(set(FI) - done))
if bad: print("REFUSED:"); print("\n".join(bad)); sys.exit(1)
ANS_ = lambda k: {q: v for a_ in C.get("answers", []) if a_["finding"] == k for q, v in (("answer", a_["answer"]), ("our_reason", a_.get("why"))) if v}  # noqa: E731
W, V = ("false", "thin", "real"), ("false", "incomplete", "true"); ANS = {x["finding"]: x for x in C.get("answers", [])}; G = {}
for _, d in RP:     # the lowest mark any reader gave counts, for the reason, the entry and the story each; every reader's own marks stand beside it
    M = {x["decision_id"]: x for x in d["records"]}
    for g in d["grades"]:
        k, m = g["decision_id"], M.get(g["decision_id"], {}); x = G.setdefault(k, {"decision_id": k, "marks": [], "answered": []}); hers = [f["id"] for f in d["findings"] if f["decision_id"] == k]
        x["marks"].append({"reader": d["reader"], "round": ROUND[d["reader"]], "grade": g["grade"], "entry": m.get("entry", "not asked"), "story": m.get("story", "not asked"), "why": g["why"], **({"findings": hers} if hers else {})})
        for i in hers:
            if i not in ANS: bad.append("%s: %s has no answer" % (k, i)); continue
            x["answered"].append({"finding": i, "answer": ANS[i]["answer"], **({"why": ANS[i]["why"]} if "why" in ANS[i] else {})})
        if (m.get("entry") in V[:2] or m.get("story") in V[:2] or g["grade"] != "real") and not hers: bad.append("%s: %s marked it down and names no finding" % (k, d["reader"]))
def better(k, x):
    """A later reader's better mark doesn't erase the earlier one: both stay, with the corrections that were made between them."""
    o = []
    for q, order in (("grade", W), ("entry", V), ("story", V)):
        a_, b_ = ([m for m in x["marks"] if m["round"] == n and m[q] in order] for n in (1, 2))
        if a_ and b_ and order.index(b_[0][q]) > order.index(a_[0][q]): o.append({"mark": q, "first": "%s: %s" % (a_[0]["reader"], a_[0][q]), "later": "%s: %s" % (b_[0]["reader"], b_[0][q]), "corrected_between": sorted({c["finding"] for c in C["changed"] if c["where"].split("/")[0] == k and not c["finding"].startswith(("K3", "K4")) and (q == "story") == (c["where"].split("/")[1] == "story")})})
    if any(not y["corrected_between"] for y in o): bad.append("%s: a later reader marked it better and no correction stands between: %s" % (k, o))
    return {"marked_better_after_correction": o} if o else {}


grades = []
for k, x in G.items():
    low = lambda q, order: min((m[q] for m in x["marks"] if m[q] in order), key=order.index, default="not asked")  # noqa: E731
    worst = min(x["marks"], key=lambda m: W.index(m["grade"])); grades.append({"decision_id": k, "grade": low("grade", W), **{q: low(q, V) for q in ("entry", "story") if low(q, V) != "not asked"}, "why": worst["why"], "marks": x["marks"], **better(k, x), **({"answered": x["answered"]} if x["answered"] else {})})
if bad: print("REFUSED:"); print("\n".join(bad)); sys.exit(1)
LIMITS = ["The packets of K1 and K2 said at every verse that the World English Bible doesn't print it. That was our fault, not true, and both graded from the two Greek texts. No entry or story named the World English Bible; what our reasons say about its paragraphs was checked by script. K3 and K4 had its text.",
          "The rule for open doubts was not the same for the first two readers: K2 at first wrote seven findings by a stricter rule and took them back. The coordinating session then set one rule, and it was applied to all 97 entries. All seven were followed.",
          "Three of K4's findings call something false that is true in the record: K4-05, K4-11 and K4-17. The fault was in the packet K4 was given. Line 97 of mk_record_packet.py gave every field whose name begins with \"strong\" the label for the Greek word numbers, so the strongest rejected alternative got it too. The marks stay as K4 gave them, and the script is corrected.",
          "44 findings of K3 and K4 say that something true could also be said, and none of them calls a statement false. They were not followed here; they go to the end review as one question. Most ask that a story repeat what its entry leaves open: 72 of the 97 stories did not when K3 and K4 read them, and 70 still do not.",
          "K4 was asked once more about the one reason it had called thin, at 14:12-16 (W10-004), after the entry was corrected with two sentences of its own. It now calls the reason real. That settles the check, but it isn't an independent grade, and K4 says so itself. It also says that the clause about where the preparing verb and the Passover word stop is only weak support. Both points go to the end review (fable_end_review/open_questions.v1.md, G).",
          "All four readers graded with the same model, claude-sonnet-5-5. Their agreement counts for less than four independent voices."]
T = {"schema": "m8_trail_reader_test.v1", "book": "Mark", "rows_sha256": F["rows_sha256"], "disputes_sha256": sha(a.read), "read_version": {"path": Path(a.read).as_posix(), "sha256": sha(a.read), "note": "The record as K1 and K2 read it: both reports name this digest. K3 and K4 read the corrected record, %s, and each of the four readers names its own version below. changed_since_read covers everything from this version to the final one, in both rounds." % (Path(a.read2).as_posix() if a.read2 else "none")},
     "readers": [{"run": d["attempt_id"] + "#e1", "reader": d["reader"], "round": ROUND[d["reader"]], "model_ordered": d["reviewer_model"], "record": Path(p).as_posix(), "record_sha256": sha(p), "read_disputes": Path(a.read if ROUND[d["reader"]] == 1 else a.read2).as_posix(), "read_disputes_sha256": sha(a.read if ROUND[d["reader"]] == 1 else a.read2), "own_verdict": d["verdict"], "counts": d["counts"]} for p, d in RP],
     "readers_note": "Four fresh Sonnet readers in two rounds. K1 and K2 read the earlier version of all 97 entries, each its own part; both gave it the verdict fail. It was corrected after their findings and after the coordinating session's rule on open doubts. K3 and K4 read the corrected version of the %d entries that had changed, each its own part, whole, with the old wording, the finding and the new wording, and with sources the first two lacked. The other %d were not changed and not read again; decision_trail/versions_read.py shows that they are the same byte for byte in both versions. Where two readers marked a passage, the lowest mark counts here, both marks stay, and marked_better_after_correction names the corrections between them. Each reader saved its grade of the reasons before it opened the records." % (len({g["decision_id"] for _, d in RP if ROUND[d["reader"]] == 2 for g in d["grades"]}), len(F["entries"]) - len({g["decision_id"] for _, d in RP if ROUND[d["reader"]] == 2 for g in d["grades"]})),
     "limits": LIMITS, "readers_own_doubts": [{"reader": x.split("=")[0], "in_its_own_words": json.loads(Path(x.split("=")[1]).read_text(encoding="utf-8"))} for x in a.doubts], **({"later_answers": json.loads(Path(a.later).read_text(encoding="utf-8"))} if a.later else {}),
     "grades": grades, "findings": [{"id": k, "reader": r, **({"decision_id": f["decision_id"]} if f["decision_id"] else {}), "where": f["where"], "kind": f["kind"], "why": f["why"], **({"taken_back": f["taken_back"]} if "taken_back" in f else {}), **ANS_(k)} for k, (r, f) in FI.items()], "changed_since_read": C["changed"], "not_followed": [{"decision_id": FI[x["finding"]][1]["decision_id"], "finding": x["finding"], "why_not": x["why"]} for x in C["not_followed"]], "answered_elsewhere": C.get("other", []),
     "final_disputes_sha256": sha(a.final), "find_test": {**FT["for_the_test"]}}
Path(a.out).write_bytes((json.dumps(T, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print(json.dumps({"grades": len(grades), "findings": len(FI), "changed": len(C["changed"]), "not followed": len(C["not_followed"]), "sha256": sha(a.out)}))
