"""Revelation's record of hard decisions, built from the saved rows, reviews and rulings; only stories are written by hand.
# rival kept whole (2026-12-21): a cut at 420 characters dropped second rivals in 68 of 95 rows (record reader 1, R1-02)
usage: gen_disputes_rev.py SP ROWS HARD_JSON STORIES_JSON OUT_JSON PACKETS_JSON     Reads SP; writes only OUT_JSON and PACKETS_JSON."""
import collections, hashlib, json, re, sys
from pathlib import Path
SP, ROWS, HARD, STOR, OUT, PACK = map(Path, sys.argv[1:7]); BK = SP / "Rev"; L = BK / "review/landed"
jl = lambda p: [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
v = lambda s: tuple(tuple(int(x) for x in m) for m in re.findall(r"Rev\.(\d+)\.(\d+)", s)); ref = lambda t: "%d:%d" % t
name = lambda s: ref(v(s)[0]) if v(s)[0] == v(s)[1] else ref(v(s)[0]) + "-" + ref(v(s)[1])
rows = {r["decision_id"]: r for r in jl(ROWS)}; order = list(rows); hard = json.loads(HARD.read_text(encoding="utf-8"))
stories = json.loads(STOR.read_text(encoding="utf-8")) if STOR.exists() else {}
cw = jl(BK / "decision_trail/number_crosswalk.v1.jsonl"); first = {}                     # first number -> spans of the first numbering
for part in range(1, 11):
    for r in jl(BK / ("writer_landed/W%d/W%d_rows.jsonl" % (part, part))): first[r["decision_id"]] = r
MODEL = {"W": "the writer of this part (claude-opus-5-5, as ordered)", "L1": "the first reviewer, for literary form (claude-opus-5-5, as ordered)",
 "L1F": "the second reviewer, also for literary form (claude-fable-5-2, as ordered)", "L2": "the Greek reviewer (claude-fable-5-2, as ordered)", "L2O": "the second Greek reviewer (claude-opus-5-5, as ordered)",
 "L3": "the reviewer for allusions, who read the accepted passages (claude-opus-5-5, as ordered)", "PB": "the judge of this part (claude-fable-5-2, as ordered)"}
SEAM = re.compile(r"\b(seams?|boundar\w+|split\w*|merg\w+|join\w*|one row|single row|unit ends|unit begins|move[sd]?|rival|cut)\b", re.I)
load = lambda n: json.loads((L / (n + ".json")).read_text(encoding="utf-8")) if (L / (n + ".json")).exists() else None
SPLIT = {"W3", "W5"}                                                                      # parts whose first-round files use the first numbering
def here(rid, u, firstnum):
    """does a record about row number rid concern the passage u of the present rows? matched by verses, never by the number alone"""
    r = first.get(rid) if firstnum else rows.get(rid)
    if not r: return False
    a, b = v(r["span"]), v(rows[u]["span"]); return a[0] <= b[1] and b[0] <= a[1]
def cut(t, n=420):
    if isinstance(t, (list, tuple)): t = " ".join(str(x).strip() + ("" if str(x).strip()[-1:] in ".!?" else ".") for x in t)   # a list is read as sentences, never printed as program text
    t = " ".join(str(t).split())
    if len(t) <= n: return t
    p = [m.end() for m in re.finditer(r"[.;](?=\s)", t[:n])]; return t[:p[-1]] if p and p[-1] > 80 else t[:n].rsplit(" ", 1)[0] + " …"
def won(k, d):
    """a ruling that gives both cases and the decision, and no separate reason: the case on the side that won, named as that"""
    s = d["decision"].lower(); side = "for_seam" if s.startswith("stands") else "against_seam" if s.startswith("no seam") else None
    if not side: raise SystemExit("REFUSED: %s does not say plainly which side won" % k)
    return "The judge set out both cases; this is the one that prevailed. " + d[side]
# the two runs that read every accepted passage for allusions only; their six remarks were answered by the judge of the whole book
L3 = {x["row_id"]: [] for s_ in "AB" for x in load("lens_L3_" + s_)["findings"]}; L3READ = {}
for s_ in "AB":
    for x in load("lens_L3_" + s_)["findings"]: L3[x["row_id"]].append(x)
    for x in load("lens_L3_" + s_)["rows_checked"]: L3READ[x if isinstance(x, str) else x["row_id"]] = s_
_wbq2 = json.loads((L.parent / "coverage" / "ruling_WBQ2.json").read_text(encoding="utf-8")); L3ANS = {}
for x in _wbq2["answers"][2]["places_tested"]:
    for m in re.finditer(r"(L3-[AB]-\d{3}) (.*?)(?=L3-[AB]-\d{3} |$)", x["note"]): L3ANS[m[1]] = m[2].strip()
assert set(L3ANS) == {x["id"] for v_ in L3.values() for x in v_} and set(L3READ) == set(rows), "the allusion readers' lists do not cover the book"
_IDX = {r["decision_id"]: r for r in map(json.loads, (Path(__file__).resolve().parent.parent / "index/decision_index_Rev.v1.jsonl").read_text(encoding="utf-8").splitlines())}
def _unplaced(u, w):
    """name every record the index could not place, instead of only saying that one exists"""
    if w != "a record that may be about this passage could not be placed with certainty": return w
    U = _IDX[u].get("uncertain_records") or []; assert U, u
    return "the index could not place with certainty %d record%s that may be about this passage: %s" % (len(U), "s"[:len(U) != 1], "; ".join("%s at %s carries the number %s; the index gives as its reason that %s" % (x["file"].replace("sp_durable/", ""), x["at"], x["number"], x["why"]) for x in U))
entries, packets, thin = [], {}, []
for u in order:
    if u not in hard: continue
    R = rows[u]; s = R["span"]; a, b = v(s); part = u.split("-")[0]; fn = part in SPLIT; prev = rows[order[order.index(u) - 1]]["span"] if order.index(u) else None
    ends = {ref(a), ref(b)}; pack = {"span": s, "row": {k: R[k] for k in ("boundary_rationale", "strongest_rejected_alternative", "confidence", "unit_type")}, "findings": [], "rulings": [], "seams": [], "sent_on": []}
    W0 = [r for r in first.values() if r["decision_id"].startswith(part + "-") and v(r["span"])[0] <= b and a <= v(r["span"])[1]]
    alt = R["strongest_rejected_alternative"]; pos = [{"who": MODEL["W"], "view": "Drew %s. Reason given: %s" % (" and ".join(name(r["span"]) for r in W0), cut(W0[0]["boundary_rationale"], 360)), "evidence": "Rev/writer_landed/%s/%s_rows.jsonl" % (part, part)},
        ]
    allf = {}
    for ln in ("L1", "L1F", "L2", "L2O"):
        j = load("lens_%s_%s" % (ln, part)); 
        if not j: continue
        F = [x for x in j["findings"] if here(x["row_id"], u, fn)]; read = [x for x in j["rows_checked"] if here(x["row_id"], u, fn)]
        for x in F: x["evidence"] = x["evidence"] if isinstance(x["evidence"], str) else "; ".join(map(str, x["evidence"])); allf[x["id"]] = (ln, x)
        S = sorted([x for x in F if SEAM.search(x["evidence"]) and x["field"] in ("span", "boundary_rationale", "strongest_rejected_alternative", "confidence", "boundary_evidence_refs")], key=lambda x: (x["field"] != "span", -len(SEAM.findall(x["evidence"]))))
        FN = {"span": "the span", "boundary_rationale": "the reasons", "strongest_rejected_alternative": "the rival", "confidence": "the confidence", "boundary_evidence_refs": "the evidence list", "device_notes": "the notes", "literature_type_guess": "the kind of passage", "observed_substrate_signals": "the signals", "unit_type": "the unit type", "parent_collection": "the parent"}
        each = "; ".join("%s on %s" % (x["id"], FN.get(x["field"], x["field"])) for x in F)
        if S: view = "Raised %d point%s on it: %s. The one that says most about an edge (%s): %s" % (len(F), "s"[:len(F) != 1], each, S[0]["id"], cut(S[0]["evidence"]))
        elif F: view = "Raised %d point%s on it: %s; none speaks of moving an edge. For example (%s): %s" % (len(F), "s"[:len(F) != 1], each, F[0]["id"], cut(F[0]["evidence"], 240))
        elif read: view = "Checked the passage and raised nothing against it."
        else: view = "UNAVAILABLE: no record of this reviewer names the passage."; thin.append((u, ln))
        pos.append({"who": MODEL[ln], "view": view, "evidence": "Rev/review/landed/lens_%s_%s.json" % (ln, part)})
        pack["findings"] += [{"id": x["id"], "lane": ln, "kind": x["kind"], "field": x["field"], "evidence": cut(x["evidence"], 700)} for x in (S or F[:1])]
        pack.setdefault("other_findings", []).extend({"id": x["id"], "kind": x["kind"], "field": x["field"], "evidence": cut(x["evidence"], 170)} for x in F if x not in (S or F[:1]))
    G = L3.get(u, []); f3 = "Rev/review/landed/lens_L3_%s.json" % L3READ[u]; tell = " ".join("%s: %s The judge of the whole book answered: %s" % (x["field"].replace("_", " "), cut(x["evidence"], 260), L3ANS[x["id"]]) for x in G)
    pos.append({"who": MODEL["L3"], "view": "Read the accepted passage for how far its allusions to other books reach. Raised %d point%s, on wording. On %s" % (len(G), "s"[:len(G) != 1], tell) if G else "Read the accepted passage for how far its allusions to other books reach. Raised nothing on it.", "evidence": f3 + ("; Rev/review/coverage/ruling_WBQ2.json" if G else "")})
    pack["findings"] += [{"id": x["id"], "lane": "L3", "kind": x["kind"], "field": x["field"], "evidence": cut(x["evidence"], 700)} for x in G]; pack["l3_answers"] = [{"finding": x["id"], "answer": L3ANS[x["id"]]} for x in G]
    rul, seams, sent, nfix, files = [], [], [], 0, []
    for rn in ("PB_" + part, "PB2_" + part):
        j = load("ruling_" + rn)
        if not j: continue
        files.append("Rev/review/landed/ruling_%s.json" % rn); num = fn and rn.startswith("PB_")
        rul += [dict(x, by=rn) for x in j["rulings"] if x["finding_id"] in allf]
        nfix += sum(here(x["row_id"], u, num) for x in j["corrections_in_order"])
        for k, d in j.items():
            m = re.match(r"(?:seam|merge)_decision_(\d+)[_:](\d+)_+(\d+)[_:](\d+)$", k)
            if not m and "_decision" in k: raise SystemExit("REFUSED: %s in ruling_%s names a boundary this builder can't read" % (k, rn))
            if m:                                                                         # two rulings, two sets of field names: one meaning
                d = {**d, "what_decided_it": d.get("what_decided_it") or d.get("why_this_side_prevailed") or won(k, d), "what_would_change_it": d.get("what_would_change_it") or d.get("what_would_settle_it") or d["would_settle"]}
                x, y = (int(m[1]), int(m[2])), (int(m[3]), int(m[4]))
                if y == a or x == b or (a <= x and y <= b): seams.append((rn, ref(x) + "/" + ref(y), d))
        sent += [dict(x, by=rn) for x in j["for_fable_end_review"] if x["finding_id"] in allf or here(str(x.get("row_id")), u, num)]
    keep = [x for x in rul if SEAM.search(x["reason"]) and re.search(r"\d+:\d+", x["reason"])] or [x for x in rul if re.search(r"\d+:\d+", x["reason"])]
    keep.sort(key=lambda x: -len(SEAM.findall(x["reason"])) - 3 * (allf[x["finding_id"]][1]["field"] == "span")); seams.sort(key=lambda x: x[1].split("/")[1] != ref(a))
    if seams:
        rn, at, d = seams[0]; reason = cut(d["what_decided_it"], 900); reason = reason if re.search(r"\d+:\d+", reason) else "At %s. %s" % (at, reason); dec = "At %s: %s" % (at, cut(d["decision"], 300)); wc = " ".join(cut(x[2]["what_would_change_it"], 400) for x in seams)
    elif keep and re.search("moving the boundary|boundary moved", hard[u]): rn = keep[0]["by"]; reason = cut(keep[0]["reason"], 900); dec = "%s stays as drawn." % name(s); wc = None
    else: rn = None; reason = cut(R["boundary_rationale"], 700); dec = "%s stands as the writer drew it. The judge kept it; no reviewer asked to move it." % name(s); wc = None
    c0 = W0[0]["confidence"]; moved = [name(r["span"]) for r in W0] != [name(s)]
    if not wc: wc = " ".join(dict.fromkeys(cut(x["what_would_settle_it"], 300) for x in sent if x.get("what_would_settle_it"))) or "UNAVAILABLE"
    st = stories.get(s) or {}
    entries.append({"spans": [s], "decision_id": u, "title": "Revelation " + name(s), "listed_because": [_unplaced(u, w) for w in hard[u].split("; ")], "rival": alt, "positions": pos,
      "escalation": ("Sent on to the end review by the judge: " + " ".join(dict.fromkeys(cut(x["what"], 300) for x in sent))) if sent else "Not sent up: the judge of this part settled every point raised on it, and none asked for a ruling above the part." if rul else "Not sent up: no reviewer raised a point on it that needed a judge.",
      "ruling": {"by": MODEL["PB"] if rn else MODEL["W"] + (", kept by " + MODEL["PB"] if files else ""), "decision": dec, "reason": reason, "evidence": files and "; ".join(files) or "Rev/writer_landed/%s/%s_rows.jsonl" % (part, part)},
      "before_after": ("The boundary moved: %s before, %s after." % (" and ".join(name(r["span"]) for r in W0), name(s)) if moved else "No boundary moved: %s before and after." % name(s)) + " Confidence %s before, %s after." % (c0.replace("_", " "), R["confidence"].replace("_", " ")),
      "outcome": ("%d wording correction%s were made in this passage by the judge's orders." % (nfix, "s"[:nfix != 1])).replace("1 wording correction were", "1 wording correction was") if nfix else "Nothing in the passage was changed.",
      "still_open": " ".join(dict.fromkeys(cut(x["what"], 300) for x in sent)) or "Nothing is recorded as open on it.", "would_change_it": wc,
      "story": st.get("story", "PENDING"), "story_by": st.get("by", "PENDING"), "story_date": st.get("date", "PENDING")})
    pack["rulings"] = [{"finding": x["finding_id"], "disposition": x["disposition"], "reason": cut(x["reason"], 700)} for x in keep[:4]]; pack["other_rulings"] = [{"finding": x["finding_id"], "disposition": x["disposition"], "reason": cut(x["reason"], 170)} for x in rul if x not in keep[:4]]; pack["nfix"] = nfix; pack["seams"] = [{"at": x[1], **{k: q for k, q in x[2].items() if k != "findings"}} for x in seams]
    pack["sent_on"] = [cut(x["what"], 400) for x in sent]; pack["before_after"] = entries[-1]["before_after"]; pack["outcome"] = entries[-1]["outcome"]; packets[u] = pack
merged, by_reason = [], {}
for e in entries:
    k = e["ruling"]["reason"]
    if k in by_reason:
        m = by_reason[k]; m["spans"] += e["spans"]; m["decision_id"] += " " + e["decision_id"]; m["title"] += " and " + e["title"].replace("Revelation ", "")
        m["listed_because"] = list(dict.fromkeys(m["listed_because"] + e["listed_because"])); m["before_after"] += " " + e["before_after"]; m["outcome"] += " " + e["outcome"]
        for a_, b_ in zip(m["positions"], e["positions"]): a_["view"] = (a_["view"] if a_["view"].startswith("On ") else "On %s: " % name(m["spans"][0]) + a_["view"]) + " On %s: " % name(e["spans"][0]) + b_["view"]
        for f in ("rival", "escalation", "still_open", "would_change_it"):
            if e[f] not in m[f]: m[f] = e[f] if m[f] in ("UNAVAILABLE", "Nothing is recorded as open on it.") or m[f].startswith("Not sent up") else m[f] if e[f] in ("UNAVAILABLE", "Nothing is recorded as open on it.") or e[f].startswith("Not sent up") else m[f] + " " + e[f]
        if m["story"] == "PENDING": m.update({f: e[f] for f in ("story", "story_by", "story_date")})
    else: by_reason[k] = e; merged.append(e)
entries = merged
_CH = json.loads((BK / "close/reviewed_book_changes.v1.json").read_text(encoding="utf-8"))["changes"]
_C26 = json.loads((BK / "review/coverage/corrections_26.json").read_text(encoding="utf-8"))["corrections"]
_ROWS_BY_SPAN = {r["span"]: r for r in map(json.loads, ROWS.read_text(encoding="utf-8").splitlines())}
_NAME = {"boundary_rationale": "the reasons", "boundary_evidence_refs": "the list of evidence", "strongest_rejected_alternative": "the rival", "device_notes": "the notes", "literature_type_guess": "the title", "confidence": "the confidence", "unit_type": "the type of passage"}
# double quotes are kept for Scripture: a record's own quoted words go in single quotes
sq = lambda t: re.sub(r'[“"]([^“”"]*)[”"]', "\u2018\\1\u2019", t)
for e in entries:
    for f in ("rival", "escalation", "before_after", "outcome", "still_open", "would_change_it"): e[f] = sq(e[f])
    for q in e["positions"]: q["view"] = sq(q["view"])
    for f in ("decision", "reason"): e["ruling"][f] = sq(e["ruling"][f])
rs = collections.Counter(e["ruling"]["reason"] for e in entries)
print("entries", len(entries), "| with a seam decision", sum(bool(p["seams"]) for p in packets.values()), "| reasons under 12 words", sum(len(e["ruling"]["reason"].split()) < 12 for e in entries), "| reasons with no verse", sum(not re.search(r"\d+:\d+", e["ruling"]["reason"]) for e in entries),
  "| shared reasons", {k[:60]: n for k, n in rs.items() if n > 1}, "| would_change_it UNAVAILABLE", sum(e["would_change_it"] == "UNAVAILABLE" for e in entries), "| stories", sum(e["story"] != "PENDING" for e in entries), "| reviewer missing", thin[:8])
NOT = {"my_reading_first": "The reviewers were given the writer's passages and asked to check them, so none of them divided the text alone first, and no agreement between readers can be counted as two finding the same place unaided. The writer did divide the text, but with the plan open: of the 94 breaks inside the book, 37 are the plan's main divisions, 28 more stand in the plan or the instructions as a break or as the edge of a range of verses, 21 are there only as a verse number, and 8 are not named at all (decision_trail/breaks_shown_first.v1.json). What can be compared is each reviewer's objections, which are in positions.",
 "closeness": "No reviewer was asked to say how close a boundary was. The nearest things on record are each passage's confidence and, from part 9 on, the judge's own rating of the evidence in the boundary decisions."}
LATER = json.loads([q for q in (SP / "Rev/fable_end_review/later_rulings.v2.json", Path(__file__).resolve().parent / "later_rulings.v2.json") if q.is_file()][0].read_text(encoding="utf-8"))["rulings"]; nl = 0
for e in entries:                                                                                        # what judges said after the judge of the part ruled; copied by key
    z = [dict(x, passage=d) if " " in e["decision_id"] else x for d in e["decision_id"].split() for x in LATER.get(d, [])]
    e["later_rulings"] = z or "UNAVAILABLE: no judge took this passage up again after the ruling of its part."
    w = [y for x in z if x.get("would_change_it") for y in (x["would_change_it"], x.get("note_by_the_orchestrator")) if y]
    if e["would_change_it"] == "UNAVAILABLE" and w: e["would_change_it"] = list(dict.fromkeys(w)); e["would_change_it_from"] = "the later rulings in this entry"; nl += 1
    for y in [y for y in (e.get("later_rulings") or []) if isinstance(y, dict) and "claude-" in str(y.get("by"))]:   # only judges whose model the record names; a bare correction number is named in the outcome line. record reader 1 (R1-53): a later judge must be named in the ruling and among the positions, not only under What would change it
        if y["by"] not in e["ruling"]["by"]: e["ruling"]["by"] += "; ruled on again later by %s" % y["by"]
        e["positions"].append({"who": y["by"], "view": "Ruled later on %s: %s. %s" % (y["about"], y["decision"], y["why"]), "evidence": y.get("record") or y.get("file") or "the later rulings in this entry"})
print("later rulings on", sum(isinstance(e["later_rulings"], list) for e in entries), "entries; they answer would_change_it for", nl)
# the whole-book judge's view stands beside the others, in its own words, with its own doubt where it wrote one
for e in entries:
    for x in e["later_rulings"] if isinstance(e["later_rulings"], list) else []:
        _wb = [x["why"]] + [y if isinstance(y, str) else " ".join(str(q) for q in (y.values() if isinstance(y, dict) else y)) for y in [x.get("the_judges_own_doubt")] if y]
        if x["by"].startswith("the judge of the whole book") and x["about"] not in e and not any(q["view"].startswith("On %s: " % x["about"]) for q in e["positions"]): e["positions"].append({"who": x["by"], "view": "On %s: " % x["about"] + " ".join(_wb), "evidence": "The record of this ruling: %s" % (x.get("record") or x.get("from"))})
# every question sent to the end review about a passage, looked up by verses in the one list of them (Luke's record had missed questions that name two passages)
_f = [q for q in (SP / "Rev/fable_end_review/routed_items.v1.jsonl", Path(__file__).resolve().parent / "routed_items.try.jsonl") if q.is_file()][0]; ROUTED = [json.loads(l) for l in _f.read_text(encoding="utf-8").splitlines()]; _c = lambda s: tuple(map(int, s.split(":"))); ns = nn = 0
def _rng(s):
    o = []
    for x in re.findall(r"\d{1,2}:\d{1,2}-\d{1,2}:\d{1,2}|\d{1,2}:\d{1,2}(?:-\d{1,2})?(?!\d*:)", s): a, _, b = x.partition("-"); a = _c(a); o.append((a, _c(b) if ":" in b else (a[0], int(b)) if b else a))
    return o
for e in entries:
    sp = [tuple(_c(z.replace("Rev.", "").replace(".", ":")) for z in s.split("-")) for s in e["spans"]]; hit = [y for y in ROUTED if any(a <= q and p <= b for p, q in _rng(y["verses"]) for a, b in sp) or (not y["verses"].strip() and "PB2_" in y.get("ruling", "") and set(re.findall(r"W\d+-\d{3}", y["what"])) & set(e["decision_id"].split()))]   # record reader 2 (R2-50): an item with no verses that names its passages by their final numbers
    e["sent_to_end_review"] = [{"id": y["id"], "verses": y["verses"], "what": y["what"], "from": y["ruling"].split("/")[-1], **({"words_since_reworded": y["words_since_reworded"]} if y.get("words_since_reworded") else {})} for y in hit] or "Nothing about this passage was sent to the end review."; ns += len(hit)
    if hit and e["escalation"].startswith("Not sent up"): e["escalation"] = "Sent on later: the judge of this part sent nothing up on this passage, and %s about it %s sent to the end review afterwards or from a neighbouring passage. See sent_to_end_review." % ("%d questions" % len(hit) if len(hit) > 1 else "one question", "were" if len(hit) > 1 else "was"); nn += 1
    elif hit: e["escalation"] += " All that was sent on about these verses, %d in number, stands in sent_to_end_review." % len(hit)
    if hit and e["still_open"] == "Nothing is recorded as open on it.": e["still_open"] = "What stands in sent_to_end_review."
    for y in hit:
        for z in y.get("words_since_reworded", []): e["still_open"] += " One of these questions repeats the words '%s' (from %s, here without their punctuation). Those words no longer stand in the passage: the whole-book rulings reworded them after the question was written." % ("' and '".join(z["words"]), z["field"])
    if not hit and not e["escalation"].startswith("Not sent up"): raise SystemExit("an entry says 'sent on' and the list has nothing: " + e["decision_id"])
    # Still open, rebuilt after record reader 1: the passage's own open questions, then every question sent on, once each, with what has changed since
    own = []
    for s in e["spans"]:
        r = _ROWS_BY_SPAN[s]
        for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "confidence"):
            for z in re.split(r"(?<=[.;])\s+", str(r.get(f) or "")):
                if re.search(r"open for the end review|stays open|left open|remains open|is open\b|for the end review", z): own.append("In the passage's own words (%s): '%s'" % (_NAME.get(f, f), z.strip()))
    seen, qs = {}, []
    for y in hit:
        k = re.sub(r"W\d+-\d{3}", "#", y["what"]).strip()
        m_ = re.match(r"(W\d+-\d{3}) (\w+):", y["what"]); ch = [c for c in _CH if m_ and c["field"] == m_[2] and c["row_id"] in [_ROWS_BY_SPAN[s]["decision_id"] for s in e["spans"]]]
        if k in seen:
            if m_ and m_[1] not in seen[k]: qs[seen[k][0]] += " (It is also listed under %s, the number the passage bore in the first round.)" % m_[1]; seen[k].append(m_[1])
            continue
        seen[k] = [len(qs)] + ([m_[1]] if m_ else [])
        qs.append("%s (sent on in %s, item %s)%s" % (y["what"].rstrip(". "), y["from"], y["id"], " The whole-book rulings have since changed %s in this passage; the end review still has the question as it was sent." % _NAME.get(m_[2], m_[2]) if ch else ""))
    if own or qs: e["still_open"] = " ".join(list(dict.fromkeys(own)) + qs) + "".join(" One of these questions repeats the words '%s' (from %s, here without their punctuation). Those words no longer stand in the passage: the whole-book rulings reworded them after the question was written." % ("' and '".join(z["words"]), z["field"]) for y in hit for z in y.get("words_since_reworded", []))
print("sent to the end review:", ns, "mentions;", nn, "entries had said 'Not sent up'")
# what changed is measured from the passages themselves: the writer's first draft, the accepted passage and the final one, compared field by field. An earlier count of the judge's orders said "nothing" in 17 entries where something had changed.
_bysp = lambda ps: {r["span"]: r for q in ps for r in map(json.loads, q.read_text(encoding="utf-8").splitlines())}
_A, _B, _F = _bysp([BK / ("writer_landed/W%d/W%d_rows.jsonl" % (k, k)) for k in range(1, 11)]), _bysp([BK / ("review/accepted/W%d_rows.jsonl" % k) for k in range(1, 11)]), _bysp([ROWS]); _NOT = {"decision_id", "writer_decision_id", "chunk_index_in_book", "review_status", "span"}
def _diff(x, y): return ["%s" % _NAME.get(f, f) for f in y if f not in _NOT and x.get(f) != y.get(f)]
_and = lambda z: z[0] if len(z) == 1 else ", ".join(z[:-1]) + " and " + z[-1]
for e in entries:
    o = []
    for s in e["spans"]:
        n = name(s); z = ["%s is a new passage: the writer's first draft had no passage with these limits." % n] if s not in _A else ["In %s, between the writer's first draft and the judge's acceptance, %s changed." % (n, _and(_diff(_A[s], _B[s])))] if _diff(_A[s], _B[s]) else ["In %s nothing changed between the writer's first draft and the judge's acceptance." % n]
        w = _diff(_B[s], _F[s]); ids = sorted({i for c in _CH if c["row_id"] == _F[s]["decision_id"] for i in c["why"]}, key=lambda i: (i[0] != "C", i[0] == "V", len(i), i))
        nn = sorted({c["n"] for c in _C26 if c["row_id"] == _B[s]["decision_id"]})   # record reader 2: the records number corrections as corrections_26.json does; the change table's C numbers differ
        by = [q for q, ok in (("correction%s %s of the whole-book rulings (numbered as in review/coverage/corrections_26.json%s)" % ("s"[:len(nn) != 1], _and([str(n) for n in nn]) if nn else "", ", which gives the number 5 to two different corrections, one in 6:12-6:17 and one in 8:2-8:5" if 5 in nn else ""), bool(nn)),
                              ("the class ruling on wording (%s; review/coverage/ruling_WBC.json and its follow-up)" % "; ".join(x for x in ("classes " + ", ".join(i for i in ids if not i[1:].isdigit()) if any(not i[1:].isdigit() for i in ids) else "", "follow-up item%s %s" % ("s"[:sum(i[0] == "F" and i[1:].isdigit() for i in ids) != 1], ", ".join(i for i in ids if i[0] == "F" and i[1:].isdigit())) if any(i[0] == "F" and i[1:].isdigit() for i in ids) else "") if x), any(not i[1:].isdigit() or (i[0] == "F" and i[1:].isdigit()) for i in ids)),   # record reader 4: F2 and F3 are items of the follow-up ruling
                              ("a rewording that a validator or the fresh reader of the changes asked for (%s; review/coverage/validator_fixes.v%d.json)" % (", ".join(i for i in ids if i[0] == "V" and i[1:].isdigit()), 2 if all(int(i[1:]) <= 5 for i in ids if i[0] == "V" and i[1:].isdigit()) else 3), any(i[0] == "V" and i[1:].isdigit() for i in ids))) if ok]
        z.append(("The later judges' corrections changed %s, by %s; each change is listed for %s in close/reviewed_book_changes.v1.json." % (_and(w), _and(by) if by else "rulings this record does not name", _F[s]["decision_id"])) if w else "The later judges changed nothing in it."); o.append(" ".join(z))
    e["outcome"] = " ".join(o)
    for u in e["decision_id"].split():
        if u in packets: packets[u]["outcome"] = e["outcome"]
OUT.write_text(json.dumps({"schema": "m8.disputes.v1", "book": "Rev", "chunking_version": 1, "rows_sha256": hashlib.sha256(ROWS.read_bytes()).hexdigest(), "not_recorded": NOT, "entries": entries}, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
PACK.write_text(json.dumps(packets, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
