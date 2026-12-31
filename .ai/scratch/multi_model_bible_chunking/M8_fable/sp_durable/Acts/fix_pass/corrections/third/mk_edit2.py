"""R275, point 5: the packet for the outside reader of the nine changed texts, then its brief and launch message, made from E1's filed ones so the fixed parts keep their exact words.
usage (from sp_durable): mk_edit2.py packet STAGE_DIR OUT.md | mk_edit2.py brief PACKET_REL OUTDIR"""
import hashlib, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
H = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
J = lambda p: json.loads(Path(p).read_text(encoding="utf-8"))  # noqa: E731
L = lambda p: [json.loads(x) for x in Path(p).read_text(encoding="utf-8").splitlines() if x.strip()]  # noqa: E731
def packet(stage, out):
    side = (Path(stage) / "side_by_side.md").read_text(encoding="utf-8").split("\n", 2)[2]
    rows = {r["decision_id"]: r for r in L("Acts/fix_pass/applied/rows_after_fix_lanes.v3.jsonl")}; rec = {e["decision_id"]: e for e in J("Acts/disputes.json")["entries"]}
    t = ["# Nine changed texts about Acts 6:8-15 and 7:1-8, with the records behind them", "",
         "A script (settle_r275.py) made these changes. Part 1 is what changed. Part 2 is copied by script from the records, word for word.", "", "# Part 1: the changed texts", "", side.strip().replace("\n## ", "\n\n## "), "", "# Part 2: the records", "", "## A. The passages today", ""]
    t += ["- %s: %s" % (u, rows[u]["span"]) for u in ("M8-Acts-026", "M8-Acts-027", "M8-Acts-028", "M8-Acts-029")]
    t += ["", "## B. The two passages before and after the fix pass (from the entries of the record)", ""] + ["- %s: before %s, after %s. Decided by: %s. Decision: %s" % (u, ", ".join(rec[u]["before_after"]["before"]), ", ".join(rec[u]["before_after"]["after"]), rec[u]["ruling"]["by"], rec[u]["ruling"]["decision"]) for u in ("M8-Acts-027", "M8-Acts-028")]
    fx = next(x for x in L("Acts/fix_pass/landing/FX1/answers.jsonl") if x["way"] == "SPAN")
    b = Path("Acts/fix_pass/tools/BRIEF_FX1.md").read_text(encoding="utf-8"); i = b.index("- **SPAN** (rows 027 and 028)"); j = b.index("\n- **", i + 5) if "\n- **" in b[i + 5:] else b.index("\n\n", i)
    t += ["", "## C. The coordinating session's ruling, as it was given to lane FX1", "", b[i:j].strip(), "", "## D. What lane FX1 answered (the change of the two passages)", "", json.dumps(fx, ensure_ascii=False, indent=1)]
    for k, name, f in (("E", "Fable", "Acts/decision_trail/readers/RF/review_fable.json"), ("F", "Sonnet", "Acts/decision_trail/readers/RS/review_sonnet.json")):
        t += ["", "## %s. The %s reader's own report on the two passages, made before the fix pass" % (k, name), ""]
        t += [json.dumps({q: r[q] for q in ("decision_id", "verdict", "boundary", "closeness", "proposed", "note", "strongest_rival") if q in r}, ensure_ascii=False, indent=1) + "\n" for r in J(f)["rows"] if r["decision_id"] in ("M8-Acts-027", "M8-Acts-028")]
    t += ["", "## G. The items on the end-review list that stay open on this place", ""]
    seen = {}
    for p in sorted(Path("Acts/fable_end_review").glob("routed_items*.jsonl")):
        if ".pre_" in p.name: continue
        for x in L(p):
            if x["id"] in ("Acts-R178-RF-06", "Acts-R178-RS-06", "Acts-R178-RF-08"): seen.setdefault(x["id"], (x.get("what") or x.get("question"), []))[1].extend(x["decision_ids"])
    t += ["- %s (listed under %s): %s" % (i, ", ".join(sorted(set(u))), w) for i, (w, u) in sorted(seen.items())]
    Path(out).write_bytes(("\n".join(t).rstrip() + "\n").encode("utf-8")); print(out, H(out)[:12], Path(out).stat().st_size, "bytes")
def brief(rel, D):
    D = Path(D); B = Path("Acts/review/BRIEF_EDIT_E1.md").read_text(encoding="utf-8"); M = Path("Acts/review/launch_message_EDIT_E1.txt").read_text(encoding="utf-8")
    def one(t, a, b, n=1):
        if t.count(a) != n: sys.exit("REFUSED: %d times: %s" % (t.count(a), a[:80]))
        return t.replace(a, b)
    old_rel, old_sha = "Acts/review/record_check/edit_v1/packet_E1.md", "8b2fc4440280c12475dcb323a93cf0f30ba3c78e7b430f1f1d4ac03a4e7cd4fc"
    B = one(B, "do the corrected texts of the Acts record still read right?", "are nine changed notes in the Acts record right?")
    a = B.index("Acts was divided into passages"); z = B.index("Attempt `acts_edit_E1_a1`"); q = B.index("This is a check of wording only"); e = B.index("This brief is binding.")
    B = B[:a] + "Acts was divided into passages, and a record says why each hard decision was made. Two notes in that record were true before a round of fixes and stayed on the list of open questions after the fixes had settled them. A script has now marked them as settled, and added to three other notes which edge of a passage each earlier reader had called wrong. You check those nine changed texts against the records. You wrote none of it.\n" + B[z:q] + "This is a check of nine texts only: you give no grade, and you don't judge whether a passage is divided well. " + B[e:]
    B = one(B, old_sha, H(rel)); B = one(B, "the 61 changed texts", "the nine changed texts, and the records they speak of")
    a = B.index("For each numbered text"); z = B.index("## THE FILE YOU WRITE")
    B = B[:a] + """For each of the nine numbered texts in Part 1, read OLD and NEW and ask:
1. Is every statement in NEW true by the records in Part 2? Check each verse, each name and each "both". Nothing in NEW may say more than the records say.
2. Is a quotation in NEW word for word what that reader wrote?
3. Does NEW leave the right questions open? It may call a question settled only where the fix pass answered it.
4. Is each sentence whole and easy to follow, and does each "it" or "this" point at the right thing? Does NEW contradict itself?
5. Has anything in OLD been lost that a later reader would need?
Report only what is wrong. Do not ask for a change of taste or for more detail.

""" + B[z:]
    B = one(B, '"kind": "broken | points_wrong | bad_join | contradiction | repeat"', '"kind": "not_true | says_too_much | misquoted | wrongly_settled | broken | points_wrong | contradiction | lost"')
    B = one(B, '"decision_id": "<id>"', '"decision_id": "<the passage id in the heading>"'); B = one(B, '"texts_read": 0,\n', '"texts_read": 0, "checked": ["<for each of the nine texts, one line: its number, and the letters of Part 2 that bear it out>"],\n')
    B = one(B, "Leave the marks `<<` and `>>` out of `text`, `old` and `new`. ", ""); B = one(B, "No fault found is a good answer; so is a long list.", "No fault found is a good answer; so is a list of them.")
    M = one(M, "checking the wording of 61 corrected texts in the saved record", "checking nine changed notes in the saved record")
    sw = lambda s: s.replace("edit_v1/packet_E1", "edit_v2/packet_E2").replace("edit_v1\\packet_E1", "edit_v2\\packet_E2").replace("EDIT_E1", "EDIT_E2").replace("edit_E1", "edit_E2").replace("edit_check_E1", "edit_check_E2")  # noqa: E731
    B, M = sw(B), sw(M)
    for d in re.findall(r"`SP\\([^`]+)` \| `([0-9a-f]{64})`", B):
        if H(d[0].replace("\\", "/")) != d[1]: sys.exit("REFUSED: pin of %s" % d[0])
    if "E1" in B.replace("E-13", "") or "61" in M.split("BRIEF:")[0]: sys.exit("REFUSED: a trace of E1 is left: " + str([B[max(0, m.start() - 30):m.end() + 20] for m in re.finditer("E1", B)][:3]))
    f = D / "BRIEF_EDIT_E2.md"; f.write_bytes(B.encode("utf-8")); m0 = re.search(r"(BRIEF_EDIT_E2\.md sha256 )[0-9a-f]{64}", M); M = M.replace(m0[0], m0[1] + H(f))
    g = D / "launch_message_EDIT_E2.txt"; g.write_bytes(M.encode("utf-8")); print(f.name, H(f)[:12], len(B), g.name, H(g)[:12], len(M))
{"packet": packet, "brief": brief}[sys.argv[1]](*sys.argv[2:])
