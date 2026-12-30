"""Write Mark's disputes record: disputes.json (one entry for each hard decision), the numbered questions (plain English, hardest first) and
fable_end_review/questions.v1.json (the passage questions left for the end review). Every word credited to the writer, a reader, a judge or a confirm
reader is copied by this script from that run's own record. The reasons (R), the open points (O) and the stories (S) come from the
s*.txt files in decision_trail/disputes_src, written by the coordinating session (claude-opus-5-5) from those records. What nobody recorded is written UNAVAILABLE.
usage: gen_disputes.py SRC_DIR TRAIL.txt OUTDIR [--confirm CONFIRM.json --edges DIR [DIR ...]] [--top TOP.json]"""
import argparse, difflib, glob, hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
ap = argparse.ArgumentParser(); ap.add_argument("src"); ap.add_argument("trail"); ap.add_argument("out"); ap.add_argument("--confirm"); ap.add_argument("--edges", nargs="*", default=[]); ap.add_argument("--top"); ap.add_argument("--date", default="2026-12-21"); a = ap.parse_args()
J = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); L = lambda p: [json.loads(x) for x in Path(p).read_text(encoding="utf-8").split("\n") if x.strip()]; sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
FINAL, REVIEWED, LIST, LOG = "Mark/review/r1/fix_out_v2/rows_fixed.jsonl", "Mark/review/r1/reviewed_rows.jsonl", "Mark/review/r1/FIX_LIST.v2.json", "Mark/review/r1/fix_out_v2/FIX_LOG.json"
F, S, O = "claude-fable-5-2", "claude-sonnet-5-5", "claude-opus-5-5"; NAME = {"F": "the Fable reader", "S": "the Sonnet reader"}; MOD = {"F": F, "S": S}; SESSION = "the coordinating session (%s)" % O
cv = lambda q: tuple(map(int, q.split(".")[1:])); A = lambda s: cv(s.split("-")[0]); B = lambda s: cv(s.split("-")[-1]); t = lambda v: "%d:%d" % v  # noqa: E731
plain = lambda s: t(A(s)) + ("-" + (str(B(s)[1]) if A(s)[0] == B(s)[0] else t(B(s))) if A(s) != B(s) else "")  # noqa: E731
R, OLD = L(FINAL), {r["decision_id"]: r for r in L(REVIEWED)}; IT = J(LIST)["items"]; assert J(LIST)["rows_sha256"] == sha(REVIEWED); BS = J("Mark/decision_trail/boundary_stories.v2.json")["entries"]; E2, E1 = J("Mark/review/r1/ruling_e2_out/ruling.json"), J("Mark/review/r1/ruling_e1_stopped_SEALED/ruling.json")
RD = {k: {x["decision_id"]: x for f in glob.glob("Mark/review/r1/reader_%s/R*.json" % k) for x in J(f)["rows"]} for k in "FS"}
CUT = {k: {s for f in glob.glob("Mark/review/r1/reader_%s/S*.json" % k) for s in J(f)["seams"]} for k in "FS"}; UNS = {k: {s for f in glob.glob("Mark/review/r1/reader_%s/S*.json" % k) for s in J(f)["unsure"]} for k in "FS"}
W = {}
for l in Path(a.trail).read_text(encoding="utf-8").split("\n"):
    m = re.match(r"UNMET T3: (W\d+-\d+): no entry \((.*)\)\s*$", l)
    if m: W[m.group(1)] = m.group(2)
assert len(W) == 97, len(W)
T = {}
for f in sorted(Path(a.src).glob("s?.txt")):
    k = None
    for l in f.read_text(encoding="utf-8").split("\n"):
        if l.startswith("@"): k = l[1:].strip(); assert k not in T, k; T[k] = {}
        elif l.strip(): m = re.match(r"([ROS]): (.+)$", l); assert k and m and m.group(1) not in T[k], (f.name, l[:80]); T[k][m.group(1)] = m.group(2).strip()
assert set(T) == set(W), (sorted(set(T) ^ set(W)))
RULED = {"W8-001": (0, 0, "11:7/11:8"), "W9-007": (1, 1, "13:2/13:3"), "W9-014": (1, 1, "13:2/13:3")}; WAS = {"W8-001": ["W8-001", "W8-002"], "W9-014": ["W9-007"]}
PACK_END = {"3:35/4:1", "5:43/6:1", "7:23/7:24"}; LIMIT = {1: "Both readers marked chapter 1 before our rows and before the book plan were shown to them.", 2: "These marks were made before our rows were shown, but after both readers had read the book plan's sections 3 and 5 to 7, which name some candidate places."}
WCI = {"W6-004": "In the writer's words: If a change of audience with the same speaker should not count as a row onset, this seam falls and the rival stands.", "W6-003": "The writer said it of the other side of this break (9:28-29): If a change of audience with the same speaker should not count as a row onset, this seam falls and the rival stands."}
CONFPATH = "Mark/review/r1/confirm/confirm.json"; CONF = J(a.confirm) if a.confirm else None; CR = {x["decision_id"]: x for x in CONF["rows"]} if CONF else {}; DG = [J(f) for d in a.edges for f in sorted(glob.glob(d + "/D*.json"))]; assert not CONF or DG; assert not CONF or CONF.get("rows_sha256", sha(FINAL)) == sha(FINAL)


def mark(k, s):
    x = "drew a break at %s%s" % (s, " and also listed it as unsure" if s in UNS[k] else "") if s in CUT[k] else "listed %s as unsure" % s if s in UNS[k] else "marked nothing at %s" % s
    return x + (" (its packet ended there, so the silence says little)" if s in PACK_END and s not in CUT[k] | UNS[k] else "")


def sentences(x): return [s for s in re.split(r"(?<=[.;?!)])\s+", x) if s.strip()] if isinstance(x, str) else [json.dumps(y, ensure_ascii=False) if not isinstance(y, str) else y for y in x] if isinstance(x, list) else [json.dumps(x, ensure_ascii=False)]


def changed(k, new):
    """what the fix pass changed in this row, sentence by sentence, against the reviewed row it was made from"""
    old, out = OLD.get(k) or OLD[WAS[k][0]], []
    for f in new:
        if f in ("decision_id", "chunk_index_in_book", "writer_decision_id") or old.get(f) == new[f]: continue
        x, y = sentences(old.get(f)), sentences(new[f]); sm = difflib.SequenceMatcher(None, x, y, autojunk=False); o = [s for g, i1, i2, _, _ in sm.get_opcodes() if g != "equal" for s in x[i1:i2]]; n = [s for g, _, _, j1, j2 in sm.get_opcodes() if g != "equal" for s in y[j1:j2]]
        out.append({"field": f, "before": o or ["(nothing stood here)"], "after": n or ["(removed)"]})
    return out


def listed(why):
    y = why.replace(F, "the Fable reader").replace(S, "the Sonnet reader"); return [y[0].upper() + y[1:] for y in y.split("; ")]


E, Q = [], {}
for i, r in enumerate(R):
    k = r["decision_id"]
    if k not in W: continue
    lo, hi = A(r["span"]), B(r["span"]); old = [OLD[x] for x in WAS.get(k, [k])]; ed = ([t(B(R[i - 1]["span"])) + "/" + t(lo)] if i else []) + ([t(hi) + "/" + t(A(R[i + 1]["span"]))] if i + 1 < len(R) else []); inn = sorted({s for q in "FS" for s in CUT[q] | UNS[q] if lo < tuple(map(int, s.split("/")[1].split(":"))) <= hi}, key=lambda s: tuple(map(int, s.split("/")[1].split(":"))))
    if k in RULED and RULED[k][2] not in ed + inn: inn.append(RULED[k][2])
    pos = [{"who": "the writer (%s)" % O, "view": "%s, confidence %s: %s" % (" and ".join(plain(o["span"]) for o in old), " and ".join(o["confidence"] for o in old), " || ".join(o["boundary_rationale"] for o in old)), "evidence": "The best rival, as the writer put it: " + " || ".join(o["strongest_rejected_alternative"] for o in old), "source": "%s %s" % (REVIEWED, ", ".join(o["decision_id"] for o in old))}]
    for q in "FS":
        xs = [RD[q][o["decision_id"]] for o in old]; v = "Before our rows were shown, it %s. " % "; ".join(mark(q, s) for s in ed + inn); v += "After reading them it %s." % " and ".join("%s %s" % ({"keep": "kept", "change": "asked for a change to"}[x["verdict"]], plain(OLD[x["decision_id"]]["span"])) for x in xs); notes = [x["note"] for x in xs if x["note"]]
        pos.append({"who": "%s (%s)" % (NAME[q], MOD[q]), "view": v, "evidence": " || ".join(notes) or "It left no note on this passage.", "source": "Mark/review/r1/reader_%s, %s" % (q, ", ".join(x["decision_id"] for x in xs))})
        for x in xs:
            if x["verdict"] == "keep": continue
            z = x.get("change") or x.get("finding") or {p: v for p, v in x.items() if p not in ("decision_id", "verdict", "note", "checked")}; pos.append({"who": "%s (%s), objection" % (NAME[q], MOD[q]), "view": "Asked for: " + (", ".join(plain(s) for s in (z.get("proposed") if isinstance(z, dict) else None) or []) or json.dumps(z, ensure_ascii=False)), "evidence": x["note"], "source": "Mark/review/r1/reader_%s, %s" % (q, x["decision_id"])})
    mine = [x for x in IT if k in x["rows"] or (k == "W9-014" and "W9-007" in x["rows"])]; wording = []
    for x in mine:
        if x["kind"] == "boundary": continue
        w = x["wrong"]; src = {"review": "the review", "orchestrator": SESSION}.get(x.get("source"), str(x.get("source")))
        wording.append({"item": x["n"], "kind": x["kind"], "asked_by": src, "wrong": w, "evidence": x.get("evidence") or "UNAVAILABLE", "asked_for": x.get("should_stand") or "UNAVAILABLE"})
    by, dec, more, wci, esc = None, None, {}, "UNAVAILABLE", None; op = T[k].get("O"); endrev = bool(op and "end review" in op)
    if k in RULED:
        n, m, seam = RULED[k]; e, z2, z1 = BS[n], E2["rulings"][m], E1["rulings"][m]
        for z, who in ((z1, "the first judge (%s), stopped before it finished and sealed unread until the second had ruled; not used" % F), (z2, "the judge (%s), the same model as one of the two readers" % F)):
            pos.append({"who": who, "view": "%s; confidence %s. %s" % (" and ".join(plain(s) for s in z["spans"]), ", ".join("%s %s" % (plain(s), c) for s, c in z["confidence"].items()), z["ruling_in_plain_words"]), "evidence": z["decided_by"], "best_case_against": z["best_case_against"], "why_it_did_not_win": z["why_it_did_not_win"], "source": "Mark/review/r1/%s/ruling.json" % ("ruling_e2_out" if z is z2 else "ruling_e1_stopped_SEALED")})
        by = "the judge (%s), and %s for the confidence that is held" % (F, SESSION) if n else "the judge (%s)" % F; dec = "%s, confidence %s" % (plain(r["span"]), r["confidence"]); wci = "In the judge's words: " + z2["what_would_change_it"]
        esc = "Sent to a judge, as Lowell had ordered: Fable decides if the two readers disagree on a boundary. The judge was asked whether the text itself divides %s." % ("the approach to Jerusalem at 11:7/11:8" if n == 0 else "13:1-4 at 13:2/13:3")
        more = {x: e[x] for x in ("order_of_events", "fault_in_the_process", "judges_limit", "what_each_had_seen", "why_lowered", "greek_disagreement") if e.get(x)}
    else:
        assert all(RD[q][o["decision_id"]]["verdict"] == "keep" or k == "W10-004" for q in "FS" for o in old), k
        by = "the two readers, %s and %s, each on its own; the writer was %s" % (F, S, O); dec = "keep %s as the writer divided it, confidence %s" % (plain(r["span"]), r["confidence"]); wci = WCI.get(k, "UNAVAILABLE")
        esc = "Not sent to a judge: Lowell's order sends a boundary to Fable only when the two readers disagree on it, and after reading the reasons both kept this one."
    if wording: by += "; %s ruled on the wording" % SESSION; dec += "; correct the wording in %d place%s" % (len(wording), "s" if len(wording) > 1 else "")
    if endrev: esc += " A question about it goes to the review of the book at the end of the campaign (fable_end_review/questions.v1.json)."
    if op and "end review" in op:
        q = re.sub(r"\s*(?:For the end review|One reviewer asked for it to go to the end review)\.", "", op); m = re.search(r"the same question as for ([\d:-]+)", q); g = next(x["decision_id"] for x in R if plain(x["span"]) == m.group(1).rstrip(":-")) if m else k; assert not m or g in Q, (k, g); Q.setdefault(g, [q.strip(), []])[1].append((k, r["span"]))
    if CONF:
        c = CR.get(k); own = [p for d in DG for p in [{"cut": {x["after"].split(".", 1)[1].replace(".", ":") + "/" + x["before"].split(".", 1)[1].replace(".", ":") for x in d["edges"]}, "uns": {x["after"].split(".", 1)[1].replace(".", ":") + "/" + x["before"].split(".", 1)[1].replace(".", ":") for x in d["unsure"]}}]]; C_, U_ = set().union(*(o["cut"] for o in own)), set().union(*(o["uns"] for o in own))
        if c:
            into = sorted({s for s in C_ | U_ if lo < tuple(map(int, s.split("/")[1].split(":"))) <= hi}, key=lambda s: tuple(map(int, s.split("/")[1].split(":")))); v = "From the text alone, before opening our rows and after reading the book plan's sections 3 and 5 to 7, it %s. " % "; ".join(("drew a break at " if s in C_ else "listed as unsure " if s in U_ else "marked nothing at ") + s for s in ed + into); pos.append({"who": "the confirm reader (%s), a fresh reader of the corrected passages" % S, "view": v + "Its verdict on the corrected passage: %s." % c["verdict"], "evidence": c.get("note") or "It left no note on this passage.", "source": "%s and the lists D01 to D14 beside its answers" % CONFPATH})
    ch = changed(k, r); moved = [plain(o["span"]) for o in old] != [plain(r["span"])]
    E.append({"decision_id": k, "spans": [r["span"]], "passage": plain(r["span"]), "about": r["literature_type_guess"], "listed_because": listed(W[k]), "positions": pos, "first_marks_limit": LIMIT[1 if lo[0] == 1 else 2], **({"wording": wording} if wording else {}), "escalation": esc,
              "ruling": {"by": by, "decision": dec, "reason": T[k]["R"], "reason_written_by": "%s, in plain words, from the reasons on file" % SESSION}, **more, "before_after": {"before": [plain(o["span"]) for o in old], "after": [plain(r["span"])], "confidence": [[o["confidence"] for o in old], r["confidence"]], "changed": ch} if moved or ch else "Nothing changed.",
              "outcome": "%s stands as one passage, confidence %s%s." % (plain(r["span"]), r["confidence"], "; the boundary moved" if moved else "; its wording was corrected" if ch else "; nothing was changed"), "still_open": op or (("Nothing on the boundary: the judge left nothing open.") if k == "W8-001" else "Nothing was left open by the writer or either reader."), "would_change_it": wci,
              "story": BS[int(T[k]["S"][5:])]["story"] if T[k]["S"].startswith("=BS2:") else T[k]["S"], "story_by": O, "story_date": a.date})
Qs = [{"n": n, "decision_ids": [x for x, _ in v], "spans": [s for _, s in v], "what": q, "status": "open", "asked_by": "the writer's own notes, a reader or the coordinating session; see the entries in disputes.json"} for n, (q, v) in enumerate(Q.values(), 1)]
ALL = [t(B(x["span"])) + "/" + t(A(y["span"])) for x, y in zip(R, R[1:])]; none1 = [s for s in ALL if s not in CUT["F"] | CUT["S"]]; both = sorted((CUT["F"] & CUT["S"]) - set(ALL)); assert (len(ALL), len(none1), both) == (120, 15, ["15:39/15:40"]), (len(ALL), len(none1), both)
cnote = ""
if CONF:
    jd = [r["decision_id"] for r in R if r["decision_id"] in CR]; es = [s for s, x, y in zip(ALL, R, R[1:]) if x["decision_id"] in CR and y["decision_id"] in CR]; cnote = " The two confirm readers (one for 1:1 to 9:50, one for the rest) worked the same way on the corrected passages: of %d breaks between two passages they were given, they drew %d from the text before opening our rows, held %d as unsure and marked nothing at %s. They drew %s, which our rows don't have, and passed every passage." % (len(es), sum(s in C_ for s in es), sum(s in U_ and s not in C_ for s in es), ", ".join(s for s in es if s not in C_ | U_), ", ".join(sorted(C_ - set(ALL), key=lambda s: tuple(map(int, s.split("/")[1].split(":"))))))
for e in E:     # a passage whose boundary moved also names the passages it replaced, so a search for the old one finds the decision
    b = e["before_after"]
    if isinstance(b, dict) and b["before"] != b["after"]:
        for x in b["before"]:
            m = re.fullmatch(r"(\d+):(\d+)-(?:(\d+):)?(\d+)", x); assert m, x; y = "Mark.%s.%s-Mark.%s.%s" % (m[1], m[2], m[3] or m[1], m[4]); e["spans"] += [y] if y not in e["spans"] else []
doc = {"schema": "m8_disputes.v1", "book": "Mark", "chunking_version": 1, "rows_file": FINAL, "rows_sha256": sha(FINAL), "generated_by": "Mark/decision_trail/gen_disputes.py",
       "first_marks_note": "Both readers, and nobody else, marked their own divisions before any text of our rows was shown to them (measured from the times in their records, decision_trail/seen_before_dividing/). From packet 2 on (2:1 onward) those marks were made after reading the book plan's sections 3 and 5 to 7, which name some candidate places, so they are independent of our rows but not of the plan. Of the book's 120 boundaries neither reader drew 15 first and both kept all 15 (13:4/13:5 and others were drawn by one). Both drew two breaks that our rows did not have: 13:2/13:3, which the judge then made, and 15:39/15:40, which our rows still lack." + cnote,
       "judges_note": BS[1]["judges_limit"] + " " + BS[1]["order_of_events"], "wording_note": "A quotation of a record is copied by script. Reasons, open points and stories were written by %s; the two reviewers of the stories are the two readers named here." % SESSION, "entries": E}
o = Path(a.out); o.mkdir(parents=True, exist_ok=True); w = lambda n, x: open(o / n, "w", encoding="utf-8", newline="\n").write(x)  # noqa: E731
w("disputes.json", json.dumps(doc, ensure_ascii=False, indent=1) + "\n"); w("questions.v1.json", json.dumps({"schema": "m8_end_review_questions.v1", "book": "Mark", "rows_sha256": sha(FINAL), "note": "Passage questions for the review at the end of the campaign. Questions about method and facts that name no single passage are in open_questions.v1.md.", "questions": Qs}, ensure_ascii=False, indent=1) + "\n")
print("entries", len(E), "questions", len(Qs), "wording rulings", sum(len(e.get("wording", [])) for e in E), "UNAVAILABLE would_change_it", sum(e["would_change_it"] == "UNAVAILABLE" for e in E)); [print(q["n"], q["decision_ids"], q["what"][:150]) for q in Qs]
