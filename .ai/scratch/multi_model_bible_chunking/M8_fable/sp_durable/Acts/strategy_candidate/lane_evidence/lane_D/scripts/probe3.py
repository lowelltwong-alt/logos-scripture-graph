"""Probe 3: Romans names for the crosswalk; pmarks notes and mid-verse data. Compact output."""
import json

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
A = r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_D\mirror\M8\sp_durable\Acts"
inv = json.load(open(SP + r"\Rom\rom_device_inventory.json", encoding="utf-8"))
fam = {}
for n, f in inv["formulae"].items():
    fam.setdefault(f["family"], []).append(n + ":" + str(f["count_rp"]))
print("ROM formula families:")
for k, v in fam.items():
    print(" ", k, v)
print("ROM formula entry fields:", list(next(iter(inv["formulae"].values())).keys()))
csc = inv["citation_sweep_constants"]
print("ROM csc keys:", [k for k in csc])
print("ROM face_basis:", csc["face_basis"][:300])
print("ROM claim_arm_evidence shape:", type(csc.get("claim_arm_evidence")).__name__,
      json.dumps(csc.get("claim_arm_evidence"), ensure_ascii=False)[:500])
print("ROM DEVICE_NO_ONSET_statement:", csc.get("DEVICE_NO_ONSET_statement", "")[:300])
print("ROM candidates classes:", sorted({c["class"] for c in inv["reading_candidates"]}))
print("ROM candidate fields:", list(inv["reading_candidates"][0].keys()))
print("ROM gaps:", {k: list(v.keys()) for k, v in inv["gaps"].items()})
print("ROM fable item[0]:", json.dumps(inv["for_fable_end_review"][0], ensure_ascii=False)[:300])
print("ROM paragraph_marks keys:", list(inv["paragraph_marks"].keys()))
print("ROM john_key_crosswalk sample:", json.dumps(inv["john_key_crosswalk"]["top_level"]["book"], ensure_ascii=False)[:200],
      json.dumps(inv["john_key_crosswalk"]["formula_families"].get("double_amen"), ensure_ascii=False)[:200])
pm = json.load(open(A + r"\pmarks_Acts.json", encoding="utf-8"))
for k in ["rp_paragraph_midverse_note", "rp_paragraph_note", "web_paragraph_note", "sbl_variant_note", "rp_sbl_note",
          "sbl_renumbered_note", "web_empty_note", "numbering"]:
    print("PM", k, ":", pm[k])
print("PM rp_paragraph_midverse:", pm["rp_paragraph_midverse"])
print("PM web_paragraph_midverse:", pm["web_paragraph_midverse"])
print("PM tally:", pm["tally"])
print("PM sbl_variant kinds:", sorted({kk for v in pm["sbl_variant_sites"].values() for kk in v}))
rp = dict(l.split("\t", 1) for l in open(A + r"\Acts_rp.txt", encoding="utf-8").read().split("\n") if l)
for r, off in pm["rp_paragraph_midverse"].items():
    t = rp[r]
    print("MID", r, off, repr(t[max(0, off - 12):off]), "|", repr(t[off:off + 14]))
