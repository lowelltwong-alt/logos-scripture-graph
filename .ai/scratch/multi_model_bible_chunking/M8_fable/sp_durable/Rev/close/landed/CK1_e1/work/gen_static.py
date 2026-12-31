"""Write CK1's static install files for Revelation: the close-table seed, the close-lane parameters and the close-spec
revision pairs. Deterministic: no clock, no randomness. usage: gen_static.py OUT_INSTALL_ROOT"""
import json
import sys
from pathlib import Path

root = Path(sys.argv[1])
FABLE, OPUS = "claude-fable-5-2", "claude-opus-5-5"
BL = "Rev/phase0_lanes/build_launch.py"
FILL = ["this lane runs on Fable as", "this lane runs on claude-fable-5-2 as"]
L, C = "Rev/review/landed/", "Rev/review/coverage/"
RULINGS = ([L + "ruling_PB_W%d.json" % i for i in (1, 2)] + [L + "ruling_PB_W3.json", L + "ruling_PB2_W3.json", L + "ruling_PB_W4.json",
           L + "ruling_PB_W5.json", L + "ruling_PB2_W5.json"] + [L + "ruling_PB_W%d.json" % i for i in range(6, 11)]
           + [C + "ruling_%s.json" % x for x in ("PBRW2", "PBRW4", "PBRW4B", "WBQ1", "WBQ1_followup", "WBQ1_followup2", "WBQ2",
                                                 "WBQ2_followup", "WBC", "WBC_followup")])
assert len(RULINGS) == 22 and len(set(RULINGS)) == 22


def dump(p, obj):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes((json.dumps(obj, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))


table = {
    "schema": "m8_close_lanes.v1", "book": "Rev",
    "what": ("Lane table of the Revelation close kit (data, not a generator). campaign/close_kit/make_close_lanes.py and "
             "make_merged_lanes.py append to it. The first row is the BOSS record, which a script joined from the installed rulings: "
             "it has no attempt and nothing can launch it. Each launchable lane's model is in Rev/close/lane_params.v1.json "
             "(lane_models), and the close builder and recorder read it from there (OW-42, OW-44)."),
    "lanes": {"BOSS_RECORD": {"attempt": None, "deliverable": "rev_boss_audit.v1.json", "keys": ["verdict", "conditions", "rows", "overall"],
                              "verdict_key": "verdict", "verdicts": ["CONFIRM", "RETURN"],
                              "role": "the one BOSS record of Revelation, written by the script its written_by field names from the installed Fable rulings; not a lane",
                              "catcher": "the two blind merged lanes and the close gate"}}}
dump(root / "Rev/close/close_lanes.v1.json", table)

params = {
    "schema": "m8_close_lane_params.v1", "book": "Rev", "book_lower": "rev", "book_name": "Revelation", "book_upper": "REV",
    "attempt_prefix": "rev", "method_record": "BIBLE_CHUNKING_METHOD.v10.md",
    "method_record_basis": ("INFERRED: Rom/close/merged_texts.v1.json item21 runs gen_method_v10.py after the last close; the orchestrator "
                            "confirms the current version before make_close_lanes.py runs"),
    "boss_record": "Rev/review/rev_boss_audit.v1.json",
    "rulings": RULINGS,
    "rulings_basis": ("EXTRACTED: every ruling file the 26 conditions of Rev/review/rev_boss_audit.v1.json name (the comparison files, the "
                      "confirmation WBF and close/reviewed_book_changes.v1.json are evidence the rulings ordered, not rulings, and are pinned by "
                      "the lanes that read them)"),
    "ground": {
        "D1": ("Revelation's primary witness is Greek (Robinson-Pierpont, Unlicense), with SBLGNT (CC BY 4.0) secondary and the WEB (public "
               "domain) for the English; the Hebrew and LXX licence terms of the template do not apply. Take the terms from this book's own "
               "files. The verse inventory is on the WEB face: RP and the WEB number 404 verses, and SBLGNT alone has a 12:18 whose words "
               "stand at the head of 13:1 in RP and the WEB (close_params FAMILIES.numbering_zone)."),
        "D2": ("Revelation's witnesses are Greek (RP primary, SBLGNT secondary); answerable-from-witnesses means answerable from those two "
               "and the WEB. 50 of the 95 final rows are low or medium_low (5 low, 45 medium_low): the sidecar and the end packet hold "
               "exactly those."),
        "D3": ("Ground to read for yourself, with no view implied: the ten part rulings, with a second part ruling for W3 and for W5 after "
               "their fix-up rounds; the three second rulings on parts 2 and 4 (PBRW2, PBRW4, PBRW4B); the whole-book rulings on the open "
               "questions (WBQ1 and WBQ2, with their follow-ups) and on the wording classes (WBC, with its follow-up); the late changes they "
               "ordered, joined once in close/reviewed_book_changes.v1.json; the one blind confirmation of those changes (WBF: not confirmed "
               "on the first round, confirmed on the follow-up); the one BOSS record, which joins them by script and judges nothing new; the "
               "row-id crosswalk. Lenses L1, L2O and L3 and the fix-ups ran on claude-opus-5-5; lenses L1F and L2 and every ruling ran on "
               "claude-fable-5-2 (OW-42, OW-44)."),
        "D5": ("D3 ran on claude-fable-5-2 as the architect (OW-42 point 1) and you rule on claude-fable-5-2 as the boss (OW-42 point 1, OW-44 "
               "point 2). Both are one model family: your agreement with D3 is not a second voice, so test each proposal on the artefacts it "
               "cites, not on D3's account of them.")},
    "lane_models": {
        "D1": {"model": OPUS, "agent_model": "opus", "role_text": "as bounded build work (OW-42 point 2)",
               "model_line": {"from": BL, "constant": "OPUS_LINE"}},
        "D2": {"model": OPUS, "agent_model": "opus", "role_text": "as bounded build work (OW-42 point 2)",
               "model_line": {"from": BL, "constant": "OPUS_LINE"}},
        "D3": {"model": FABLE, "agent_model": "fable", "role_text": "as the ARCHITECT of any method change (OW-42 point 1)",
               "model_line": {"text": ("Under OW-42 (Revelation's Fable mesh, superseding OW-25 for this book; ledger lines 3974-4012, which you "
                                       "may also read) this lane runs on claude-fable-5-2 as the ARCHITECT of any method change: it proposes, "
                                       "and the Fable adjudicator D5 rules.")}},
        "D5": {"model": FABLE, "agent_model": "fable", "role_text": "as the BOSS on the method proposals (OW-42 point 1, OW-44 point 2)",
               "model_line": {"from": BL, "constant": "FABLE_BOSS_LINE", "fill": FILL}},
        "MERGED_A": {"model": FABLE, "agent_model": "fable", "role_text": "as blind merged-close lane A, the Fable checker of the pair (OW-44 point 1)",
                     "model_line": {"from": BL, "constant": "FABLE_CHECK_LINE", "fill": FILL}},
        "MERGED_B": {"model": OPUS, "agent_model": "opus", "role_text": "as blind merged-close lane B, the Opus checker of the pair (OW-44 point 1)",
                     "model_line": {"from": BL, "constant": "OPUS_CHECK_LINE"}}},
    "lane_models_basis": ("the orchestrator's ruling under OW-42 and OW-44 (BRIEF_CK1, 'Models'): D1 and D2 claude-opus-5-5, D3 and D5 "
                          "claude-fable-5-2, merged lane A claude-fable-5-2 and lane B claude-opus-5-5, a Fable boss on their reconciliation"),
}
dump(root / "Rev/close/lane_params.v1.json", params)

OLD = "One pair of merged lanes, blind to each other, on one model family: one voice (OW-19)"
NEW = ("One pair of merged lanes, blind to each other: lane A on claude-fable-5-2 and lane B on claude-opus-5-5, one Fable and one Opus "
       "lane, decorrelated under OW-44 point 1, so OW-19 is met, and a Fable boss rules on their reconciliation (OW-44 point 2). Both are "
       "one provider's model family: their agreement is corroboration, never cross-provider evidence")
pairs = [[OLD, NEW], ['"LANES": "PENDING"', '"LANES": [["A", "rev_merged_close_lane_a_a1"], ["B", "rev_merged_close_lane_b_a1"]]']]
dump(root.parent / "close_spec_pairs.json", pairs)
print(json.dumps({"rulings": len(RULINGS), "lanes": sorted(params["lane_models"])}))
