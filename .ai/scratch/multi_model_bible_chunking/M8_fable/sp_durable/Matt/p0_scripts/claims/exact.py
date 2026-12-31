import re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); av = sys.argv; sys.argv = av[:2]; sys.path.insert(0, str(Path(__file__).parent)); import edition_check as e, occ_check as o
for q in ("μειζων", "μειζον", "μειζ", "εν εκεινη τη ωρα", "και ακουσαντες", "πειραζ", "εσθιοντων", "αι γραφαι", "ορουσ των ελαιων|οροσ των ελαιων", "ιερουσαλημ", "ιεροσολυμ", "υμιν δοκει", "φραγελλ", "μακαριοσ ει", "γενηθητω το θελημα σου"):
    print(q, {n: [v for v in e.order for _ in re.findall(q, " ".join(e.key(T.get(v, ""))))] for n, T in (("RP", e.RP), ("SBL", e.SB))})
print("G3173 G3187", o.occ["rp"].get("G3187"), "| G27", o.occ["rp"].get("G0027"), "| G190", len(o.occ["rp"]["G0190"]), "| G1127", o.occ["rp"]["G1127"], "| 9:35 v 4:23", len(set(e.key(e.RP["4:23"]))), len(set(e.key(e.RP["4:23"])) & set(e.key(e.RP["9:35"]))), "| 8:16-17", [v for v in ("8:16", "8:17") if e.differ(v) or e.signed(v)])
