"""K1: second structure probe (entry-level keys and short values only)."""
import json

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
H = SP + "\\Heb\\"


def load(n):
    with open(H + n, encoding="utf-8") as f:
        return json.load(f)


def short(v, n=160):
    return json.dumps(v, ensure_ascii=False)[:n]


plan = load("strategy_plan_Heb.json")
for k in ("parents", "parts", "scrutiny_targets", "device_review_items", "seam_dispositions", "for_fable_end_review"):
    e = plan[k][0]
    print("plan.%s[0]" % k, {kk: short(vv, 70) for kk, vv in e.items()} if isinstance(e, dict) else short(e))
print("plan.lens", short(plan["lens"], 300))
print("plan.cal_no_onset keys", list(plan["cal_no_onset"].keys()), {k: short(v, 90) for k, v in plan["cal_no_onset"].items()})
dev = load("heb_device_inventory.json")
fk = list(dev["formulae"].keys()) if isinstance(dev["formulae"], dict) else None
print("formulae type", type(dev["formulae"]).__name__, len(dev["formulae"]))
first = dev["formulae"][fk[0]] if fk else dev["formulae"][0]
print("formula[0]", (fk[0] if fk else ""), {k: short(v, 60) for k, v in first.items()})
print("G3.allocation_seams[0]", short(dev["gaps"]["G3"]["allocation_seams"][0], 400))
print("G3.alignment_ties", short(dev["gaps"]["G3"]["alignment_ties_not_counted"], 300))
print("G3.unaligned", short(dev["gaps"]["G3"]["seams_with_a_boundary_inside_an_unaligned_region"], 200))
print("G1", short(dev["gaps"]["G1"], 300))
print("reading_candidates", type(dev["reading_candidates"]).__name__, len(dev["reading_candidates"]), short(dev["reading_candidate_classes"], 200))
sa = dev["self_assertions"]
print("self_assertions", type(sa).__name__, len(sa), short(sa[0] if isinstance(sa, list) else list(sa.items())[0], 200))
print("position_census", short(dev["position_census"], 400))
print("produced_by", short(dev["produced_by"], 300))
print("attribution keys", list(dev["attribution"].keys()))
print("how_these_are_used", type(dev["how_these_are_used"]).__name__, len(dev["how_these_are_used"]))
print("for_fable_end_review", type(dev["for_fable_end_review"]).__name__, len(dev["for_fable_end_review"]))
print("rom_key_crosswalk", type(dev["rom_key_crosswalk"]).__name__, len(dev["rom_key_crosswalk"]))
c = dev["citation_sweep_constants"]
print("claim_arm_candidates_measured_clean", short(c["claim_arm_candidates_measured_clean"], 300))
print("consumer_keys_absent_in_heb", short(c["consumer_keys_absent_in_heb"], 300))
print("DEVICE_NO_ONSET", short(c["DEVICE_NO_ONSET"], 100))
sr = load("heb_stage_report.json")
print("stage sources", short(sr["sources"], 700))
print("stage outputs", short(sr["outputs"], 900))
print("stage sbl sigla", short(sr["sbl"]["apparatus_sigla_MEASURED"], 200))
pm = load("pmarks_Heb.json")
print("pm tally", short(pm["tally"], 400))
print("pm numbering", short(pm["numbering"], 400))
print("pm web midverse", short(pm["web_paragraph_midverse"], 200))
print("pm site 1.8", short(pm["sbl_variant_sites"]["Heb.1.8"], 200))
print("pm other keys", [k for k in pm.keys()])
