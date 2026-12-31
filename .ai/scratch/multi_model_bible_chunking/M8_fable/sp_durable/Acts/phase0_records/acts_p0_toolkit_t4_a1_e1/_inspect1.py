"""Lane T4: print keys, counts and short slices of the mirrored Acts artifacts. Read-only."""
import json, re, sys
from collections import Counter
from pathlib import Path

BK = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_T4\mirror\M8\sp_durable\Acts")
sys.stdout.reconfigure(encoding="utf-8")


def j(n):
    return json.loads((BK / n).read_text(encoding="utf-8"))


def sh(v, n=110):
    s = json.dumps(v, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "...(%d)" % len(s)


def keys(d, depth=1, pre=""):
    for k, v in d.items():
        t = type(v).__name__
        ln = len(v) if isinstance(v, (list, dict, str)) else ""
        print("%s%s [%s %s] %s" % (pre, k, t, ln, sh(v, 90) if not isinstance(v, dict) or depth <= 0 else ""))
        if isinstance(v, dict) and depth > 0:
            keys(v, depth - 1, pre + "   ")


which = sys.argv[1]
if which == "small":
    inv = j("verse_inventory.json")
    print("INV"); keys(inv, 0)
    om = j("web_greek_offset_map.json")
    print("OM"); keys(om, 0)
    for z in om["zones"]:
        print("  zone", sh(z, 400))
    vc = j("web_greek_verse_check.json")
    print("VC"); keys(vc, 0)
    for k in ("divergent_chapters", "verses_not_in_all_three", "crosswalk_flags"):
        print(" ", k, sh(vc.get(k), 900))
    print("  per_chapter divergent:", {c: vc["per_chapter"][c] for c in ("8", "15", "19", "24", "28")})
    print("  om per_chapter == vc per_chapter:", om.get("per_chapter") == vc.get("per_chapter"))
    pm = j("pmarks_Acts.json")
    print("PM"); keys(pm, 0)
    print("  tally", sh(pm["tally"], 900))
    for k in ("none_prints_verses", "rp_separate_file", "sbl_renumbered", "sbl_renumbered_note", "sbl_absent_verses",
              "web_empty_verse_markers", "rp_paragraph_midverse", "numbering", "rp_separate_differs"):
        if k in pm:
            print(" ", k, sh(pm[k], 700))
    print("  web_footnote_verses n/sum:", len(pm["web_footnote_verses"]), sum(pm["web_footnote_verses"].values()))
    print("  web_paragraph_midverse n/distinct:", len(pm["web_paragraph_midverse"]), len(set(pm["web_paragraph_midverse"])))
    print("  8:37 in web_paragraph_starts:", "Acts.8.37" in pm["web_paragraph_starts"])
    st = j("acts_stage_report.json")
    print("ST"); keys(st, 1)
elif which == "dev":
    dev = j("acts_device_inventory.json")
    print("DEV top")
    for k, v in dev.items():
        print(" ", k, type(v).__name__, len(v) if hasattr(v, "__len__") else v)
    print("totals"); keys(dev["totals"], 1, "  ")
    print("web_format", sh(dev["web_format"], 700))
    print("numbering", sh(dev["numbering"], 900))
    print("produced_by", sh(dev["produced_by"], 500))
    print("inputs", sh(dev["inputs"], 1500))
    print("csc keys", list(dev["citation_sweep_constants"]))
    print("claim_arm_candidates_measured_clean", sh(dev["citation_sweep_constants"].get("claim_arm_candidates_measured_clean"), 400))
    print("DEVICE_NO_ONSET", sh(dev["citation_sweep_constants"].get("DEVICE_NO_ONSET"), 300))
    print("families", Counter(f["family"] for f in dev["formulae"].values()))
    print("nkey_us", sum(1 for k in dev["formulae"] if "_" in k), "of", len(dev["formulae"]))
    print("position_census", sh(dev["position_census"], 600))
    how = dev["how_these_are_used"]
    print("how n", len(how), "hyp", sum(1 for h in how if h.lower().startswith("hypothesis")),
          "RULE:", sum(1 for h in how if h.startswith("RULE:")))
    for h in how:
        print("   HOW:", h[:100])
    print("self_assertions n", len(dev["self_assertions"]), "all true", all(x.get("result") is True for x in dev["self_assertions"]))
    print("we_section_overlay", sh(dev.get("we_section_overlay"), 600))
    print("romans_key_crosswalk", sh(dev.get("romans_key_crosswalk"), 400))
    print("reading_candidates", len(dev["reading_candidates"]), "ffer", len(dev["for_fable_end_review"]))
elif which == "plan":
    plan = j("strategy_plan_Acts.json")
    keys(plan, 0)
    print("parent0", sh(plan["parents"][0], 300))
    print("part0", sh(plan["parts"][0], 300))
    print("scrutiny0", sh(plan["scrutiny_targets"][0], 300))
    for z in plan["zone_dispositions"]:
        print("zone_disp", sh(z, 250))
    print("cal_no_onset", sh(plan.get("cal_no_onset"), 400))
    print("lens", sh(plan.get("lens"), 400))
