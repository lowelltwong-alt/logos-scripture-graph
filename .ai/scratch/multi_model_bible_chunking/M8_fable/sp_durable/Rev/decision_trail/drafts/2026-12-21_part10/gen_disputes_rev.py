"""Revelation's record of hard decisions, built from the saved rows, reviews and rulings; only stories are written by hand.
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
MODEL = {"W": "the writer of this part (claude-opus-5-5, as ordered)", "L1": "the first reviewer, who read the English and the claims (claude-opus-5-5, as ordered)",
 "L1F": "the second reviewer, on the same questions (claude-fable-5-2, as ordered)", "L2": "the Greek reviewer (claude-fable-5-2, as ordered)", "L2O": "the second Greek reviewer (claude-opus-5-5, as ordered)",
 "PB": "the judge of this part (claude-fable-5-2, as ordered)"}
SEAM = re.compile(r"\b(seams?|boundar\w+|split\w*|merg\w+|join\w*|one row|single row|unit ends|unit begins|move[sd]?|rival|cut)\b", re.I)
load = lambda n: json.loads((L / (n + ".json")).read_text(encoding="utf-8")) if (L / (n + ".json")).exists() else None
SPLIT = {"W3", "W5"}                                                                      # parts whose first-round files use the first numbering
def here(rid, u, firstnum):
    """does a record about row number rid concern the passage u of the present rows? matched by verses, never by the number alone"""
    r = first.get(rid) if firstnum else rows.get(rid)
    if not r: return False
    a, b = v(r["span"]), v(rows[u]["span"]); return a[0] <= b[1] and b[0] <= a[1]
def cut(t, n=420):
    t = " ".join(str(t).split())
    if len(t) <= n: return t
    p = [m.end() for m in re.finditer(r"[.;](?=\s)", t[:n])]; return t[:p[-1]] if p and p[-1] > 80 else t[:n].rsplit(" ", 1)[0] + " …"
def won(k, d):
    """a ruling that gives both cases and the decision, and no separate reason: the case on the side that won, named as that"""
    s = d["decision"].lower(); side = "for_seam" if s.startswith("stands") else "against_seam" if s.startswith("no seam") else None
    if not side: raise SystemExit("REFUSED: %s does not say plainly which side won" % k)
    return "The judge set out both cases; this is the one that prevailed. " + d[side]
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
        if S: view = "Raised %d point%s on it, %d touching the boundary or its reasons. The main one: %s" % (len(F), "s"[:len(F) != 1], len(S), cut(S[0]["evidence"]))
        elif F: view = "Did not ask to move the boundary; raised %d point%s on other wording, for example: %s" % (len(F), "s"[:len(F) != 1], cut(F[0]["evidence"], 240))
        elif read: view = "Checked the passage and raised nothing against it."
        else: view = "UNAVAILABLE: no record of this reviewer names the passage."; thin.append((u, ln))
        pos.append({"who": MODEL[ln], "view": view, "evidence": "Rev/review/landed/lens_%s_%s.json" % (ln, part)})
        pack["findings"] += [{"id": x["id"], "lane": ln, "kind": x["kind"], "field": x["field"], "evidence": cut(x["evidence"], 700)} for x in (S or F[:1])]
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
    entries.append({"spans": [s], "decision_id": u, "title": "Revelation " + name(s), "listed_because": hard[u].split("; "), "rival": cut(alt, 420), "positions": pos,
      "escalation": ("Sent on to the end review by the judge: " + " ".join(dict.fromkeys(cut(x["what"], 300) for x in sent))) if sent else "Not sent up: the judge of this part settled every point raised on it, and none asked for a ruling above the part." if rul else "Not sent up: no reviewer raised a point on it that needed a judge.",
      "ruling": {"by": MODEL["PB"] if rn else MODEL["W"] + (", kept by " + MODEL["PB"] if files else ""), "decision": dec, "reason": reason, "evidence": files and "; ".join(files) or "Rev/writer_landed/%s/%s_rows.jsonl" % (part, part)},
      "before_after": ("The boundary moved: %s before, %s after." % (" and ".join(name(r["span"]) for r in W0), name(s)) if moved else "No boundary moved: %s before and after." % name(s)) + " Confidence %s before, %s after." % (c0.replace("_", " "), R["confidence"].replace("_", " ")),
      "outcome": ("%d wording correction%s were made in this passage by the judge's orders." % (nfix, "s"[:nfix != 1])).replace("1 wording correction were", "1 wording correction was") if nfix else "Nothing in the passage was changed.",
      "still_open": " ".join(dict.fromkeys(cut(x["what"], 300) for x in sent)) or "Nothing is recorded as open on it.", "would_change_it": wc,
      "story": st.get("story", "PENDING"), "story_by": st.get("by", "PENDING"), "story_date": st.get("date", "PENDING")})
    pack["rulings"] = [{"finding": x["finding_id"], "disposition": x["disposition"], "reason": cut(x["reason"], 700)} for x in keep[:4]]; pack["seams"] = [{"at": x[1], **{k: q for k, q in x[2].items() if k != "findings"}} for x in seams]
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
# double quotes are kept for Scripture: a record's own quoted words go in single quotes
sq = lambda t: re.sub(r'[“"]([^“”"]*)[”"]', "\u2018\\1\u2019", t)
for e in entries:
    for f in ("rival", "escalation", "before_after", "outcome", "still_open", "would_change_it"): e[f] = sq(e[f])
    for q in e["positions"]: q["view"] = sq(q["view"])
    for f in ("decision", "reason"): e["ruling"][f] = sq(e["ruling"][f])
rs = collections.Counter(e["ruling"]["reason"] for e in entries)
print("entries", len(entries), "| with a seam decision", sum(bool(p["seams"]) for p in packets.values()), "| reasons under 12 words", sum(len(e["ruling"]["reason"].split()) < 12 for e in entries), "| reasons with no verse", sum(not re.search(r"\d+:\d+", e["ruling"]["reason"]) for e in entries),
  "| shared reasons", {k[:60]: n for k, n in rs.items() if n > 1}, "| would_change_it UNAVAILABLE", sum(e["would_change_it"] == "UNAVAILABLE" for e in entries), "| stories", sum(e["story"] != "PENDING" for e in entries), "| reviewer missing", thin[:8])
NOT = {"my_reading_first": "The reviewers were given the writer's passages and asked to check them, so none of them divided the text alone first. What can be compared is each reviewer's objections, which are in positions.",
 "closeness": "No reviewer was asked to say how close a boundary was. The nearest things on record are each passage's confidence and, from part 9 on, the judge's own rating of the evidence in the boundary decisions."}
OUT.write_text(json.dumps({"schema": "m8.disputes.v1", "book": "Rev", "chunking_version": 1, "rows_sha256": hashlib.sha256(ROWS.read_bytes()).hexdigest(), "not_recorded": NOT, "entries": entries}, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
PACK.write_text(json.dumps(packets, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
