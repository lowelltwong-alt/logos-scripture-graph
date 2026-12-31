"""W5 stem sweep on the RP and SBLGNT skeletons over 8:17-9:30 (writer's own measurement)."""
import sys, json
sys.dont_write_bytecode = True
sys.path.insert(0, r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom\tools")
import rom_lib as R
w = R.load_witnesses()
rng = [(8, v) for v in range(17, 40)] + [(9, v) for v in range(1, 31)]
stems = {"apekdech": "απεκδεχ", "dox": "δοξ", "stenag": "στεναζ|στεναγ", "chori": "χωρισ", "agap": "αγαπ",
         "elpi": "ελπι", "kal_call": "(?<!εγ)καλεσ|κλητ|κληθ|καλουντ", "hyper_hemon": "υπερ ημων", 
         "sperm": "σπερμ", "tekn": "τεκν", "ktis": "κτισ", "pneum": "πνευμ", "eleo": "ελεη|ελεω|ελεου|ελεει", "skeu": "σκευ",
         "israel": "ισραηλ", "anathem": "αναθεμ", "ouk_dynat": "δυνησ"}
import re
out = {}
for name, pat in stems.items():
    rx = re.compile(pat)
    out[name] = {"rp": ["%d:%d" % k for k in rng if rx.search(R.skeleton(w["rp"][k]))],
                 "sbl": ["%d:%d" % k for k in rng if k in w["sbl"] and rx.search(R.skeleton(w["sbl"][k]))]}
json.dump(out, open(sys.argv[1], "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
for k, v in out.items():
    print(k, "RP", " ".join(v["rp"]), "| SBL-differs" if v["rp"] != v["sbl"] else "", " ".join(v["sbl"]) if v["rp"] != v["sbl"] else "")
