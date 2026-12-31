"""Write report.json last (with final_message.md's digest), plus continuity_delta_02.json; verify LF-only outputs and
print the facts final_message.md states, for a last cross-check."""
import hashlib
import json
from pathlib import Path

OUT = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_D")
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
PINS = {
    r"Rom\_build_device_inventory_rom.py": "d829b6e501e8617aa69d302742f82c590c934e449ad3197244090d9bfd9f24be",
    r"Rom\rom_device_inventory.json": "ef8e4df71166858fa7c27a32c0f9df62a99557932bc6adeaf6706a9cc5c4efea",
    r"Rom\tools\citation_sweep.py": "4d8efe39850b9c6579c5a7b6526de64965f006bcb7f16391c6cc26a9a1c550e9",
    r"Acts\Acts_rp.txt": "ec19d4afc3a3d5b0005afb97d8c3e0d36d25f12f4efa80d5034d5a33a50dbd82",
    r"Acts\Acts_sbl.txt": "8460ad4a9c9a79e5b68f5fad3b4a3eb961f5fc69fcc4c64f13b2d68911433528",
    r"Acts\Acts_web_clean.txt": "d7414d13711c5e00a98641491a0802c68c494c6108952864ec226ff8f436da3d",
    r"Acts\pmarks_Acts.json": "17a662367910d67169866f4c7fcacb11a8341e1a37f2f8f1cf04ebf3e28952d3",
    r"Acts\web_greek_offset_map.json": "cc2607465e9e523955efee13fa553971f10de4243b906ed52fe32199dbfb7d57",
    r"Acts\verse_inventory.json": "5c62c3a6e173893ffd80f24971c292e857f20bbbb89a6945887aecac976d3440",
    r"Acts\web_greek_verse_check.json": "60936de05e7c3aa46191f787044208ee547a873dda78770746eb0e239453cc2a",
    r"Acts\tools\acts_lib.py": "d0c992866785af40e750ee6c5179f91dd8ab7cc5842f995be326b2a0b9a0525c",
    r"..\greek_substrate\tools\greek_lib.py": "a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd",
    r"campaign\grader_models.v1.json": "cf88544383c707c6e2d87c75829740d696ede0e537403284da0ee84cc239526d",
    r"campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md": "4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66",
    r"..\ERROR_PATTERN_LEDGER.v1.md": "0dce5c9798725f9200255667edc4e396664d3aa3fbce7eab573a82f6070ffdc4",
}
MIRROR = {r"mirror\M8\sp_durable\Acts\Acts_rp.txt": r"Acts\Acts_rp.txt",
          r"mirror\M8\sp_durable\Acts\Acts_sbl.txt": r"Acts\Acts_sbl.txt",
          r"mirror\M8\sp_durable\Acts\Acts_web_clean.txt": r"Acts\Acts_web_clean.txt",
          r"mirror\M8\sp_durable\Acts\pmarks_Acts.json": r"Acts\pmarks_Acts.json",
          r"mirror\M8\sp_durable\Acts\web_greek_offset_map.json": r"Acts\web_greek_offset_map.json",
          r"mirror\M8\sp_durable\Acts\verse_inventory.json": r"Acts\verse_inventory.json",
          r"mirror\M8\sp_durable\Acts\web_greek_verse_check.json": r"Acts\web_greek_verse_check.json",
          r"mirror\M8\sp_durable\Acts\tools\acts_lib.py": r"Acts\tools\acts_lib.py",
          r"mirror\M8\greek_substrate\tools\greek_lib.py": r"..\greek_substrate\tools\greek_lib.py"}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


inv_b = (OUT / "build" / "acts_device_inventory.json").read_bytes()
inv = json.loads(inv_b)
f = inv["formulae"]
fm = (OUT / "final_message.md").read_bytes()
fm_lines = fm.decode("utf-8").rstrip("\n").split("\n")

# cross-checks of facts stated in final_message.md
sbl = dict(l.split("\t", 1) for l in (OUT / r"mirror\M8\sp_durable\Acts\Acts_sbl.txt").read_text(encoding="utf-8").split("\n") if l)
paren = {k: t[max(0, t.find("(") - 5):t.find("(") + 30] for k, t in sbl.items() if "(" in t or ")" in t}
print("CHECK final_message lines", len(fm_lines), "<=25:", len(fm_lines) <= 25)
print("CHECK 5:30 in theos_gap_egeiren only:", "Acts.5.30" in f["theos_gap_egeiren"]["verses_rp"],
      any("Acts.5.30" in inv["citation_sweep_constants"]["RESURRECTION_KERYGMA_PAIRS"] for _ in [0]))
print("CHECK resurrection pairs", inv["citation_sweep_constants"]["RESURRECTION_KERYGMA_PAIRS"])
print("CHECK 13:33 gegraptai_any", "Acts.13.33" in f["gegraptai_any"]["verses_rp"])
print("CHECK paren verses", json.dumps(paren, ensure_ascii=False))

reading_notes = [
    {"verse": "Acts.13.36", "family": "SUMMARY_NOTICE", "formula": "prosetethe",
     "note": "READING NOTE (INFERRED from the conventional reading, not measured): προσετέθη here is the burial idiom "
             "('was added to his fathers'), not a growth summary; it stands in SUMMARY_NOTICE_PAIRS by form only",
     "quote_rp": f["prosetethe"]["quotes_rp"].get("Acts.13.36")},
    {"verse": "Acts.7.58", "family": "WITNESS", "formula": "martyres",
     "note": "READING NOTE (INFERRED): the witnesses at Stephen's stoning, not the apostolic witness formula; in "
             "WITNESS_PAIRS by form only", "quote_rp": f["martyres"]["quotes_rp"].get("Acts.7.58")},
    {"verse": "Acts.7.26", "family": "SPEECH_ADDRESS", "formula": "andres_adelphoi",
     "note": "READING NOTE (INFERRED): Moses' words reported inside Stephen's speech, not the opening of an Acts "
             "speech; in SPEECH_ADDRESS_PAIRS by form", "quote_rp": f["andres_adelphoi"]["quotes_rp"].get("Acts.7.26")},
]
cands = [{k: x[k] for k in ("family", "candidate", "verse", "on_orchestrator_list", "class", "formulae_hit_rp",
                            "formulae_hit_sbl", "sbl_ref", "quote_rp", "quote_sbl", "rp_pilcrow", "rp_midverse_pilcrow",
                            "web_paragraph_start", "rp_sbl_wording_differs", "web_evidence")}
         for x in inv["reading_candidates"]]

INV_SHA = "ec3f0a6bc749edc2e74d19c2e2e1c66a56080587050d7cc586735ebe240cd852"
d1 = OUT / "continuity_delta_01.json"
delta2 = {"schema": "m8_review_delta.v1", "reviewer_id": "acts_p0_device_inventory_a1",
          "execution_id": "acts_p0_device_inventory_a1#e1", "input_identities": inv["inputs"],
          "previous": {"file": d1.name, "sha256": sha(d1)},
          "completed_units": [{"id": "verification_runs_and_final_files",
                               "evidence": {"inventory_sha256": hashlib.sha256(inv_b).hexdigest(),
                                            "byte_identical_runs": True,
                                            "final_message_sha256": hashlib.sha256(fm).hexdigest()}}],
          "next_cursor": None, "pending_checks": ["orchestrator's own checks and the second lane (OW-19)"],
          "status": "ready_for_final_check", "accepted": False}
(OUT / "continuity_delta_02.json").write_bytes((json.dumps(delta2, ensure_ascii=False, indent=1) + "\n").encode())

files = ["build/_build_device_inventory_acts.py", "build/acts_device_inventory.json", "final_message.md",
         "continuity_delta_01.json", "continuity_delta_02.json", "scripts/probe1.py", "scripts/probe2.py",
         "scripts/probe3.py", "scripts/summarize.py", "scripts/finalize.py"]
cr = {p: (OUT / p).read_bytes().count(b"\r") for p in files}
print("CHECK CR bytes", cr)

B = "python -B -I -X utf8 OUT\\build\\_build_device_inventory_acts.py"
ROOT = "--root OUT\\mirror\\M8\\sp_durable\\Acts"
report = {
    "attempt_id": "acts_p0_device_inventory_a1", "execution_id": "acts_p0_device_inventory_a1#e1",
    "model": "claude-opus-5-5", "grader_role": "grader_fallback (OW-25)", "book": "Acts",
    "inputs_verified": {**{"SP\\" + k: {"sha256": sha(SP / k), "matches_pinned": sha(SP / k) == v}
                           for k, v in PINS.items()},
                        **{"OUT\\" + m: {"sha256": sha(OUT / m), "matches_pinned": sha(OUT / m) == PINS[src],
                                         "copy_of": "SP\\" + src} for m, src in MIRROR.items()},
                        "SP\\Acts\\phase0_lanes\\BRIEF_D.md": {
                            "sha256": sha(SP / "Acts" / "phase0_lanes" / "BRIEF_D.md"),
                            "matches_pinned": sha(SP / "Acts" / "phase0_lanes" / "BRIEF_D.md")
                            == "070485eec6aa2e548182f435154f41007dcf327bc99a79a3d653e5218f3f1b1a"}},
    "outputs": {p: sha(OUT / p) for p in files},
    "outputs_lf_only": {p: n == 0 for p, n in cr.items()},
    "runs": [
        {"run": "selftest", "command": B + " --selftest " + ROOT, "exit": 0, "output_sha256": None,
         "result": "16/16 PASS"},
        {"run": "build pass", "command": B + " " + ROOT + " --out OUT\\build\\acts_device_inventory.json", "exit": 1,
         "output_sha256": None,
         "result": "1 assertion failed (the NONE_PRINTS scan read pmarks' WEB paragraph mark at the 8:37 empty marker "
                   "inside the disclosure key web_marks_on_empty_markers); nothing written. Fixed by excluding that "
                   "disclosure key from the scan, adding its statement, and asserting the WEB-face overlap of 81"},
        {"run": "verification 1", "command": B + " " + ROOT + " --out OUT\\build\\acts_device_inventory.json",
         "exit": 0, "output_sha256": INV_SHA, "result": "31/31 assertions"},
        {"run": "verification 2", "command": B + " " + ROOT + " --out OUT\\build\\acts_device_inventory.json",
         "exit": 0, "output_sha256": INV_SHA, "result": "31/31 assertions"}],
    "byte_identical_across_runs": hashlib.sha256(inv_b).hexdigest() == INV_SHA,
    "assertions": inv["self_assertions"],
    "selftest": {"result": "PASS 16/16", "cases": ["speech address", "growth notice (and a word-order split)",
                                                   "gapped control bound", "summary notice", "citation formula",
                                                   "time notice", "SBLGNT sign inside a pattern (kept / glued)",
                                                   "byte collation across a sign", "one witness hits",
                                                   "RP verse with no SBLGNT counterpart", "renumbered pair",
                                                   "word-bounded vs substring", "verse_initial constraint",
                                                   "token/skeleton join"]},
    "totals": {n: {"family": v["family"], "rp": v["count_rp"], "sbl": v["count_sbl"],
                   "disagreements": v["witness_disagreements"],
                   "zone_hits": {"rp": {k: x for k, x in v["in_zones"]["rp"].items() if x},
                                 "sbl_moved_words": v["in_zones"]["sbl"]["sbl_renumbered_moved_words"]}}
               for n, v in f.items()},
    "constants": {k: v for k, v in inv["citation_sweep_constants"].items() if k.endswith("_PAIRS") or k in (
        "face", "DEVICE_NO_ONSET", "claim_arm_candidates_measured_clean")},
    "logic_changes": inv["logic_changes"],
    "candidates": {"entries": cands, "reading_notes": reading_notes, "we_section_overlay": inv["we_section_overlay"],
                   "classes": "present_both_witnesses | present_rp_only | present_sbl_only | present_rp_only_sbl_absent "
                              "| absent_both_witnesses | absent_rp_sbl_absent | not_a_verse; judged on the candidate's "
                              "member formulae (see formulae_hit_rp for related forms)"},
    "gaps": {**inv["gaps"], "G3_parenthesis_verses_sbl": paren},
    "for_fable_end_review": inv["for_fable_end_review"],
    "e19_selfreport": "no directory listing, glob, existence check or recursive search was run on SP, OUT or anywhere "
                      "else. Every file was opened by its exact path, including three harness-saved tool-output files "
                      "whose exact paths the harness reported. Directories in OUT were created with New-Item -Force "
                      "(creation, not listing)",
    "tool_calls_used": 36,
    "what_i_did_not_check": [
        "the builder was never run against SP (by rule); its install at SP/Acts is untested there",
        "ACT24.csv was not read (not pinned); 24:7 is counted from Acts_rp.txt as merged",
        "no Western-text reading was considered (out of scope)",
        "acts_lib's own selftest was not run (orchestrator ran it, 33/33)",
        "the WEB triggers are this lane's guesses of WEB renderings, measured as given; they are not validated keys",
        "candidate reading notes (13:36, 7:58, 7:26) are INFERRED from the conventional reading, not measured",
        "citation_sweep.py was read only in the five named ranges; the port's own DEVICE_CLAIM_RX design is not "
        "checked here",
        "_build_device_inventory_rom.py was read only in lines 62-141 and 227-262 (plus a symbol outline)"],
    "limit": "This lane counts forms. It decides no boundary, makes no text-critical choice, and grades nothing. It is "
             "one Opus lane (an OW-25 grader_fallback, a recorded downgrade); it is not the two-lane floor (OW-19), "
             "and its constants are facts about form, not onset rules. Do not read a *_PAIRS list as a list of unit "
             "openings or closings.",
    "output_sha256": hashlib.sha256(fm).hexdigest(),
}
rb = (json.dumps(report, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
(OUT / "report.json").write_bytes(rb)
print("report.json sha256", hashlib.sha256(rb).hexdigest(), "CR", rb.count(b"\r"), "final_message sha256",
      report["output_sha256"], "inputs all match", all(v["matches_pinned"] for v in report["inputs_verified"].values()))
