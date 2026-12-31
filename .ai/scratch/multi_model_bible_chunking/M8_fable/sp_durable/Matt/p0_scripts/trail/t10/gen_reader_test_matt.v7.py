"""Write decision_trail/trail_reader_test.v1.json for Matthew: the 32 readers of the decision record in force and the 5 earlier ones, with their own grades, marks and findings;
every value that differs between the record that most of them read (8d5d8b89d923) and the final record, each at its full path with the reader finding, the script rule, the change of a
row or the end-review item behind it; the later answers; and the find test. It judges nothing: a reader's fault without an answer on file, or a changed value without a cause, stops it.
usage (from SP): gen_reader_test_matt.py OUT.json [--find-test FT.json]   (OUT is create-only)"""
import collections, hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "campaign/decision_index")
import check_minimum_trail as C  # noqa: E402   the check's own way of comparing two versions value by value
B, T, E = "Matt/", "Matt/decision_trail/", "Matt/fable_end_review/"
J = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
bad = []
READ, FINAL, V15 = T + "readers/disputes_read_by_K6-K11_K50-K69.json", B + "disputes.json", B + "disputes.read_by_K71_K72_K73.f8d3505a146f.json"
VERS = {"K1-K4": T + "readers/disputes_read_by_K1-K4.json", "K5": T + "readers/disputes_read_by_K5.json", "main": READ, "K70": T + "readers/disputes_read_by_K70.json", "v15": V15, "v16": T + "readers/disputes_read_by_K74_K75.json", "final": FINAL}
ROWS_READ, ROWS = B + "review/r1/rows_fixed.b6.jsonl", B + "review/r1/rows_fixed.b10.jsonl"
FORCE = [6, 7, 8, 9, 10, 11, *range(50, 76)]; EARLY = [1, 2, 3, 4, 5]
ver = lambda n: "K1-K4" if n < 5 else "K5" if n == 5 else "K70" if n == 70 else "v15" if n in (71, 72, 73) else "v16" if n in (74, 75) else "main"  # noqa: E731
WORDS = {"K1-K4": "an earlier version, read before the stories were written a third time", "K5": "an earlier version, read after the first round of answers", "main": "the version this test compares with",
         "K70": "the version after the script rules P1 to P19, with the three passages whose dispute entries were new", "v15": "the version after rows batches 7 and 8", "v16": "the version before one verse number of M8-Matt-093 was corrected (rows batch 9)", "final": "the final record"}
rec = lambda n: T + "readers/K%d/record_check_K%d.json" % (n, n)  # noqa: E731
REP = {n: J(rec(n)) for n in FORCE + EARLY}
SHA = {k: sha(p) for k, p in VERS.items()}
U = lambda s: "M8-Matt-" + str(s)[-3:]  # noqa: E731
rows = [json.loads(x) for x in Path(ROWS).read_text(encoding="utf-8").splitlines() if x.strip()]; rows_read = [json.loads(x) for x in Path(ROWS_READ).read_text(encoding="utf-8").splitlines() if x.strip()]


def SHOWN(n):
    m = J(T + "readers/K%d/measure_viewer_K%d.json" % (n, n)); return m["shown"], m["lines"]


def reader(n):
    d = REP[n]; mf = T + "readers/K%d/measure_%s_K%d.json" % (n, "viewer" if n < 6 else "lean", n); m = J(mf); g = [x["grade"] for x in d["decisions"]]
    if n in FORCE and (not m.get("accepted") or m.get("least_share") is None or m["least_share"] < 0.99): bad.append("K%d: its reading was not measured whole" % n)
    if d["disputes_sha256"].split()[0] != SHA[ver(n)]: bad.append("K%d: its report names %s, not %s" % (n, d["disputes_sha256"][:12], SHA[ver(n)][:12]))
    f = [x for d2 in d["decisions"] for q in ("entry_faults", "story_faults") for x in d2.get(q) or []]
    return {"run": "matt_trailread_K%d_a1#e1" % n, "reader": "K%d" % n, "model_ordered": d["reviewer_model"], "record": rec(n), "record_sha256": sha(rec(n)), "read_disputes": VERS[ver(n)],
            "read_disputes_sha256": SHA[ver(n)], "version_read": WORDS[ver(n)], "own_verdict": d["verdict"],
            "counts": {"decisions": len(g), "real": g.count("real"), "thin": g.count("thin"), "false": g.count("false"), "findings": len(f) + len(d.get("row_statements_false") or []) + len(d.get("front_faults") or [])},
            "passages_graded": sorted(x["decision_id"] for x in d["decisions"]), "measured_reading": {"least_share_of_what_it_was_given_shown": m["least_share"], "file": mf}}


# 1. every finding of the readers in force, with the answer on file ------------------------------------------------------------------------------------------------------------
MD = J(T + "readers/mark_dispositions.v2.json"); MARK = {}
for m in MD["marks"]: m["decision"] = U(m["decision"]) if m["decision"] else None      # the file gives a passage by its number alone
for m in MD["marks"]: MARK.setdefault((m["lane"], m["decision"], m["kind"]), []).append(m)
FIND, AT, KEY = [], {}, {}      # AT: (reader, decision, part) -> ids; KEY: id -> what changed_since_read calls it
RAISED = lambda s: {"answer": "followed", "how": s}  # noqa: E731
LATE = {"K70-034-S1": RAISED("The story names the front edge and its rival (6:23/6:24): correction K70-034-C1 and, after K72 said it again, K72-F1."), "K70-034-S2": RAISED("The story tells the confirm reader's doubt at 6:33 (correction K70-034-C1)."),
        "K70-034-S3": RAISED("The open points name the questions the readers sent on (K70-034-C1, and K72-F2)."), "K71-F1": RAISED("The story gives the rival's best case, in K72's words for the same fault (K72-F4)."),
        "K71-F2": RAISED("The story gives the other side's case, in K72's words for the same fault (K72-F6)."), "K71-F3": RAISED("The field now says what is really lacking at 12:31, in this reader's words."),
        "K72-F7": RAISED("The change item now names the reader that asked for it, here and in the nine other entries with the same fault (script rule P20)."), "K72-F9": RAISED("Answered by the words of K71-F3, the same fault in the same field."),
        "K73-F5": RAISED("Applied in this reader's words, with one word of ours: 'two other passages' where it wrote 'two later passages', because one of the two comes earlier.")}
LATE.update({k: RAISED("Applied in the reader's own words (corrections.v16.json).") for k in ("K72-F1", "K72-F2", "K72-F3", "K72-F4", "K72-F5", "K72-F6", "K72-F8", "K73-F1", "K73-F2", "K73-F3", "K73-F4", "K73-F6")})
LATE.update({k: {"answer": "not_followed", "how": "True, and left as it is: the last reader read this entry in its present form, and a change would leave it unread. The point is in fable_end_review/open_questions.v1.md."} for k in ("K74-F1", "K74-F2")})


def answer(k, u, kind, n, fid):
    if fid in LATE: return LATE[fid]
    ms = MARK.get((k, u, kind)) or []
    fs = [(m, f) for m in ms for f in m["findings"]]
    if n >= len(fs): bad.append("%s %s %s: finding %d has no answer on file (%d there)" % (k, u, kind, n + 1, len(fs))); return {}
    m, f = fs[n]
    if not f.get("settled"): bad.append("%s: not settled" % fid)
    how = ("The story was corrected: %s." % ", ".join(f["v13"])) if f.get("v13") else ("Answered by the rebuilt record: %s." % f["disposition"]) if f.get("disposition") not in (None, "OPEN") else \
          ("Answered by the rebuilt record: %s." % "; ".join(sorted({t["meaning"] for t in f["open_tests"]}))) if f.get("open_tests") else m["status"]
    return {"answer": "followed", "how": how, "quoted_text_now": f.get("state"), **({"settled_by": f["settled_by"]} if f.get("settled_by") else {}), **({"end_review": m["end_review"]} if m.get("end_review") else {}),
            "answered_in": "decision_trail/readers/mark_dispositions.v2.json, mark %s" % m["n"]}


for n in FORCE:
    k = "K%d" % n
    for d in REP[n]["decisions"]:
        u = d["decision_id"]
        for q in ("entry", "story"):
            for i, f in enumerate(d.get(q + "_faults") or []):
                fid = f.get("id") or "%s-%s-%s%d" % (k, u[-3:], q[0].upper(), i + 1); a = answer(k, u, q, i, fid)
                x = {"id": fid, "reader": k, "decision_id": u, "where": f.get("where") or q, "kind": f["kind"], "text": f.get("text"), "why": f["why"], **a}
                if f["kind"] == "false" and not f.get("id"): x["finding"] = f["why"]      # the check looks a false mark's answer up by the reader's own words, because these readers gave no ids
                FIND.append(x); AT.setdefault((k, u, q), []).append(fid); KEY[fid] = x.get("finding") or fid
        if d["grade"] != "real":
            fid = "%s-%s-G" % (k, u[-3:]); ms = MARK.get((k, u, "grade")) or MARK.get((k, u, "decision")) or [m for m in MD["marks"] if m["lane"] == k and m["decision"] == u and m["mark"] == "thin"]
            if not ms: bad.append(fid + ": the thin grade has no answer on file")
            FIND.append({"id": fid, "reader": k, "decision_id": u, "where": "ruling/reason", "kind": d["grade"], "why": d["grade_why"], "answer": "the story was corrected; the reader was asked once more (later_answers)",
                         "end_review": sorted({e for m in ms for e in m.get("end_review") or []})}); AT.setdefault((k, u, "grade"), []).append(fid); KEY[fid] = fid
    for i, f in enumerate(REP[n].get("row_statements_false") or []):
        u = f.get("decision_id") or next(iter(re.findall(r"M8-Matt-\d{3}", str(f.get("record")))), None); fid = "%s-R%d" % (k, i + 1)
        if u == "M8-Matt-073" and n in (71, 72): a = {"answer": "sent to the end review", "how": "The row's sentence stays; RECORD-05 asks the end review about it.", "answered_in": "fable_end_review/routed_items.addendum_8.jsonl"}
        else:
            ms = [m for m in MD["marks"] if m["lane"] == k and m["kind"] == "row_statements_false"]; fs = [(m, g) for m in ms if m["decision"] == u for g in m["findings"]] or [(m, g) for m in ms for g in m["findings"]][i:i + 1]
            if not fs: bad.append("%s has no answer on file" % fid); continue
            a = {"answer": "followed", "how": "The row was corrected: change list item %s." % ", ".join(map(str, fs[0][1]["fix_items"])), "end_review": fs[0][0].get("end_review") or [], "answered_in": "decision_trail/readers/mark_dispositions.v2.json, mark %s" % fs[0][0]["n"]}
        FIND.append({"id": fid, "reader": k, "decision_id": u, "where": "the row: %s" % (f.get("field") or f.get("record")), "kind": "false", "text": f.get("text"), "why": f["why"], **a})
    for i, f in enumerate(REP[n].get("front_faults") or []):
        m = next((m for m in MD["marks"] if m["lane"] == k and m["kind"] == "front_faults"), None); fid = "%s-P%d" % (k, i + 1)
        if not m or not all(x.get("settled") for x in m["findings"]): bad.append(fid + " has no answer on file"); continue
        FIND.append({"id": fid, "reader": k, "where": "the record as a whole", "kind": f["kind"], "text": f.get("text"), "why": f["why"], "answer": "followed", "how": m["status"], "end_review": m.get("end_review") or [], "answered_in": "decision_trail/readers/mark_dispositions.v2.json, mark %s" % m["n"]})
FID = {f["id"]: f for f in FIND}

# 2. what changed since the read, each value with its cause ---------------------------------------------------------------------------------------------------------------------
old, new = J(READ), J(FINAL); ENTRIES = {e["decision_id"] for e in new["entries"]}; (VO, t1), (VN, t2) = C.leaves(old), C.leaves(new)
ALL = {k for k in VO.keys() | VN.keys() if k not in VO or k not in VN or VO[k] != VN[k] or type(VO[k]) is not type(VN[k])}
STAGE = {v["path"]: v["stages"] for v in J(T + "checks/r205p/stages.v2.json")["values"]}; SORT = {v["path"]: v for v in J("Matt/p0_scripts/trail/papers/sort270.v1.json")["values"]}
PROOF = "decision_trail/checks/r205a/r205a_proof.v1.json"
NOTREADER = "not a reader: script rule %s, allowed by the coordinating session (R205)"
RULE = {  # stage -> (id, name in the reader field, what it does, the reader findings that raised it, maker)
    "P1-P6": ("P1-P6", "P1-P6", "The writer's position gives its whole rival and reason (it was cut after two or three sentences); the confirm readers' doubts and the marks they made before they saw our rows join their positions; where a break had been shown to a confirm reader beforehand, its position says so; every end-review file is listed; and where the fix pass changed the writer's words, the change list items are named.", "K6, K7, K8, K9, K10, K11, K50 to K58, K64 and K65, on positions and escalations left short", "mk_gen_disputes_vk14.py"),
    "P7 P8": ("P7-P8", "P7 P8", "An item settled in the fix pass is listed only for its own passages, and a neighbour's item only where it names the next passage's first verse on its own.", "K52 on 072, K56 on 108 and 109, K62 on 160 and 162, K64 on 178", "mk_vk14b.py"),
    "P7 narrowed": ("P7b", "P7", "P7 holds only for items settled in the fix pass; an item the judge settled stays listed for the passages its words name.", "our own check of P7", "mk_vk14c.py"),
    "P9": ("P9", "P9", "Each reader's question carries its id and its words byte for byte, and says so where it is filed under another passage.", "K9, K10, K11, K51, K55 and K69, on 033, 043, 047, 062, 064, 102 and 113", "mk_vk14d.py"),
    "P10": ("P10", "P10", "A confirm reader's note on an edge inside the passage joins its evidence.", "K53 on 086", "mk_vk14e.py"),
    "P11": ("P11", "P11", "A place the judge was asked about just before or after the passage joins the entry.", "K64 on 174", "mk_vk14f.py"),
    "P2 widened": ("P2b", "P2", "A confirm reader's doubt also joins where it stands at the verse just before, or names a verse of the passage.", "K58 and K64, on 128, 177 and 180", "mk_vk14g.py"),
    "P12": ("P12", "P12", "The ruling names the judge as its source only where the row is one of the judge's own passages.", "K52 on 073", "mk_vk14h.py"),
    "P13": ("P13", "P13", "Each blind reader's position after it read the row adds the statements it found wrong.", "K54 on 089, K57 on 120", "mk_vk14i.py"),
    "P14": ("P14", "P14", "The sentences of a blind reader's review of the next or the previous row that name this passage's edge join its position word for word.", "K9 on 031, K57 on 118", "mk_vk14j.py"),
    "P15 (": ("P15", "P15", "The judge's position gives its own first division, made before it saw any argument.", "K58 on 128", "mk_vk14k.py"),
    "P16": ("P16", "P16", "The attachments file adds, one by one, what no rule reaches, each with the reader's finding behind it.", "the findings named in decision_trail/entry_attachments.v1.json", "mk_vk14l.py"),
    "P6 P14b P17": ("P6-P14b-P17", "P6 P14b P17", "The writer's notes join its position and the fact on the row now; the fix pass's later changes to the writer's words are marked; and a neighbour review also counts where it names this passage's own verse at the edge.", "K7 on 011, K11 on 045, K53 on 078 and 082, K69 on 113", "mk_vk14m.py"),
    "P15 P18": ("P15-P18", "P15 P18", "The judge's first division also joins where it was asked about a place beside the passage.", "K58 on 127", "mk_vk14n.py"),
    "P19": ("P19", "P19", "Items on thin reasons and on the WEB's section marks attach only to the passages they name.", "our own count: the text rule had attached them to 71 other entries", "mk_vk14o.py"),
    "V_K13": ("V-K13", "V_K13", "The line that says who wrote the story is given whole.", "K61's finding on the record as a whole (K61-P1)", "gen_disputes.v_k13.py"),
    "CHECK_MODULE": ("CHECK", "CHECK_MODULE", "The reasons a passage counts as hard are recomputed with the campaign's present check (193 hard passages; it was 190).", "the check itself, not a reader", "campaign/decision_index/check_minimum_trail.py"),
    "SEEN_V4": ("SEEN", "SEEN_V4", "The note on breaks shown beforehand is recomputed from the corrected list (seen_note.v4.json).", "our own recount (R207)", "seen_note.v2.py")}
RF, CH, RC = {}, [], []
WHY_RULES = {
    "R-WORDED": ("RWB", "who worded the reason", "The field names the file and the hand that worded the reason, copied from the third writing's own files.", "K57 and other readers that called reasons thin or missing", "decision_trail/stories/third_writing/"),
    "R-RECORDS": ("RECORDS", "the record's list of its own files", "Each digest is the digest of the file it names, recomputed on LF bytes by a second script (R243 C): first for the version of that day (decision_trail/checks/r243/r243_39_and_3.v1.json), then for all 91 digests of the record in force.", "the changes of those files", "decision_trail/checks/r284/record_digests.v4.json"),
    "R-P20": ("P20", "P20", "The change item names the reader that asked for it, copied from the change list.", "K72-F7 on 099", "gen_disputes.v_k15.py")}


def rule(stage, path):
    if stage in WHY_RULES: rid, name, what, raised, maker = stage, *WHY_RULES[stage][1:]
    else:
        r = next((v for s, v in RULE.items() if stage.startswith(s)), None)
        if not r: bad.append("no rule for stage %r" % stage); return
        rid, name, what, raised, maker = "R-" + r[0], *r[1:]
    x = RF.setdefault(rid, {"id": rid, "reader": NOTREADER % name, "decision_ids": set(), "kind": "missing", "why": what, "raised_by": raised, "script": maker, "proof": PROOF, "values": set(), "answer": "followed"})
    if path.startswith("M8-"): x["decision_ids"].add(path.split("/")[0])
    x["values"].add(path); ch(path, rid)


def ch(path, finding, step=None):
    c = {"where": path, "finding": finding, **({"step": step} if step else {})}
    if (path, finding) not in SEENC: SEENC.add((path, finding)); CH.append(c)


def dg(there, v):
    """The digest of a value: of its text, or of its compact JSON; None where the field is absent."""
    return hashlib.sha256((v if isinstance(v, str) else json.dumps(v, ensure_ascii=False, sort_keys=True, separators=(",", ":"))).encode("utf-8")).hexdigest() if there else None


def rowcause(path, cause, why):
    if (path, json.dumps(cause)) in SEENC: return
    SEENC.add((path, json.dumps(cause))); RC.append({"where": path, "before_sha256": dg(*C.value_in(old, path)), "after_sha256": dg(*C.value_in(new, path)), "cause": cause, "why": why})


LP = []; SEENC = set(); CONFIRM = "matt_fixconf_FC_a1#e1"; FCF = {}
NAMED = collections.defaultdict(set)
for p in sorted(Path(E).glob("routed_items*.jsonl")):
    for ln in p.read_text(encoding="utf-8").splitlines():
        if ln.strip(): o = json.loads(ln); NAMED[str(o.get("id") or o.get("item_id"))] |= C.item_names(o)
FCV = {}
for i in (1, 2, 3, 4):
    for it in J(T + "readers/FC/s%d/fc_verdicts_FC_s%d.json" % (i, i))["items"]: FCV.setdefault(it["id"], (i, it))
FC93 = {}          # sittings 5, 6 and 7 read two reasons and one note again; their item numbers repeat those of sitting 1, so each finding carries its sitting
for i, item, u, verdict, answer, at in ((5, "R003", "M8-Matt-093", "false", "followed: the row was corrected in batch 9 (14:33 to 14:34), and the entry's sentence with it", "review/r1/FIX_LIST.b9.json, item 1; decision_trail/stories/corrections.v17.json"),
                                       (5, "R005", "M8-Matt-099", "true", "nothing to answer", None), (6, "R001", "M8-Matt-093", "true", "nothing to answer", None), (7, "R001", "M8-Matt-150", "true", "nothing to answer", None)):
    it = next(x for x in J(T + "readers/FC/s%d/fc_verdicts_FC_s%d.json" % (i, i))["items"] if x["id"] == item); assert it["verdict"] == verdict, (i, item, it["verdict"])
    FC93["FC%d-%s" % (i, item)] = {"id": "FC%d-%s" % (i, item), "reader": "FC, the blind confirm lane, sitting %d (matt_fixconf_FC_a1#e%d)" % (i, i), "decision_id": u, "where": "still_open" if verdict == "false" else "the row's device_notes, with the two references of batch 10" if i == 7 else "the reason, as the row words it", "kind": verdict, "text": it.get("words"), "why": it["why"], "answer": answer, **({"answered_in": at} if at else {})}


def fc(item, path):
    i, it = FCV[item]; fid = "FC-" + item; x = FCF.setdefault(fid, {"id": fid, "reader": "FC, the blind confirm lane, sitting %d (matt_fixconf_FC_a1#e%d)" % (i, i), "decision_ids": set(), "kind": it["verdict"], "text": it.get("words"), "why": it["why"], "answer": "followed", "answered_in": "decision_trail/stories/"})
    x["decision_ids"].add(path.split("/")[0]); ch(path, fid)


AFTER = {"M8-Matt-028": [("story", ["K73-F1"]), ("sources/story", ["K73-F1"])], "M8-Matt-073": [("would_change_it", ["K71-F3", "K72-F9"]), ("sources/would_change_it", ["K71-F3", "K72-F9"])], "M8-Matt-146": [("still_open", ["K73-F6"])],
         "M8-Matt-089": [("story", ["K73-F2"]), ("sources/story/5", ["K73-F2"]), ("sources/story/6", ["K73-F2"]), ("sources/story/7", ["K73-F2"]), ("still_open", ["K73-F3"]), ("sources/still_open/2", ["K73-F3"])],
         "M8-Matt-034": [("story", ["K72-F1"]), ("sources/story", ["K72-F1"]), ("still_open", ["K72-F2"]), ("sources/still_open", ["K72-F2"])], "M8-Matt-070": [("story", ["K72-F4"]), ("sources/story", ["K72-F4"]), ("still_open", ["K72-F5"]), ("sources/still_open", ["K72-F5"])],
         "M8-Matt-164": [("story", ["K72-F6"]), ("sources/story", ["K72-F6"])], "M8-Matt-099": [("story", ["K72-F8"]), ("sources/story", ["K72-F8"])], "M8-Matt-138": [("story", ["K73-F4"]), ("still_open", ["K73-F5"])]}
# passages read whole again in the form they have now: the entry is byte-equal to the one read. Values of these without a cause of their own are left to the check's own comparison.
AGAIN = {"M8-Matt-034": 74, "M8-Matt-070": 74, "M8-Matt-164": 74, "M8-Matt-099": 74, "M8-Matt-138": 74, "M8-Matt-080": 73, "M8-Matt-108": 71, "M8-Matt-113": 71}
ITEM = {"M8-Matt-142": "THIN-08-LA", "M8-Matt-157": "THIN-10-LA", "M8-Matt-194": "THIN-17-LA", "M8-Matt-204": "THIN-18-LA", "M8-Matt-182": "THIN-16-LA", "M8-Matt-073": "RECORD-05", "M8-Matt-075": "RECORD-05"}
ASKED = {("%s/before_after/fix_list_items/%d/asked_by" % (U(u), i)) for u, i in (("053", 0), ("065", 2), ("093", 0), ("098", 0), ("099", 0), ("120", 1), ("121", 1), ("150", 1), ("161", 4), ("181", 0))}
V15L = C.leaves(J(V15))[0]; V16L = C.leaves(J(VERS["v16"]))[0]
for path in sorted(ALL):
    u, _, fld = path.partition("/"); n0 = len(CH) + len(RC); st = STAGE.get(path) or []
    if path == "rows_sha256": rowcause(path, {"rows_change": CONFIRM}, "The rows were corrected in batches 7, 8, 9 and 10."); continue
    if u == "records": rule("R-RECORDS", path); continue
    for s in st:
        if s.startswith("STORIES") or s == "NEW_ENTRY": continue
        if s.startswith("FIX_B"): rowcause(path, {"rows_change": CONFIRM}, "It copies or counts the rows and the change list, which grew by batches 7 to 10."); continue
        rule(s, path)
    if fld == "ruling/reason_worded_by": rule("R-WORDED", path)
    for x in (SORT.get(path) or {}).get("corrections") or []:
        if x["kind"] == "K":
            m = re.match(r"(K\d+) on (M8-Matt-\d{3}) \((.*)\)$", x["finding"]); parts = [q for q in ("entry", "story") if re.search(r"\b%s\b" % q, m[3])] or ["grade"]
            ids = [i for q in parts for i in AT.get((m[1], m[2], q), [])]
            if not ids or m[2] != u: bad.append("%s: %r leads to no finding on this passage" % (path, x["finding"]))
            for i in ids: ch(path, KEY[i])
        elif x["kind"] == "FC": fc(re.search(r"item (\w+)", x["finding"])[1], path)
        elif x["kind"] == "R":
            for b in x["by"] if isinstance(x["by"], list) else [x["by"]]:
                if u in NAMED[b]: rowcause(path, {"routed_item": b}, "The item went to the end review, and the entry says so.")
    if path in ASKED:
        rule("R-P20", path)
        if u == "M8-Matt-099": ch(path, "K72-F7")      # the finding itself is about this passage
    if V15L.get(path, "\0") != VN.get(path, "\0") or path not in STAGE:
        for q, ids in AFTER.get(u, []):
            if fld == q or fld.startswith(q + "/"):
                for i in ids: ch(path, i)
    if u in ITEM and (fld == "escalation" or fld.startswith("sources/still_open") or fld == "sources/story/5/4") and V15L.get(path, "\0") != VN.get(path, "\0"):
        rowcause(path, {"routed_item": ITEM[u]}, "The item went to the end review, and the entry lists it.")
    if u == "M8-Matt-093" and fld != "story_by" and V16L.get(path, "\0") != VN.get(path, "\0"):      # rows batch 9 and the sentence that repeats it
        ch(path, "FC5-R003")
        if "/before_after/" in path or path.startswith(u + "/sources/"): rowcause(path, {"rows_change": CONFIRM}, "It copies or counts the rows and the change list, which grew by batches 7 to 10.")
    if u == "M8-Matt-150" and fld != "story_by" and not fld.startswith("positions/") and V16L.get(path, "\0") != VN.get(path, "\0"):      # rows batch 10: two references, no word
        rowcause(path, {"rows_change": CONFIRM}, "It copies or counts the rows and the change list, which grew by batch 10 (two references in this row's device_notes; the reader of matt_fixconf_FC_a1#e7 read the new words).")
    if len(CH) + len(RC) == n0: LP.append(path)
# values that only a whole reading covers: sitting R3 (K73) read 028, 089 and 146 in the version before the last corrections, and these values haven't changed since
R3 = {"M8-Matt-028", "M8-Matt-089", "M8-Matt-146"}; READF = {}
for path in list(LP):
    u = path.split("/")[0]
    if u in R3 and V15L.get(path, "\0") == VN.get(path, "\0"):
        fid = "K73-%s-read" % u[-3:]; d = next(x for x in REP[73]["decisions"] if x["decision_id"] == u)
        READF.setdefault(fid, {"id": fid, "reader": "K73", "decision_id": u, "where": "the values listed below", "kind": "read again, no fault found in them", "why": "K73 read these values as they stand now and graded the reason %s. Its own findings on this passage (%s) are about other words, and are answered." % (d["grade"], ", ".join(f["id"] for q in ("entry_faults", "story_faults") for f in d.get(q) or [])),
                               "values": [], "answer": "nothing to answer"})["values"].append(path); ch(path, fid); LP.remove(path)
ent = {C.entry_key(e, new["entries"]): e for e in new["entries"]}
for path in LP:
    u = path.split("/")[0]
    if u not in AGAIN: bad.append("no cause for " + path)
for u, n in AGAIN.items():
    was = [e for e in J(VERS[ver(n)])["entries"] if e["decision_id"] == u]; d = next((x for x in REP[n]["decisions"] if x["decision_id"] == u), None)
    if not d or d["grade"] != "real" or len(was) != 1 or json.dumps(was[0], sort_keys=True) != json.dumps(ent[u], sort_keys=True): bad.append("%s was not read in its present form by K%d" % (u, n))
if "M8-Matt-073/positions/5/view" in RF["R-P1-P6"]["values"]:
    RF["R-P1-P6"]["not_proven"] = "One value of these, M8-Matt-073/positions/5/view, was not proven by the script. Two blind readers, K71 and K72, read it as it stands now and found no fault in it."
else: bad.append("073/positions/5/view is not under the P1-P6 rule")
if "M8-Matt-150/positions/0/evidence" in RF["R-P6-P14b-P17"]["values"]:
    RF["R-P6-P14b-P17"]["proof_after_batch_10"] = "In M8-Matt-150/positions/0/evidence the closing sentence that names the change list items gained item 150. A second script works that sentence out again for all 193 entries from the change list and the rows the position quotes, and all agree: decision_trail/checks/r284/change_list_tails.v1.json. No other word of the value changed."
else: bad.append("150/positions/0/evidence is not under the P6 rule")
# each false mark's own finding must stand at a value that changed for it
FALSE_AT = {"K9-031": "still_open", "K9-035": "still_open", "K50-049": "still_open", "K59-132-S2": "still_open", "K61-155": "still_open", "K61-156": "still_open", "K64-174": "still_open", "K66-191": "still_open", "K10-039": "story", "K10-043-S": "story",
            "K52-075": "story", "K53-080": "story", "K58-131": "story", "K59-132-S1": "story", "K66-190": "story", "K66-192": "story", "K67-199": "story", "K11-048": "would_change_it", "K61-158": "would_change_it", "K10-040": "escalation",
            "K10-043-E": "escalation", "K52-072-E": "escalation", "K52-072-S": "still_open", "K55-102": "escalation", "K56-108": "escalation", "K56-109": "escalation", "K62-160": "escalation", "K62-162": "escalation", "K64-178": "escalation", "K69-113": "escalation",
            "K53-086": "positions/3/evidence", "K52-073": "ruling/by", "K65-183-S": "still_open", "K65-183-E": "positions/0/evidence", "K65": "still_open"}
for f in FIND:
    if f["kind"] != "false" or not f.get("finding"): continue
    at = next((FALSE_AT[k] for k in sorted(FALSE_AT, key=len, reverse=True) if f["id"].startswith(k)), None); u = f["decision_id"]
    if not at or u + "/" + at not in ALL: bad.append("%s: no changed value for this false statement (%s)" % (f["id"], at)); continue
    q = " ".join(str(f.get("text") or "").split()); was, now = str(VO.get(u + "/" + at)), str(VN.get(u + "/" + at)); f["changed_at"] = at
    if q and q in " ".join(was.split()) and q in " ".join(now.split()): f["note"] = "The quoted words still stand in the longer text; what the reader called false in them is corrected beside them."
    ch(u + "/" + at, f["finding"])
cov = {c["where"] for c in CH + RC}
rest = sorted(ALL - cov); bad += ["%s is not covered" % k for k in rest if k.split("/")[0] not in AGAIN]
for x in [*RF.values(), *FCF.values()]:
    x["decision_ids"] = sorted(x["decision_ids"])
    if "values" in x: v = sorted(x["values"]); x["where"] = "%d values in %d entries, each listed in changed_since_read under this id" % (len(v), len(x["decision_ids"])); del x["values"]

# 3. the rows ---------------------------------------------------------------------------------------------------------------------------------------------------------------------
ra, rb = {r["decision_id"]: r for r in rows_read}, {r["decision_id"]: r for r in rows}; CHG = []
BY = {(u, k): x["source"] for x in J(B + "review/r1/FIX_LIST.b1-b10.json")["items"] if x["n"] >= 138 for u in x["rows"] for k in x["fields"]}      # who worded each change: the change list's own field
for u in ra:
    for k in sorted(ra[u].keys() | rb[u].keys()):
        if ra[u].get(k, "\0") != rb[u].get(k, "\0"): CHG.append({"decision_id": u, "field": k, "before_sha256": dg(k in ra[u], ra[u].get(k)), "after_sha256": dg(k in rb[u], rb[u].get(k)), "by": BY[(u, k)]})
SINCE_ROWS = {"rows_read": ROWS_READ, "rows_in_force": ROWS, "rows_in_force_sha256": sha(ROWS), "changes": CHG, "confirm_execution_id": CONFIRM, "second_confirm_execution_id": "matt_fixconf_FC_a1#e4",
              "statement": "Ten text fields of ten rows changed after the read, each for a false statement a reader found in it. In M8-Matt-150 batch 10 then added the references beside two quotations, because the citation check found none there; no word changed. No span, verse, boundary or confidence changed; no disputes entry or trail field of a row changed. Four of the ten are boundary_rationale, which is the text of the reason and not an edge.",
              "what_the_confirm_readings_said": "Sitting 1 read all ten: eight true; the sentence in M8-Matt-065 false, left as it is and sent to the end review (FCROW-01); the one in M8-Matt-181 false. That one was corrected in batch 8 and read again in sitting 4, which could not tell; a script checked the parts that can be checked and they hold. Sitting 5 read the sentences of M8-Matt-093 and M8-Matt-099 again, because the reader of sitting 1 had been shown their older words before it answered: 099 true, 093 false in one verse number, which sitting 1 had passed. That number was corrected in batch 9 (14:33 to 14:34), and a fresh reader, sitting 6, read the corrected words and called them true. Sitting 7, another fresh reader, read the note of M8-Matt-150 with its two new references and called it true.",
              "the_confirm_that_counts": {"M8-Matt-093": ["matt_fixconf_FC_a1#e5", "matt_fixconf_FC_a1#e6"], "M8-Matt-099": ["matt_fixconf_FC_a1#e5"], "M8-Matt-150": ["matt_fixconf_FC_a1#e7"], "why": "Each of these runs saw only the words as they stood and none of the older ones (R262, R265, R284). #e1 also called the note of M8-Matt-150 true, before the two references were added."},
              "record_changes": RC}

# 4. grades ---------------------------------------------------------------------------------------------------------------------------------------------------------------------
W, M = ("false", "thin", "real"), ("false", "incomplete", "true"); low = lambda q, o: min(q, key=o.index)  # noqa: E731
G = []
for r in rows:
    u = r["decision_id"]; ms = [(n, d) for n in FORCE for d in REP[n]["decisions"] if d["decision_id"] == u]; em = [(n, d) for n in EARLY for d in REP[n]["decisions"] if d["decision_id"] == u]
    if not ms:
        if em: print("OPEN:", u, "was graded by", ["K%d" % n for n, _ in em], "only: a reader in force must read it")
        continue
    g = low([d["grade"] for _, d in ms], W); w = [(n, d) for n, d in ms if d["grade"] == g][-1]
    plain = u not in ENTRIES; assert all((d[f] == "none") == plain for _, d in ms for f in ("entry", "story")), ("a passage without an entry is marked none, every other one is not", u)
    for n, d in em: assert (d["entry"] == "none") == (d["story"] == "none"), (u, n)  # an earlier reader may have read a passage before it had an entry (164, by K4)
    es = lambda d: {} if d["entry"] == "none" else {"entry": d["entry"], "story": d["story"]}  # no entry and no story to mark: a grade alone, as in the other books  # noqa: E731
    mk = lambda q: [{"reader": "K%d" % n, "grade": d["grade"], **es(d), "why": d["grade_why"], "findings": [i for p in ("grade", "entry", "story") for i in AT.get(("K%d" % n, u, p), [])]} for n, d in q]  # noqa: E731
    G.append({"decision_id": u, "grade": g, **({} if plain else {"entry": low([d["entry"] for _, d in ms], M), "story": low([d["story"] for _, d in ms], M)}), "why": w[1]["grade_why"], "marks": mk(ms), **({"earlier_marks": mk(em)} if em else {})})

# 5. earlier readers, later answers, last words ---------------------------------------------------------------------------------------------------------------------------------
LA = []
for n in EARLY + FORCE:
    p = T + "readers/K%d/later_answer_K%d.json" % (n, n)
    if Path(p).is_file():
        d = J(p); LA.append({"run": d["run"], "record": p, "record_sha256": sha(p), "note": "Asked once more, with the entry as it now stands: %s. Model of the first report %s, of this answer %s." % ("; ".join("%s %s" % (a["decision_id"], a["grade"]) for a in d["answers"]), ", ".join(d["models"]["first_reading"]) if d.get("models") else REP[n]["reviewer_model"], ", ".join(d["models"]["later_answer"]) if d.get("models") else REP[n]["reviewer_model"])})
last, k4 = [], J(VERS["K1-K4"]); LAST = {a["decision_id"]: a for a in J(T + "readers/K4/later_answer_K4.json")["answers"]}
for d in REP[4]["decisions"]:
    if d["grade"] == "real": continue
    u = d["decision_id"]; a = LAST.get(u) or {"grade": d["grade"], "why": d["grade_why"]}
    if a["grade"] == "real": continue
    last.append({"id": "K4-%s-last" % u[-3:], "reader": "K4", "run": "matt_trailread_K4_a1#e1", "decision_id": u, "grade": a["grade"], "where": "ruling/reason", "kind": a["grade"], "why": a["why"], "answer": "sent to the end review", "corrected_afterwards": None})
for x in last:
    u = x["decision_id"]; e = next((e for e in k4["entries"] if e["decision_id"] == u), None); asked = next((q for q in J(T + "readers/K4/later_answer_K4.json")["asked_about"] if q["decision_id"] == u), None)
    later = [(n, d) for n in FORCE for d in REP[n]["decisions"] if d["decision_id"] == u]; la = [a["grade"] for n, _ in later if Path(T + "readers/K%d/later_answer_K%d.json" % (n, n)).is_file() for a in J(T + "readers/K%d/later_answer_K%d.json" % (n, n))["answers"] if a["decision_id"] == u]
    x["corrected_afterwards"] = "The story of this passage was corrected for a later reader (%s), and that reader, asked again, called the reason %s. Its thin grade of the reason itself stays on record." % (", ".join("K%d" % n for n, _ in later), " and ".join(la) or "not asked again")
NF = [{"decision_id": FID[i]["decision_id"], "finding": i, "why_not": FID[i]["how"]} for i in ("K74-F1", "K74-F2")]

# 6. the find test -----------------------------------------------------------------------------------------------------------------------------------------------------------------
FT2 = T + "find_tests/FT2/find_test_FT2.json"; IDX2 = "ed6be8d7b3763c67cac2d6eee526667f33410ae00384d1775f2ac0d1a44c0faa"; f2 = J(FT2)
arg = sys.argv[sys.argv.index("--find-test") + 1] if "--find-test" in sys.argv else None
early_ft = {"run": "matt_find_FT2_a1#e1", "record": FT2, "record_sha256": sha(FT2), "answer_decision_id": "M8-Matt-106", "steps": 5, "index_read_sha256": IDX2, "disputes_read_sha256": SHA["v16"],
            "note": "It found one of the three hardest passages and told why it was decided so, but in five runs of the lookup script, two over the limit. It did not pass. Its brief carried an older sentence about steps that another book's passing brief lacks; that is our fault, and it isn't shown to be the cause."}
FT3 = T + "find_tests/FT3/find_test_FT3.json"
early_ft3 = {"run": "matt_find_FT3_a1#e1", "record": FT3, "record_sha256": sha(FT3), "answer_decision_id": J(FT3)["answer_decision_id"], "steps": len(J(FT3)["steps"]), "index_read_sha256": IDX2, "disputes_read_sha256": SHA["v16"],
             "note": "It found the hardest passage and told why it was decided so, but in four runs of the lookup script, one over the limit. It did not pass. The lookup page was corrected after it, for every book, and the last test read the corrected page."}
FTD = J(arg) if arg else {"run": early_ft["run"], "model_ordered": "claude-sonnet-5-6", "record": FT2, "record_sha256": sha(FT2), "given": [T + "index/decision_index_Matt.v1.jsonl", "campaign/decision_index/show_decision.py", "campaign/decision_index/GLOSSARY.v1.md"],
                          "given_read_from": "its brief, review/BRIEF_FIND_FT2.md", "answer_decision_id": "M8-Matt-106", "steps": 5, "answer": early_ft["note"]}

LIMITS = ["%d of the 193 hard passages were read last by readers of the first full rounds (K6 to K11); their stories were corrected afterwards for the faults those readers found, and the grades were given before the added text existed." % sum(1 for g in G if all(int(m["reader"][1:]) < 12 for m in g["marks"])),
          "All readers graded with models of one family (claude-sonnet-5-5, the last ones claude-sonnet-5-6), so their agreement counts for less than as many independent voices.",
          "%d values changed after the read. %d stand on a script rule and no reader's finding: a script proved that each is copied from a named file or recomputed (R205); that is an exception to the standard, which asks for the reader's own finding." % (len(ALL), len({c["where"] for c in CH if str(c["finding"]).startswith("R-")} - {c["where"] for c in CH if not str(c["finding"]).startswith("R-")} - {c["where"] for c in RC})),
          "The confirm that counts for the reasons of M8-Matt-093 and M8-Matt-099 is matt_fixconf_FC_a1#e5, not #e1: the reader of #e1 had been shown the older words of both before it answered. #e1 passed a wrong verse number in 093; #e5 found it; it was corrected, and #e6 read the corrected words and called them true. #e6's paper did not print 14:16 to 14:20, so it did not check what the reason says of those verses.",
          "The validator suite was run on rows batches 1 to 6, and not on batches 7, 8 and 9 before 2026-12-29. It then found two quoted Greek words in the device_notes of M8-Matt-150 without a reference beside them. The words are true. Batch 10 added the references, the suite is green on it, and matt_fixconf_FC_a1#e7, which saw only the new words, called them true (R284).",
          "Two stories are still incomplete by the last reader's mark (M8-Matt-164 and M8-Matt-099). Both points are true and are kept for the end review.",
          "Five reasons are still called thin by the reader that called them thin first (142, 157, 182, 194 and 204). The end review has each reader's words."]
OUT = {"schema": "m8_trail_reader_test.v1", "book": "Matt", "rows_sha256": sha(ROWS_READ), "disputes_sha256": SHA["main"], "read_version": {"path": READ, "sha256": SHA["main"], "note": "The version that K6 to K11 and K50 to K69 read. K70 to K75 read later versions, named beside each. After the last of them one verse number changed, in M8-Matt-093, and two references were added, in M8-Matt-150."},
       "readers": [reader(n) for n in FORCE], "earlier_readers": [{**reader(n), "note": "Read %s. It had only part of its passages' lines in front of it (%s of %s), so its marks are kept on record and later readers graded its passages again." % (WORDS[ver(n)], *SHOWN(n))} for n in EARLY], "later_answers": LA,
       "readers_note": "%d readers in force and %d earlier ones, all fresh lanes. Where two readers marked a passage, the lowest mark counts here and every mark stays. The earlier readers' other faults stand in their own reports." % (len(FORCE), len(EARLY)),
       "limits": LIMITS, "grades": G, "findings": FIND + list(RF.values()) + list(FCF.values()) + list(FC93.values()) + [{**x, "where": "%d values" % len(x["values"])} for x in READF.values()] + last,
       "changed_since_read": CH, "since_read_rows": SINCE_ROWS, "not_followed": NF, "final_disputes_sha256": SHA["final"], "find_test": FTD, **({"earlier_find_tests": [early_ft, early_ft3]} if arg else {})}
print("changed %d | listed %d | rows causes %d | left to the present-form reading %d in %s" % (len(ALL), len(CH), len(RC), len(rest), sorted({k.split("/")[0][-3:] for k in rest})))
print("findings %d (readers %d, rules %d, FC %d, of them sittings 5, 6 and 7 %d, read again %d, last words %d) | grades %d %s | later answers %d | rows changes %d" % (len(OUT["findings"]), len(FIND), len(RF), len(FCF) + len(FC93), len(FC93), len(READF), len(last), len(G), dict(collections.Counter(g["grade"] for g in G)), len(LA), len(CHG)))
if bad: print("REFUSED, %d:" % len(bad)); [print(" ", b[:230]) for b in bad[:int(sys.argv[-1]) if sys.argv[-1].isdigit() else 25]]; sys.exit(1)
with open(sys.argv[1], "x", encoding="utf-8", newline="\n") as h: h.write(json.dumps(OUT, ensure_ascii=False, indent=1) + "\n")
print("written", sys.argv[1], sha(sys.argv[1])[:12])
