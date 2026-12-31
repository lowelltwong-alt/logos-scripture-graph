import json, os, re, hashlib, sys
OUT = os.path.dirname(os.path.abspath(__file__)); MIR = os.path.join(OUT, "mirror")
sys.path.insert(0, MIR); import rev_lib
web, _ = rev_lib.load_verse_maps()
d = json.load(open(os.path.join(OUT, "fu1_diff.json"), encoding="utf-8"))
ATT = "rev_close_webfix_confirm_wc1_a1"; MODEL = "claude-fable-5-2"
ids = {83: ("W9-006", "V6", "Rev.20.11-Rev.20.15", "four"), 85: ("W9-008", "V7", "Rev.21.5-Rev.21.8", "two")}
WORDS = {83: "each one according to his works", 85: "I will give him these things"}
assert d["differing_lines_pre_vs_inforce"] == [83, 85]
listed, per = [], []
for row in d["rows"]:
    ln = row["line"]; rid, vid, verses, nword = ids[ln]
    assert row["decision_id"] == rid and row["changed_fields"] == ["device_notes"] and row["keys_same"] and row["raw_swap_ok"]
    for s in row["spans_pre_to_inforce"]:
        listed.append({"row": rid, "line": ln, "field": "device_notes", "op": s["tag"], "old": s["old"], "new": s["new"], "old_at": s["old_at"], "new_at": s["new_at"]})
    assert len(row["dep_hits"]) == 1
    h = row["dep_hits"][0]; dl = h["disclosure_line"]; ref = h["small"]["ref"]; new = row["full_new"]; w = WORDS[ln]
    assert dl.count("'" + w + "'") == 1
    transformed = dl.replace("'" + w + "'", "\u201c" + w + "\u201d (web:" + ref + ")")
    label_start = "The %s sentences before this one are the %s disclosure line of rev_web_departures.v1.json, copied whole (EXTRACTED) except for its quotation marks: there the WEB words stand in straight quotation marks, and here in curly double quotes with their verse cited, as the quotation convention requires (%s)." % (nword, ref.replace("Rev.", "").replace(".", ":"), vid)
    m = {
     "disclosure_entry": {"path": h["path"], "ref": ref},
     "disclosure_line_bytes_in_row": {"before_any_fix": h["in_pre"], "confirmed_book": h["in_confirmed"], "book_in_force": h["in_new"]},
     "line_with_only_quote_marks_swapped_and_ref_added_occurs_in_row": new.count(transformed),
     "label_sentence_follows_that_text_directly": new.count(transformed + " " + label_start) == 1,
     "sentences_in_disclosure_line": len(re.findall(r"[.](?: |$)", dl)), "label_says": nword,
     "straight_marks_in_line_are": "U+0027 x%d around the WEB words" % dl.count("'"),
     "other_curly_or_straight_double_quotes_in_line": sum(dl.count(c) for c in "\"\u201c\u201d"),
     "web_words_exact_in_cited_verse": w in web[ref]["text"], "entry_ref_equals_cited_ref": ("(web:" + ref + ")") in transformed,
     "only_changed_field": "device_notes", "pre_raw_line_with_field_swapped_equals_in_force_raw_line": True,
     "spans_confirmed_to_in_force": row["spans_confirmed_to_inforce"]}
    n_ok = {"four": 4, "two": 2}[nword] == m["sentences_in_disclosure_line"]
    ok = m["line_with_only_quote_marks_swapped_and_ref_added_occurs_in_row"] == 1 and m["label_sentence_follows_that_text_directly"] and n_ok and m["web_words_exact_in_cited_verse"] and dl.count("'") == 2 and m["other_curly_or_straight_double_quotes_in_line"] == 0
    m["sentence_count_matches_label"] = n_ok
    per.append({"id": vid, "row": rid, "verses": verses, "verdict": "holds" if ok else "refuted", "measured": m})
    print(vid, "holds" if ok else "refuted", {k: v for k, v in m.items() if k not in ("spans_confirmed_to_in_force",)})
o = d["member"]["in_force"]["out"]; fl = {83: [], 85: []}
for f in o["flags"]: fl[83 if f["path"].startswith("[0]") else 85].append({"issue": f.get("issue", "verbatim miss near ref"), "quote": f.get("quote")})
prev = json.load(open(os.path.join(OUT, "confirm_WC1.json"), encoding="utf-8"))
verdict = "CONFIRMED" if all(p["verdict"] == "holds" for p in per) else "REFUTED"
doc = {"attempt_id": ATT, "lane": "WC1", "model": MODEL, "book": "Rev", "step": "the one blind confirm of a late byte fix, OW-40 (follow-up, same lane)",
 "rows_files": [{"path": p["path"], "sha256": p["sha256"]} for p in d["pins"][:3]],
 "other_inputs_measured": [{"path": d["pins"][3]["path"], "sha256": d["pins"][3]["sha256"]}] + prev["other_inputs_measured"],
 "diff": {"against": "the book before any fix (pre_b93d26f176a2)", "listed": listed, "unlisted": [], "byte_differing_lines_of_95": d["differing_lines_pre_vs_inforce"], "byte_differing_lines_confirmed_vs_in_force": d["differing_lines_confirmed_vs_inforce"]},
 "per_change": per,
 "member_flags": {"how_run": "as before: pinned check_web_quotes.py run in OUT\\mirror on a two-row extract (book lines 83 and 85) with the LANE-AUTHORED rev_lib shim; rev_lib.py is still not pinned to this lane.",
   "before": prev["member_flags"]["before"], "after_first_fix": prev["member_flags"]["after"],
   "in_force": {"status": o["status"], "exit": d["member"]["in_force"]["exit"], "flag_count": o["flag_count"], "quotes_checked": o["quotes_checked"], "neighbor_only_warn_count": o["neighbor_only_warn_count"], "line_83": fl[83], "line_85": fl[85]}},
 "verdict": verdict,
 "unresolved_uncertainty": [
  {"what": "The label opens 'except for its quotation marks' while the row differs from the line in two ways: the quotation marks and an added ' (web:Rev.C.V)'. The clause after the colon names both ('in curly double quotes with their verse cited'). I read the sentence as a whole and judge it true; a stricter reader could want 'and the added citation' in the opening words.", "why_it_matters": "OW-18 wording; a boss call, not a byte error."},
  {"what": "The label ends '(V6)' and '(V7)'. Those are this lane's per_change ids; nothing pinned to this lane defines them for a reader of the book.", "why_it_matters": "A reader of the row cannot resolve the tag from the row alone."},
  {"what": "The member was again run with a lane-written rev_lib shim, not the campaign's rev_lib.py. e15a, e15b and e15d do not call rev_lib; a6 and the verbatim arm do.", "why_it_matters": "The GREEN for those two arms is shim-dependent; a real-suite run would settle it."}],
 "what_i_did_not_check": ["any row other than lines 83 and 85 beyond byte-equality of all 95 lines", "the unchanged text of the two rows", "entries of rev_web_departures.v1.json other than the two whose disclosure_line holds the WEB words", "rev_lib.py and Rev_sbl.txt (not pinned)", "the next sentence's claim about 'the person and number labels in that line' (unchanged text)", "the reasons for the change beyond what the coordinator's follow-up stated"]}
json.dump(doc, open(os.path.join(OUT, "confirm_WC1_followup.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
i = doc["member_flags"]["in_force"]
fm = ["# WC1 follow-up final message (attempt %s, %s)" % (ATT, MODEL),
 "Verdict: %s. All four digests matched. Against the book before any fix, lines 83 and 85 are the only differing lines of 95 and only `device_notes` changed; against the book I confirmed, the only new span in each row is one insertion in the label sentence. Unlisted differences: none." % verdict,
 "V6 (W9-006): %s. departure_list[7] (ref Rev.20.13) is four sentences; it stood in the row byte for byte before any fix and no longer does. With its two U+0027 marks swapped for curly double quotes and ' (web:Rev.20.13)' added, it equals the row's four sentences exactly, and the label follows directly." % per[0]["verdict"],
 "V7 (W9-008): %s. departure_list[8] (ref Rev.21.7) is two sentences; the same test passes with ' (web:Rev.21.7)'. The three Greek de-quotings and the WEB re-quoting are as confirmed before." % per[1]["verdict"],
 "Label wording: 'copied whole (EXTRACTED) except for its quotation marks: there ... straight quotation marks, and here in curly double quotes with their verse cited' is true of the bytes: those are the only differences, and the sentence counts ('four', 'two') are right.",
 "Member on lines 83 and 85 of the book in force: 0 and 0 flags, GREEN, 2 quotes checked, 0 warns (before any fix: 1 and 4). Same caveat: run with the lane's rev_lib shim.",
 "For the boss: the label's opening names only quotation marks, the added citation is disclosed after the colon; and the tags '(V6)'/'(V7)' are not defined in the row.",
 "I ran no listing and no glob, in or outside my mirror. No git, no receipt, no registry, no write outside OUT."]
assert len(fm) <= 10
open(os.path.join(OUT, "final_message_followup.md"), "w", encoding="utf-8", newline="\n").write("\n".join(fm) + "\n")
sha = lambda n: hashlib.sha256(open(os.path.join(OUT, n), "rb").read()).hexdigest()
delta = {"schema": "m8_review_delta.v1", "reviewer_id": "WC1", "execution_id": ATT, "input_identities": {os.path.basename(p["path"]): p["sha256"] for p in d["pins"]},
 "previous": {"filename": "delta_001_WC1.json", "sha256": sha("delta_001_WC1.json")}, "completed_units": [{"id": "V6-followup", "evidence": per[0]}, {"id": "V7-followup", "evidence": per[1]}],
 "next_cursor": None, "pending_checks": [], "status": "ready_for_final_check", "accepted": False}
json.dump(delta, open(os.path.join(OUT, "delta_002_WC1.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
for n in ("confirm_WC1_followup.json", "final_message_followup.md", "delta_002_WC1.json", "confirm_WC1.json", "final_message.md"): print(n, sha(n))
print(verdict)
