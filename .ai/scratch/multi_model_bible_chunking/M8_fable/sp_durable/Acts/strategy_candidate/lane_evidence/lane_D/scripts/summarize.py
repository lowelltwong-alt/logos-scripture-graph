"""Compact summary of the built inventory, and the continuity delta (contract: save each complete unit + cursor)."""
import hashlib
import json
import sys

OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_D"
p = OUT + r"\build\acts_device_inventory.json"
b = open(p, "rb").read()
inv = json.loads(b)
f = inv["formulae"]
print("assertions", sum(a["result"] for a in inv["self_assertions"]), "/", len(inv["self_assertions"]))
for n, v in f.items():
    if v["family"] == "romans_control":
        continue
    d = [x["verse"].replace("Acts.", "") + ("R" if x["rp_hits"] else "S") for x in v["witness_disagreements"]]
    z = {k: x for k, x in v["in_zones"]["rp"].items() if x}
    mv = v["in_zones"]["sbl"]["sbl_renumbered_moved_words"]
    sub = v["substring_reading"]
    s = "" if not sub or not sub["differs_from_word_bounded"] else " SUB(%d/%d)" % (sub["count_rp"], sub["count_sbl"])
    print("%s rp%d sbl%d dis%s%s%s%s%s" % (n, v["count_rp"], v["count_sbl"], d if d else "",
                                       (" Z" + json.dumps(z)) if z else "", (" MV" + str(mv)) if mv else "", s,
                                       (" MID" + str(v["marks_rp"]["after_rp_midverse_pilcrow"]))
                                       if v["marks_rp"]["after_rp_midverse_pilcrow"] else ""))
print("ROMCTL", {n: (v["count_rp"], v["count_sbl"]) for n, v in f.items() if v["family"] == "romans_control"})
c = inv["citation_sweep_constants"]
for k, v in c.items():
    if k.endswith("_PAIRS"):
        print(k, len(v), " ".join("%d:%d" % tuple(x) for x in v) if len(v) <= 40 else "")
print("CLEAN", c["claim_arm_candidates_measured_clean"])
for fam, e in c["claim_arm_evidence"].items():
    print("CAE", fam, e["rp_pairs"], e["sbl_only_pairs"], e["rp_sbl_disagreements_member_level"], e["zone_pairs"],
          "trig", e["web_trigger_verses"], "notin", len(e["web_trigger_verses_not_in_pairs"]), "notrig",
          len(e["pairs_without_web_trigger"]))
cl = {}
for x in inv["reading_candidates"]:
    key = (x["candidate"], x["on_orchestrator_list"])
    cl.setdefault(key, []).append(x["verse"].replace("Acts.", "") + ":" + x["class"][:12])
for k, v in cl.items():
    print("CAND", k, v)
g = inv["gaps"]
print("G3", g["G3"]["measured"]["editorial_class_outside_count"], g["G3"]["measured"]["double_brackets_U27E6_U27E7"],
      g["G3"]["measured"]["editorial_class_outside_U2E00_2E03"])
print("G4", g["G4"]["measured"]["pattern_hits_on_empty_marker_text"], g["G4"]["measured"]["web_marks_on_empty_markers"])
print("G5", g["G5"]["measured"]["seam_sbl_word_index"], g["G5"]["measured"]["where_they_part"],
      g["G5"]["measured"]["moved_word_hits"])
print("G6", g["G6"]["statement"], g["G6"]["measured"]["rp_hits_in_rp_alternate_file_differs_verses"])
for x in g["G7"]["measured"]:
    print("G7", x["verse"], x["stored_text_position"], [h["formula"] for h in x["hits_after"]],
          [h["formula"] for h in x["hits_before"]])
print("FABLE", [x["item"][:60] for x in inv["for_fable_end_review"]])
print("WE", [(w["range"], {k: len(v) for k, v in w["family_hits_rp"].items() if v}) for w in inv["we_section_overlay"]])
print("TOT", inv["totals"]["sbl_hits_with_a_sign_inside_the_span"], inv["paragraph_marks"]["web_paragraph_start"]["count"],
      inv["paragraph_marks"]["overlap"]["count"])
delta = {"schema": "m8_review_delta.v1", "reviewer_id": "acts_p0_device_inventory_a1",
         "execution_id": "acts_p0_device_inventory_a1#e1", "input_identities": inv["inputs"], "previous": None,
         "completed_units": [{"id": "task1_crosswalk+task2_builder+task3_inventory",
                              "evidence": {"inventory_sha256": hashlib.sha256(b).hexdigest(),
                                           "assertions": len(inv["self_assertions"])}}],
         "next_cursor": sys.argv[1] if len(sys.argv) > 1 else "verification runs, final_message.md, report.json",
         "pending_checks": ["byte-identical second run", "final_message.md", "report.json"],
         "status": "partial", "accepted": False}
open(OUT + r"\continuity_delta_01.json", "w", encoding="utf-8", newline="\n").write(
    json.dumps(delta, ensure_ascii=False, indent=1) + "\n")
