import sys, json
sys.dont_write_bytecode = True
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
sys.path.insert(0, SP + r"\Rev\tools")
import rev_lib as R
d = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
csc = d["citation_sweep_constants"]
for fam in ["VICTOR", "OIDA", "SEAL", "SEAL_ERCHOU", "VISION", "VISION_META_TAUTA", "AUDITION", "AMEN", "DOXOLOGY",
            "THEOPHANY_CATALOGUE", "KAI_EDOTHE", "KAI_IDOU", "NATIONS_LIST"]:
    mems = csc["family_members"][fam]
    pats = []
    for m in mems:
        f = d["formulae"][m]
        pats.append((m, f.get("pattern_kind"), f.get("pattern")))
    print(fam, json.dumps(pats, ensure_ascii=False))
print("GREEK_RUN:", R.GREEK_RUN.pattern)
print("SKEL test:", R.skeleton("Καὶ ὅτε ἤνοιξεν"))
