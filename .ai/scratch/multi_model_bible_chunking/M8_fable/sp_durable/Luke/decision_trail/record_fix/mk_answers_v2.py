"""Every finding of the record readers K4 and K5, in their own words, with what was done about it. usage, from SP: mk_answers_v2.py READERS_DIR EDITS.json OLD_DISPUTES NEW_DISPUTES OUT"""
import collections, hashlib, json, re, sys
J = lambda p: json.load(open(p, encoding="utf-8")); sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()  # noqa: E731
RD, ED, OLD, NEW, OUT = sys.argv[1:6]; edits = J(ED); by = collections.defaultdict(list)
for e in edits:
    for q in dict.fromkeys(re.findall(r"K\d-\d\d", e["because"].split("the same kind of gap")[0])): by[q].append(e["n"])
A, B = ({e["decision_id"]: e for e in J(p)["entries"]} for p in (OLD, NEW)); LEFT = "The packet this reader had left it out."
OPEN = {"K4-19", "K4-23"}
NOT = {"K4-16": ("the work log of 2026-12-21 gives that reason: \"The new row 21:34-36 is M8-Luke-149, so no other number moves.\"", "Luke/freeze/CYCLE_STATE.md", LEFT),
       "K4-27": ("the reader took the old wording, quoted in the list of changes, for the note as it now stands. The note says: \"RP prints a comma before it and none after it, and SBLGNT prints no comma on either side of it\", and it names no group", "Luke/close/rows_final.v5.jsonl, M8-Luke-140, device_notes", "The packet had the present note as well.")}
PART = {"K4-05": ("that the slip was searched for in all passages stays: the search is in the work log of 2026-12-21", "Luke/review/sweep_form_words.py"), "K4-08": ("that the judge's own first division had not cut at 21:20 stays: it is in its saved file", "Luke/decision_trail/ruling_21/FIRST.json"),
        "K4-12": ("that the judge was not told who held which case stays: its brief says so", "Luke/review/BRIEF_RULING_e3.md")}
GEN = {"K4-02": "limit", "K4-06": "limit", "K4-10": "limit", "K4-14": "limit", "K4-03": "judge", "K4-07": "judge", "K4-13": "first", "K4-20": "asked", "K5-03": "asked"}
HOW = {"limit": "the limit line of all four passages with an edge the judge ruled on now says that the place had been named to the judge and that the judge is the same model as the Fable reader", "judge": "the script's sentence on why the judge was asked now gives both reasons and both places", "first": "the list now gives what the Fable reader first read in this passage, and says that ours then ran 21:29-21:36", "asked": "the script now finds questions that name a passage in words and not by its number, and the questions a row itself puts to the end review"}
out, n = [], collections.Counter()
def val(e, w):
    for p in w.split("/"): e = e.get(p) if isinstance(e, dict) else e
    return e
for K in ("K4", "K5"):
    for x in J("%s/record_%s/record_check_%s.json" % (RD, K, K))["findings"]:
        q, w = x["id"], x["where"]; r = {"id": q, "reader": K, "decision_id": x["decision_id"], "where": w, "kind": x["kind"], "reader_said": {"text": x["text"], "record": x["record"], "why": x["why"], "fixes": x["fixes"]}}
        if q in NOT: r.update(answer="not_followed", reason=NOT[q][0] + ".", source=NOT[q][1], packet=NOT[q][2]); assert q not in by, q
        elif q in OPEN: r.update(answer="followed", how="the sentence is gone: the owner, Lowell, answered the question at 2026-12-21T19:48:50Z, after this reader had read, and the entry now gives the answer. The question was with Lowell when the reader read, which its papers could not show", source="Luke/fable_end_review/OWNER_ANSWERS.v1.json")
        elif q in GEN: r.update(answer="followed", how="the script that builds the entries was corrected: " + HOW[GEN[q]])
        elif q in by:
            same = all(any(e["n"] in by[q] and e["new"] == f["new"] for e in edits) for f in x["fixes"]); r.update(answer="followed", how="in the reader's own words" if same else "in other words", edits=by[q])
        else: sys.exit("no answer for " + q)
        if q in PART: r.update(followed_in_part=True, what_stays=PART[q][0], source=PART[q][1])
        w = "first_marks_limit" if GEN.get(q) == "limit" else w
        if r["answer"] == "followed": assert val(A[x["decision_id"]], w) != val(B[x["decision_id"]], w), (q, "nothing changed at", w)
        out.append(r); n[(K, r["answer"] + (", in part" if q in PART else ""), x["kind"])] += 1
used = {q for e in edits for q in re.findall(r"K[45]-\d\d", e["because"])}; assert used <= {x["id"] for x in out}, used
P5 = J(RD + "/record_K5/record_check_K5.json"); doc = {"schema": "m8_record_answers.v2", "book": "Luke", "disputes_read_sha256": sha(OLD), "disputes_corrected_sha256": sha(NEW), "answered_by": "claude-opus-5-5, the orchestrating session", "note": "The readers' reports stand unchanged beside this file. K4 and K5 read the second version, with each passage's own notes. The answers to K1, K2 and K3 are in record_answers.v1.json.", "findings": out,
 "on_the_front_page_and_the_list": [{"reader": "K5", "reader_said": P5["page_faults"][0], "answer": "followed", "followed_in_part": True, "how": "the page now says that the 11 are the places shown to the Sonnet reader's sittings on the packets, and names the four more that only its sitting on the joins had been shown (8:26, 9:10, 18:15 and 19:1)", "what_stays": "the counts 113 of 136. The sittings on the packets had not been shown those four places and had drawn all four, so their marks there are independent and are counted"},
  {"reader": "K5", "reader_said": P5["page_faults"][1], "answer": "followed", "how": "the page now names all the grounds"}, {"reader": "K5", "reader_said": P5["missing_from_list"], "answer": "followed", "how": "M8-Luke-124 is on the list and has a full entry: both blind readers sent on a question about 19:47-48 that names 21:37-38 as its partner"}],
 "readers_other_remarks": {"K4": J(RD + "/record_K4/record_check_K4.json").get("others"), "K5": P5.get("others")}, "edits": edits}
open(OUT, "w", encoding="utf-8", newline="\n").write(json.dumps(doc, ensure_ascii=False, indent=1) + "\n"); print(len(out), "findings answered"); [print(k, v) for k, v in sorted(n.items())]
