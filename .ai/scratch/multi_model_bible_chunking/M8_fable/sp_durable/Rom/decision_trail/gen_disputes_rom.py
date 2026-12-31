#!/usr/bin/env python3
"""Romans' record of hard decisions in the form every book uses (disputes.json, and the words two editions parse differently).

Built from what exists: the 28 full entries of Rom/deliverables/disputes/disputes_data.v1.jsonl, read by a fresh reader and corrected,
and Rom/decision_trail/disputes_authored.v1.json, which holds the 16 stories that were missing and the judgement on each parsed word. One entry may cover
several passages (`spans`). An entry's text is the checked text, with its source numbers moved to `evidence`, a
ruling's own words in single quotes, so that double quotes hold Scripture, and the verses quoted in a story changed from the first lane's
own translation to the World English Bible; `quotation_changes` lists each of those.
The 44 entries were written for 86 passages. On 2026-12-22 Lowell joined two pairs of them, so there are 84. The old entries stay as they were, with
the verses they were written for, and say what came later; two dated entries for the joined passages stand before them (owner_entries.v1.json).
usage (from SP): gen_disputes_rom.py --write | --check     WRITE SITES: Rom/disputes.json, Rom/decision_trail/greek_disagreements.v1.json"""
import hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True
BK = Path(__file__).resolve().parents[1]; DT = BK / "decision_trail"; sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
ROWS, DATA, AUTH, PAIRS = BK / "rows_v1_final.jsonl", DT / "disputes_data_before_the_joins.v1.jsonl", DT / "disputes_authored.v1.json", DT / "parse_pairs_input.v1.json"
OUT, OUTG = BK / "disputes.json", DT / "greek_disagreements.v1.json"
W, L1, L2, J = ("the writer of this part (claude-opus-5-5, as ordered)", "the first reviewer (claude-opus-5-5, as ordered)", "the second reviewer, who read the Greek (claude-fable-5-2, as ordered)", "the judge of this part (claude-fable-5-2, as ordered)")
v = lambda s: tuple(int(x) for x in re.findall(r"\d+", s)[-2:]); jl = lambda p: [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
text = lambda p: re.sub(r"\s*\[\d+\]", "", " ".join(p["paragraphs"])); ev = lambda p, d: sorted({"Rom/" + q["path"] for q in p["quotes"]}) or d
single = lambda t: re.sub("“([^”]*)”", "‘\\1’", t)
def why(r, moved):
    out = ["confidence %s" % r["confidence"]] if r["confidence"] in ("low", "medium_low") else []
    return out + (["the boundary moved"] if moved else [])
CORR, OWNER = DT / "record_corrections.v1.json", DT / "owner_entries.v1.json"
def put(root, field, old, new, name):
    """One change made after the reader read the record. The old text must be there exactly once; null means: add at the end."""
    *up, last = [int(x) if x.isdigit() else x for x in field.split("/")]; o = root
    for k in up: o = o[k]
    if old is None and last == "reason_written_by" and last not in o: o[last] = new  # the one key a correction may add
    elif old is None: assert isinstance(o[last], str) and new not in o[last], name; o[last] = o[last].rstrip() + " " + new
    else: assert o[last].count(old) == 1, (name, field, o[last].count(old)); o[last] = o[last].replace(old, new)
def owner_entries(doc, now):
    """The entries for the passages Lowell joined, put in before the older entries on the same verses. Nothing in an older entry is changed but one sentence added to `still_open`."""
    own = json.loads(OWNER.read_text(encoding="utf-8")); doc["not_recorded"]["my_reading_first"] += " Added on 2026-12-22: these counts are of the 85 boundaries as they were. " + own["counts_after_the_joins"]; dec = {d["place"]: d for d in json.loads((DT / "owner_decisions.v1.json").read_text(encoding="utf-8"))["decisions"]}; E = doc["entries"]
    for o in own["entries"]:
        d = dec[o["place"]]; s = o["spans"][0]; r = next(x for x in now if x["span"] == s); a = s.replace("Rom.", "").replace(".", ":"); assert r["decision_id"] == o["decision_id"] and d["passage_now"] == s
        was = [x.split()[1].replace("Rom.", "").replace(".", ":") for x in d["made_from"]]; before = [e for e in E if e["decision_id"] in o["earlier"] and set(e["spans"]) & {x.split()[1] for x in d["made_from"]}]; assert len(before) == len(o["earlier"])
        for e in before:
            e["later"] = {"date": d["date"], "by": d["by"], "decision": d["decision"], "entry": "Romans %s" % a}
            e["still_open"] = e["still_open"].rstrip() + " Added on %s: %s %s" % (d["date"], "Lowell has now decided it." if d["by"] == "Lowell" else "", d["decision"])
        n = {"spans": o["spans"], "decision_id": o["decision_id"], "title": "Romans %s" % a, "listed_because": ["%s: %s" % (s, w) for w in why(r, True)] + ["Lowell decided it"], "rival": " Or: ".join(d["rivals"]), "positions": o["positions"], "escalation": o["escalation"],
             "ruling": {"by": d["by"], "decision": d["decision"], "reason": d["reason"], "evidence": "Rom/decision_trail/owner_decisions.v1.json; Rom/owner_inputs/owner_words_2026-12-22.md"}, "before_after": "Before: %s. After: %s." % (" and ".join(was), a),
             "outcome": "The boundary moved. %s What it settles: %s How sure: %s" % (d["decision"], d["disagreement_settled"], d["how_sure"]), "still_open": o["still_open"], "would_change_it": d["would_change_it"], "story": o["story"], "story_by": own["written_by"], "story_date": own["date"], "earlier_entries": [e["title"] for e in before]}
        E.insert(min(E.index(e) for e in before), n); doc["still_open"].append("%s: %s" % (n["title"], n["still_open"]))
def build():
    now, rows = jl(ROWS), json.loads(OWNER.read_text(encoding="utf-8"))["passages_before"]["rows"]; span = {x["span"]: x for x in rows}; ends = {x["span"]: (v(x["span"].split("-")[0]), v(x["span"].split("-")[-1])) for x in rows}; out, A = [], json.loads(AUTH.read_text(encoding="utf-8"))
    for d in jl(DATA):
        if d["kind"] != "full": continue
        P, hit = d["parts"], []
        for s, (a, b) in ends.items():
            for x, y in (tuple(v(t) for t in q.split("/")) for q in d["seams"]):
                if (y == a or x == b or (a <= x and y <= b)) and s not in hit: hit.append(s)
        chg = text(P["change"]); moved = chg.startswith("Before:"); part = sorted({"W" + f["finding"].split("-W")[1][0] for f in d["findings"]}); D = lambda k: ["Rom/review/landed/%s_%s.json" % (k, p) for p in part]
        pos = [{"who": W, "view": text(P["writer"]), "evidence": ev(P["writer"], ["Rom/writer/%s_rows.jsonl" % p for p in part])}]
        for t, who, k in (("claude-opus", L1, "lens_L1"), ("claude-fable", L2, "lens_L2")):
            g = [p for p in P["objections"]["paragraphs"] if t in p]
            if g: pos.append({"who": who, "view": re.sub(r"\s*\[\d+\]", "", " ".join(g)), "evidence": D(k)})
        rest = [p for p in P["objections"]["paragraphs"] if "claude-" not in p]
        if rest: pos.append({"who": "a reviewer, continuing one of the objections above (claude-opus-5-5 or claude-fable-5-2, as ordered; the entry names which)", "view": re.sub(r"\s*\[\d+\]", "", " ".join(rest)), "evidence": D("lens_L1") + D("lens_L2")})
        out.append({"spans": hit, "decision_id": next((span[s]["decision_id"] for s in hit if why(span[s], moved)), span[hit[0]]["decision_id"]), "title": d["title"], "seams": d["seams"], "from_entry": d["entry_id"], "listed_because": sorted({"%s: %s" % (s, w) for s in hit for w in why(span[s], moved)} | {"a reviewer questioned the boundary or the reasons given for it"}),
            "rival": d["rival_text"], "positions": pos, "escalation": text(P["escalation"]), "ruling": {"by": "the judges named in the reason (claude-fable-5-2, as ordered)", "decision": re.split(r"(?<=[a-z\d)])\. (?=[A-Z])", chg)[0].rstrip(".") + ".", "reason": single(text(P["ruling"])), "evidence": ev(P["ruling"], D("ruling_PB"))},
            "before_after": chg, "outcome": ("The boundary moved. " if moved else "The boundary did not move. ") + chg, "still_open": text(P["open"]), "would_change_it": "UNAVAILABLE", "story": d["story"], "story_by": "the lane that wrote Romans' disputes record (claude-opus-5-5), corrected after a fresh reader", "story_date": "2026-12-14", **({"marked_thin": d["thin"]} if d["thin"] else {})})
    ids = {x["decision_id"][-6:]: x for x in rows}
    for s in A["entries"]:
        r = ids[s["id"]]; S = s["sources"]; pos = [{"who": W, "view": s["writer"], "evidence": [S["writer"], S["final"]]}]
        for t in s["reviewers"]:
            k, view = t.split(": ", 1); pos.append({"who": {"L1": L1, "L2": L2, "CLOSE": "a reader at the close (claude-opus-5-5, as ordered)"}[k], "view": view, "evidence": [S[k]]})
        a = r["span"].replace("Rom.", "").replace(".", ":"); sent = "final review" in s["escalation"] or "end review" in s["escalation"]
        out.append({"spans": [r["span"]], "decision_id": r["decision_id"], "title": "Romans %s" % a, "listed_because": ["%s: %s" % (r["span"], w) for w in why(r, False)] + (["only a wording question, sent to the end review"] if s.get("wording_only") else ["a question about it was sent to the end review"] if sent else []) + ["a review record on it uses a word for moving or splitting; read in full, no one asked to move the boundary"] * (s["id"] in ("W1-004", "W2-003", "W2-007", "W3-012", "W4-001", "W5-002", "W6-004")),
            "rival": s["rival"], "positions": pos, "escalation": s["escalation"], "ruling": {"by": "the writer (claude-opus-5-5, as ordered), kept by the judge of this part (claude-fable-5-2, as ordered)" + ("; the wording question has no ruling yet" if s.get("wording_only") else ""), "decision": "%s stays as the writer drew it." % a, "reason": s["judge"], "evidence": [S["judge"]] + [S[k] for k in ("judge_2", "plan") if k in S]},
            "before_after": "No boundary moved: %s before and after." % a, "outcome": "The boundary did not move; only wording, or the grade, was corrected where the positions say so.", "still_open": s["still_open"], "would_change_it": s["would_change_it"], "story": s["story"], "story_by": A["written_by"], "story_date": A["date"]})
    n = 0
    for e in out:
        for c in A["quotation_changes"]:
            if e.get("from_entry") == c["entry"] and c["old"] in e["story"]: e["story"] = e["story"].replace(c["old"], c["new"]); n += 1
        if e.get("from_entry") in A["open_question_changes"]:
            c = A["open_question_changes"][e["from_entry"]]; assert e["still_open"].count(c["old"]) == 1, e["from_entry"]; e["still_open"] = e["still_open"].replace(c["old"], c["new"])
        for a, b in (("“", "‘"), ("”", "’")): e["ruling"]["reason"] = e["ruling"]["reason"].replace(a, b)
        if e.get("from_entry"): e["ruling"]["reason"] = re.sub(r'"([^"]*)"', r"‘\1’", e["ruling"]["reason"])
        if not re.search(r"\d+:\d+", e["ruling"]["reason"]): e["ruling"]["reason"] = "On the break at %s: %s" % (" and ".join(e["seams"]), e["ruling"]["reason"])
        for q in e["positions"] + [e["ruling"]]: q["evidence"] = "; ".join(q["evidence"])
    assert n == len(A["quotation_changes"]), n
    out.sort(key=lambda e: v(e["spans"][0].split("-")[0])); rs = sha(ROWS)
    C = json.loads(CORR.read_text(encoding="utf-8"))["corrections"]; by = {e["decision_id"]: e for e in out}
    for c in C:
        if c.get("entry"): put(by[c["entry"]], c["field"], c["old"], c["new"], c["finding"])
    doc = {"schema": "m8_disputes.v1", "book": "Rom", "chunking_version": 1, "rows_sha256": rs, "records": {p.relative_to(BK.parent).as_posix(): sha(p) for p in (DATA, AUTH, CORR, OWNER, DT / "owner_decisions.v1.json")}, "conventions": A["quotation_rule"] + " Models are given as ordered. One entry may cover several passages.",
        "not_recorded": A["not_recorded"], "quotation_changes": A["quotation_changes"],
        "still_open": ["%s: %s" % (e["title"], e["still_open"]) for e in out if not e["still_open"].startswith("Nothing")], "entries": out}
    pj = json.loads(PAIRS.read_text(encoding="utf-8")); assert pj["rows_sha256"] == rs
    for p in pj["pairs"]: p["boundary_rests_on_it"] = A["parse_judgements"][p["verse"].replace("Rom.", "").replace(".", ":")]
    G = {"schema": "m8_parse_disagreements.v1", "book": "Rom", "chunking_version": 1, "rows_sha256": rs, "judged_by": A["written_by"], "date": A["date"], "input": {PAIRS.relative_to(BK.parent).as_posix(): sha(PAIRS)}, "not_compared": "Words that stand in only one edition, names for the part of speech that differ only between the two sources, and values that only one source gives. Their counts are in left_out.", "left_out": pj["left_out"], "pairs": pj["pairs"]}
    for c in C:
        if not c.get("entry") and not c.get("after_owner"): put(G if c.get("file") else doc, c["field"], c["old"], c["new"], c["finding"])
    owner_entries(doc, now)
    late = [c for c in C if c.get("after_owner")]  # changes in the entries of the joined passages, or in words the joins added; found by title, because the entry for 9:19-29 and the older one for 9:19-24 share an id
    for c in late:
        e = [e for e in doc["entries"] if e["title"] == c["title"]]; assert len(e) == 1, c["title"]; put(e[0], c["field"], c["old"], c["new"], c["finding"])
    for d in json.loads(OWNER.read_text(encoding="utf-8"))["entries"]:
        t = "Romans " + d["spans"][0].replace("Rom.", "").replace(".", ":"); e = [e for e in doc["entries"] if e["title"] == t]; i = [i for i, s in enumerate(doc["still_open"]) if s.startswith(t + ": ")]; assert len(e) == len(i) == 1, t; doc["still_open"][i[0]] = "%s: %s" % (t, e[0]["still_open"])
    f = lambda o: (json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8"); return {OUT: f(doc), OUTG: f(G)}, out
if __name__ == "__main__":
    B, E = build()
    if sys.argv[1:] == ["--check"]: print({p.name: "MATCH" if p.is_file() and p.read_bytes() == b else "DIFFERS" for p, b in B.items()})
    elif sys.argv[1:] == ["--write"]:
        for p, b in B.items(): p.write_bytes(b); print(p.name, hashlib.sha256(b).hexdigest()[:12], len(b))
        print(len(E), "entries")
