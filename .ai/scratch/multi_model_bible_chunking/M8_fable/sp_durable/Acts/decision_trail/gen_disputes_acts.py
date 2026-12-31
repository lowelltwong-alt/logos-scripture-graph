"""Acts disputes record, adapted from Mark/decision_trail/gen_disputes.py (c2d678097f73) and Matthew's facts/packets split. Every word credited to the writer,
a reader, the judge or a confirm reader is copied by this script from that run's own record; reasons, open points, what would change it and the stories come
from the story writers' files (JSON keyed by decision id: reason, still_open, would_change_it, story, by, date). What nobody recorded is UNAVAILABLE.
Rows 120 and 121 take the Fable judge's own words from decision_trail/ruling/ruling.json.
usage, from sp_durable:
  gen_disputes_acts.py facts TRAIL.txt OUT.json                 (the record fields of every hard decision the check lists under T3)
  gen_disputes_acts.py packets FACTS.json OUTDIR N              (N shares by material, each SHARE_k_facts.md + SHARE_k_ids.json)
  gen_disputes_acts.py packet_one FACTS.json IDS.json OUT.md K N (one share rebuilt from its existing ids list; create-only)
  gen_disputes_acts.py merge FACTS.json STORIES_DIR OUT.json    (disputes.json)"""
import collections, difflib, glob, hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
J = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); L = lambda p: [json.loads(x) for x in Path(p).read_text(encoding="utf-8").split("\n") if x.strip()]  # noqa: E731
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
FINAL, REVIEWED, RUL = "Acts/fix_pass/applied/rows_after_fix_lanes.v3.jsonl", "Acts/review/r1/reviewed_rows.jsonl", "Acts/decision_trail/ruling/ruling.json"
CONF = "Acts/review/confirm.json"  # the joined confirm record: its left_behind says which objections were settled (v2, 2026-12-22: v1 summed both sittings and never said so)
RDF = {"F": "Acts/decision_trail/readers/RF/review_fable.json", "S": "Acts/decision_trail/readers/RS/review_sonnet.json"}
F, S, O = "claude-fable-5-2", "claude-sonnet-5-5", "claude-opus-5-5"; NAME = {"F": "the Fable reader (%s)" % F, "S": "the Sonnet reader (%s)" % S}; SESSION = "the coordinating session (%s)" % O
cv = lambda q: tuple(map(int, q.split(".")[1:])); A = lambda s: cv(s.split("-")[0]); B = lambda s: cv(s.split("-")[-1]); t = lambda v: "%d:%d" % v  # noqa: E731
plain = lambda s: t(A(s)) + ("-" + (str(B(s)[1]) if A(s)[0] == B(s)[0] else t(B(s))) if A(s) != B(s) else "")  # noqa: E731
sv = lambda s: tuple(map(int, s.split("/")[1].split(":")))  # noqa: E731


def sentences(x): return [s for s in re.split(r"(?<=[.;?!)])\s+", x) if s.strip()] if isinstance(x, str) else [y if isinstance(y, str) else json.dumps(y, ensure_ascii=False) for y in x] if isinstance(x, list) else [json.dumps(x, ensure_ascii=False)]


def facts(trail, out):
    R, OLD = L(FINAL), {r["decision_id"]: r for r in L(REVIEWED)}; assert J(RDF["F"])["rows_sha256"] == sha(REVIEWED) == J(RDF["S"])["rows_sha256"]
    RD = {k: {x["decision_id"]: x for x in J(f)["rows"]} for k, f in RDF.items()}
    CUT = {k: {s for f in glob.glob("Acts/decision_trail/readers/R%s/%s*/D*.json" % (k, k)) if re.fullmatch(r"D\d+\.json", Path(f).name) for s in J(f)["seams"]} for k in "FS"}
    UNS = {k: {s for f in glob.glob("Acts/decision_trail/readers/R%s/%s*/D*.json" % (k, k)) if re.fullmatch(r"D\d+\.json", Path(f).name) for s in J(f)["unsure"]} for k in "FS"}
    CF = {f: J(f) for f in sorted(glob.glob("Acts/decision_trail/readers/CR/confirm_*.json"))}
    LB = {}; [LB.setdefault(x["decision_id"], []).append(x) for x in J(CONF)["left_behind"]]
    ru = J(RUL); rl = ru["ruling_before_the_rows"]["rulings"][0]; assert rl["seam"] == "21:39/21:40" and ru["first_division_cuts_the_seam"]["21:39/21:40"] is False
    W = {m[1]: m[2] for m in (re.match(r"UNMET T3: (M8-Acts-\d{3}): no entry \((.*)\)\s*$", l) for l in Path(trail).read_text(encoding="utf-8").split("\n")) if m}
    E = []
    for i, r in enumerate(R):
        k = r["decision_id"]
        if k not in W: continue
        old, lo, hi = OLD[k], A(r["span"]), B(r["span"])
        ed = ([t(B(R[i - 1]["span"])) + "/" + t(lo)] if i else []) + ([t(hi) + "/" + t(A(R[i + 1]["span"]))] if i + 1 < len(R) else [])
        inn = sorted({s for q in "FS" for s in CUT[q] | UNS[q] if lo < sv(s) <= hi}, key=sv)
        pos = [{"who": "the writer (%s)" % O, "view": "%s, confidence %s: %s" % (plain(old["span"]), old["confidence"], old["boundary_rationale"]),
                "evidence": "The best rival, as the writer put it: " + old["strongest_rejected_alternative"], "source": "%s %s" % (REVIEWED, k)}]
        for q in "FS":
            x = RD[q][k]; marks = "; ".join(("drew a break at %s%s" % (s, " and also listed it as unsure" if s in UNS[q] else "")) if s in CUT[q] else ("listed %s as unsure" % s) if s in UNS[q] else ("marked nothing at %s" % s) for s in ed + inn)
            v = "In its own division of the text it %s. Reading our rows it %s %s and called the boundary %s." % (marks, {"keep": "kept", "change": "asked for a change to"}[x["verdict"]], plain(x["span"]), x["closeness"])
            pos.append({"who": NAME[q], "view": v, "evidence": x["note"] or ("Its strongest rival: " + x["strongest_rival"]), "source": "%s %s" % (RDF[q], k)})
        cr = [(f, y) for f, d in CF.items() for y in d["rows"] if y["decision_id"] == k]
        if cr:
            first, fol = [(f, y) for f, y in cr if not f.endswith("_e2.json")], [(f, y) for f, y in cr if f.endswith("_e2.json")]
            cnt = lambda z: ", ".join("%s %d" % q for q in sorted(collections.Counter(y["verdict_as_written"] for _, y in z).items()))  # noqa: E731
            view = "Its verdicts as written: " + cnt(first) + "." + (" At a follow-up sitting on the corrected wording, not told the reasons, it wrote: %s." % cnt(fol) if fol else "")
            for x in LB.get(k, []):
                assert (x["settled"] is True) == bool(fol), (k, x["item"])  # a settled objection must have its follow-up rows, and only a settled one has them
                view += " Its objection on %s was settled: the orchestrator corrected the wording by script and the follow-up sitting accepted the correction." % x["field"] if x["settled"] else \
                        " Its objection on %s was not settled: the coordinating session left the wording as it is and sent the point to the end review." % x["field"]
            ev = " || ".join(y["reason"] for _, y in first if y["verdict_as_written"] == "FLAG") or "It flagged nothing on this passage."
            if fol: ev += " || At the follow-up sitting: " + " || ".join(y["reason"] for _, y in fol)
            pos.append({"who": "the confirm reader (%s), who checked the fields the fix round changed" % S, "view": view, "evidence": ev,
                        "source": ", ".join(sorted({f for f, _ in cr} | ({CONF + " left_behind"} if k in LB else set())))})
        judged = k in ("M8-Acts-120", "M8-Acts-121"); moved = plain(old["span"]) != plain(r["span"])
        if judged:
            pos.append({"who": "the judge (%s)" % F, "view": "Its own first division did not cut at 21:39/21:40 and listed the place as unsure. Its ruling: cut at 21:39/21:40, confidence %s. %s" % (rl["confidence"], rl["ruling_in_plain_words"]),
                        "evidence": rl["decided_by"], "best_case_against": rl["best_case_against"], "why_it_did_not_win": rl["why_it_did_not_win"], "source": RUL})
            esc = "Sent to a judge: the two readers disagreed on 21:39/21:40 (the Fable reader asked to join 21:37-39 and 21:40-22:5; the Sonnet reader kept them), so the boundary went to the Fable judge, which was asked whether the text itself divides at 21:39/21:40 (%s)." % RUL
            ruling = {"by": "the judge (%s)" % F, "decision": "cut at 21:39/21:40, confidence %s; %s stands" % (rl["confidence"], plain(r["span"])), "reason": (rl["ruling_in_plain_words"].rstrip() + " " + rl["decided_by"]) if k.endswith("120") else rl["decided_by"],
                      "reason_written_by": "the judge, in its own words (%s, %s)" % (RUL, "ruling_in_plain_words, then decided_by (the coordinating session's ruling B, 2026-12-22)" if k.endswith("120") else "decided_by")}
        elif k in ("M8-Acts-027", "M8-Acts-028"):
            esc = "Not sent to a judge: both readers asked for the same move (7:1 to open the speech passage), so %s ruled it and the fix lane FX1 made it." % SESSION
            ruling = {"by": "%s, on both readers' request; made by the fix lane FX1 (%s)" % (SESSION, O), "decision": "move the boundary to 6:15/7:1: %s, confidence %s" % (plain(r["span"]), r["confidence"])}
        else:
            esc = "Not sent to a judge: the lean process sends a boundary to the Fable judge only when the two readers disagree on it, and both kept this one."
            if k in ("M8-Acts-112", "M8-Acts-113"): esc += " A reader named a wrong statement of fact in the row; %s had it checked by script and the fix lane FX1 corrected it." % SESSION
            ruling = {"by": "the two readers, %s and %s, each on its own; the writer was %s" % (F, S, O), "decision": "keep %s as the writer divided it, confidence %s" % (plain(r["span"]), r["confidence"])}
        ch = []
        for f in r:
            if f in ("decision_id", "chunk_index_in_book") or old.get(f) == r[f]: continue
            x, y = sentences(old.get(f)), sentences(r[f]); sm = difflib.SequenceMatcher(None, x, y, autojunk=False)
            ch.append({"field": f, "before": [s for g, i1, i2, _, _ in sm.get_opcodes() if g != "equal" for s in x[i1:i2]] or ["(nothing stood here)"],
                       "after": [s for g, _, _, j1, j2 in sm.get_opcodes() if g != "equal" for s in y[j1:j2]] or ["(removed)"]})
        e = {"decision_id": k, "spans": [r["span"]] + ([old["span"]] if moved else []), "passage": plain(r["span"]), "about": r["literature_type_guess"],
             "listed_because": [y[0].upper() + y[1:] for y in W[k].replace(F, "the Fable reader").replace(S, "the Sonnet reader").split("; ")], "positions": pos, "escalation": esc, "ruling": ruling,
             "before_after": {"before": [plain(old["span"])], "after": [plain(r["span"])], "confidence": [old["confidence"], r["confidence"]], "changed": ch} if moved or ch else "Nothing changed.",
             "outcome": "%s stands as one passage, confidence %s%s." % (plain(r["span"]), r["confidence"], "; the boundary moved" if moved else "; its wording was corrected" if ch else "; nothing was changed")}
        if judged: e["still_open"], e["would_change_it"] = rl["still_open"], "In the judge's words: " + rl["what_would_change_it"]
        E.append(e)
    assert len(E) == len(W) == 137, (len(E), len(W))
    Path(out).write_text(json.dumps({"rows_file": FINAL, "rows_sha256": sha(FINAL), "trail": trail, "entries": E}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    print("entries", len(E), "judged", sum("best_case_against" in json.dumps(e) for e in E), "moved", sum(len(e["spans"]) > 1 for e in E), "changed", sum(e["before_after"] != "Nothing changed." for e in E))


def packets(fp, out, n):
    E = J(fp)["entries"]; o = Path(out); o.mkdir(parents=False, exist_ok=False); blocks = []
    for e in E:
        need = "reason, still_open, would_change_it, story" if "still_open" not in e else "reason (the judge's reason is already given; write none), story"
        txt = "## %s | %s | 4 to 8 sentences | write: %s\n\n%s\n" % (e["decision_id"], e["passage"], need, json.dumps({x: e[x] for x in e if x != "decision_id"}, ensure_ascii=False, indent=1))
        blocks.append((e["decision_id"], txt))
    tot = sum(len(b) for _, b in blocks); cut, acc, k, shares = tot / n, 0, 0, [[] for _ in range(n)]
    for d, b in blocks:
        if acc >= cut * (k + 1) and k < n - 1: k += 1
        shares[k].append((d, b)); acc += len(b)
    for k, sh in enumerate(shares, 1):
        (o / ("SHARE_%d_facts.md" % k)).write_text("# Facts for the dispute entries of Acts, share %d of %d: %s to %s\n\n" % (k, n, sh[0][0], sh[-1][0]) + "\n".join(b for _, b in sh), encoding="utf-8", newline="\n")
        (o / ("SHARE_%d_ids.json" % k)).write_text(json.dumps([d for d, _ in sh]) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps([{"share": k, "entries": len(sh), "chars": sum(len(b) for _, b in sh) + 80} for k, sh in enumerate(shares, 1)]))


def packet_one(fp, ids, out, k, n):
    """Rebuild one share from its existing ids list, so no share boundary moves when entry sizes change. Refuses to overwrite."""
    E = {e["decision_id"]: e for e in J(fp)["entries"]}; want = J(ids); bl = []
    for d in want:
        e = E[d]; need = "reason, still_open, would_change_it, story" if "still_open" not in e else "reason (the judge's reason is already given; write none), story"
        bl.append("## %s | %s | 4 to 8 sentences | write: %s\n\n%s\n" % (d, e["passage"], need, json.dumps({x: e[x] for x in e if x != "decision_id"}, ensure_ascii=False, indent=1)))
    with open(out, "x", encoding="utf-8", newline="\n") as fh:
        fh.write("# Facts for the dispute entries of Acts, share %d of %d: %s to %s\n\n" % (k, n, want[0], want[-1]) + "\n".join(bl))
    print(json.dumps({"share": k, "entries": len(want), "chars": sum(len(b) for b in bl) + 80}))


def merge(fp, sd, out):
    fx = J(fp); E = fx["entries"]; ST = {}
    for f in sorted(Path(sd).glob("*.json")):
        for k, v in J(f).items(): assert k not in ST, k; ST[k] = dict(v, _file=f.as_posix())
    assert set(ST) == {e["decision_id"] for e in E}, sorted({e["decision_id"] for e in E} ^ set(ST))
    for e in E:
        s = ST[e["decision_id"]]; assert s["by"] and s["date"], e["decision_id"]
        if "reason" not in e["ruling"]: e["ruling"]["reason"], e["ruling"]["reason_written_by"] = s["reason"], "the story writer (%s), in plain words, from the records on file" % s["by"]
        e.setdefault("still_open", s.get("still_open")); e.setdefault("would_change_it", s.get("would_change_it") or "UNAVAILABLE")
        e["story"], e["story_by"], e["story_date"] = s["story"], s["by"], s["date"]
    doc = {"schema": "m8_disputes.v1", "book": "Acts", "chunking_version": 1, "rows_file": fx["rows_file"], "rows_sha256": fx["rows_sha256"], "generated_by": "Acts/decision_trail/gen_disputes_acts.py",
           "wording_note": "A quotation of a record is copied by script. Reasons (other than the judge's), open points, what would change a decision, and the stories were written by the story writers named in story_by, from the records.", "entries": E}
    Path(out).write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n"); print("entries", len(E))


if __name__ == "__main__":
    a = sys.argv[1:]; {"facts": lambda: facts(a[1], a[2]), "packets": lambda: packets(a[1], a[2], int(a[3])), "packet_one": lambda: packet_one(a[1], a[2], a[3], int(a[4]), int(a[5])), "merge": lambda: merge(a[1], a[2], a[3])}[a[0]]()
