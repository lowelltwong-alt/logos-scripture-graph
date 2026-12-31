import json, os, hashlib
OUT = os.path.dirname(os.path.abspath(__file__))
d1 = json.load(open(os.path.join(OUT, "step1_diff.json"), encoding="utf-8"))
d2 = json.load(open(os.path.join(OUT, "step2_witness.json"), encoding="utf-8"))
ATT = "rev_close_webfix_confirm_wc1_a1"; MODEL = "claude-fable-5-2"
ids = {83: ("W9-006", "V6", "Rev.20.11-Rev.20.15"), 85: ("W9-008", "V7", "Rev.21.5-Rev.21.8")}
listed = []
for row in d1["rows"]:
    for sp in row["spans"]:
        listed.append({"row": ids[row["line"]][0], "line": row["line"], "field": sp["field"], "op": sp["tag"], "old": sp["old"], "new": sp["new"], "old_at": sp["old_at"], "new_at": sp["new_at"], "context_before": sp["ctx_before"][-40:], "context_after": sp["ctx_after"][:40]})
unlisted = []
assert d1["differing_lines"] == [83, 85]
for row in d1["rows"]:
    assert row["changed_fields"] == ["device_notes"] and row["keys_same"]
per = []
for r in d2["rows"]:
    assert r["spans_rebuild_equals_new"] and r["raw_line_swap_equals_post"]
    ok = all(c["exact_substring_of_cited_verse"] for c in r["checks"]) and all(c.get("old_had", True) for c in r["checks"])
    per.append({"id": ids[r["line"]][1], "row": ids[r["line"]][0], "verses": ids[r["line"]][2], "verdict": "holds" if ok else "refuted",
                "measured": {"only_changed_field": "device_notes", "spans_applied_to_old_equal_new": True, "pre_raw_line_with_field_swapped_equals_post_raw_line": True,
                             "curly_double_open_close_counts": r["curly_counts"], "witness_checks": [{k: v for k, v in c.items() if k != "verse_text"} for c in r["checks"]],
                             "web_verse_text_sliced": {c["ref"]: c["verse_text"] for c in r["checks"] if c["kind"] == "web"}}})
def flags(tag):
    o = d2["member"][tag]["out"]; m = {83: [], 85: []}
    for f in o["flags"]:
        m[83 if f["path"].startswith("[0]") else 85].append({"field": f["path"].split(".", 1)[1], "issue": f.get("issue", "verbatim miss near ref"), "quote": f.get("quote")})
    return {"status": o["status"], "exit": d2["member"][tag]["exit"], "flag_count": o["flag_count"], "quotes_checked": o["quotes_checked"], "neighbor_only_warn_count": o["neighbor_only_warn_count"], "line_83": m[83], "line_85": m[85]}
verdict = "CONFIRMED" if all(p["verdict"] == "holds" for p in per) and not unlisted else "REFUTED"
doc = {"attempt_id": ATT, "lane": "WC1", "model": MODEL, "book": "Rev", "step": "the one blind confirm of a late byte fix, OW-40",
 "rows_files": [{"path": p["path"], "sha256": p["sha256"]} for p in d1["pins"][:2]],
 "other_inputs_measured": [{"path": p["path"], "sha256": p["sha256"]} for p in d1["pins"][2:]],
 "diff": {"listed": listed, "unlisted": unlisted, "byte_differing_lines_of_95": d1["differing_lines"], "changed_fields_per_row": {str(r["line"]): r["changed_fields"] for r in d1["rows"]}},
 "per_change": per,
 "member_flags": {"how_run": "pinned check_web_quotes.py (sha 2a39c506...) run in OUT\\mirror on two-row extracts (book lines 83 and 85, so paths [0] and [1]) with a LANE-AUTHORED rev_lib shim, because the member imports rev_lib and rev_lib.py is not in this lane's pin table. A direct run on the mirrored book file failed: ModuleNotFoundError: No module named 'rev_lib'.",
                  "before": flags("before"), "after": flags("after"), "shim_lookups_outside_ch20_21": d2["shim_misses"]},
 "verdict": verdict,
 "unresolved_uncertainty": [
  {"what": "The member was not run with the campaign's own rev_lib.py (not pinned to this lane). The e15a, e15b and e15d arms do not call rev_lib, so the three Greek-in-curly flags before and their absence after are the member's own logic. The a6 and verbatim arms call rev_lib.web_quote_found and load_verse_maps, which the shim replaced with the lane's own normaliser over WEB chapters 20-21 only.",
   "why_it_matters": "The before-state a6 flags and the after-state GREEN are shim-dependent for those two arms. The lane's independent exact-substring check of both English quotes against the sliced WEB verses passed, which supports the verbatim arm; a real-suite run by the orchestrator would settle it."},
  {"what": "Each changed English span sits inside text the row itself calls a disclosure line of rev_web_departures.v1.json 'copied whole (EXTRACTED)' (row W9-006: 'The four sentences before this one...'; row W9-008: 'The two sentences before this one...'). The fix changed the delimiters and inserted a web: ref inside those sentences. rev_web_departures.v1.json is not pinned to this lane, so whether the row text still equals that line byte for byte was not measured.",
   "why_it_matters": "If the source disclosure line still carries straight single quotes and no ref, the rows' 'copied whole (EXTRACTED)' claim is no longer true by bytes after the fix (a provenance-tier statement, OW-18). The boss should have the source line compared, or the claim reworded."},
  {"what": "In row W9-008 the new text reads '\u201c...\u201d (web:Rev.21.7) (a 1sg subject and a 3sg object)': two parentheticals in a row.", "why_it_matters": "Wording only; no convention in the member forbids it."}],
 "what_i_did_not_check": ["any row other than lines 83 and 85 beyond the byte-equality of all 95 lines", "the unchanged text of the two rows (its SBLGNT quotations, tiers, and claims)", "rev_web_departures.v1.json, rev_lib.py, Rev_sbl.txt (not pinned)", "the member's --selftest (it needs the real rev_lib)", "the reasons for the change (blind lane)", "WEB verses outside chapters 20-21 for a second occurrence of either quote"]}
json.dump(doc, open(os.path.join(OUT, "confirm_WC1.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
b, a = doc["member_flags"]["before"], doc["member_flags"]["after"]
fm = [
 "# WC1 final message (attempt %s, %s)" % (ATT, MODEL),
 "Verdict: %s. Lines 83 and 85 are the only byte-differing lines of 95; in each only `device_notes` changed; applying the listed spans to the old field gives the new field, and swapping the field in the old raw line gives the new raw line. Unlisted differences: none." % verdict,
 "V6 (W9-006, 20:11-20:15): holds. Straight single quotes became curly double quotes around the WEB words 'each one according to his works' and ' (web:Rev.20.13)' was added; the words are an exact substring of WEB 20:13, once, and of no other verse in chapters 20-21.",
 "V7 (W9-008, 21:5-21:8): holds. Curly double quotes were removed from three Greek signals, each an exact substring of the RP verse it cites (21:5, 21:5, 21:6), letters unchanged; the WEB words 'I will give him these things' got curly double quotes and ' (web:Rev.21.7)', an exact substring of WEB 21:7.",
 "Member flags BEFORE: line 83: 1 (a6, WEB wording without the convention); line 85: 4 (3 x e15b Greek inside curly double quotes, 1 x a6). Status FLAGS, 5 flags.",
 "Member flags AFTER: line 83: 0; line 85: 0. Status GREEN, 2 quotes checked, 0 warns.",
 "Caveat on the member run: it imports rev_lib, which is not pinned to this lane; a direct run failed (ModuleNotFoundError). I ran it on two-row extracts with a lane-written rev_lib shim (WEB chapters 20-21). The e15b flags do not depend on the shim; the a6 and verbatim arms do.",
 "For the boss: both changed English spans sit in sentences the rows call a rev_web_departures.v1.json line 'copied whole (EXTRACTED)'. That file is not pinned here, so I could not measure whether that claim is still true by bytes after the fix.",
 "I ran no listing and no glob outside my mirror (and none inside it); every file was opened by its exact path. No git, no receipt, no registry, no write outside OUT.",
]
assert len(fm) <= 12
open(os.path.join(OUT, "final_message.md"), "w", encoding="utf-8", newline="\n").write("\n".join(fm) + "\n")
delta = {"schema": "m8_review_delta.v1", "reviewer_id": "WC1", "execution_id": ATT, "input_identities": {os.path.basename(p["path"]): p["sha256"] for p in d1["pins"]},
         "previous": None, "completed_units": [{"id": "V6", "evidence": per[0]}, {"id": "V7", "evidence": per[1]}], "next_cursor": None, "pending_checks": [], "status": "ready_for_final_check", "accepted": False}
json.dump(delta, open(os.path.join(OUT, "delta_001_WC1.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
for n in ("confirm_WC1.json", "final_message.md", "delta_001_WC1.json"):
    print(n, hashlib.sha256(open(os.path.join(OUT, n), "rb").read()).hexdigest())
print(verdict, [p["verdict"] for p in per])
