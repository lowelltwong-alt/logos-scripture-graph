import json, sys
from pathlib import Path
R = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\review\landed"); S = Path(sys.argv[1]); o = []
want = {"ruling_PB2_W3.json": None, "ruling_PB_W6.json": None, "ruling_PB_W7.json": ["14_16", "15_1_", "15_8", "16_12"], "ruling_PB_W8.json": ["18_8", "18_16", "18_19", "19_8"]}
def flat(v): return " // ".join(flat(x) for x in v) if isinstance(v, list) else "; ".join("%s: %s" % (k, flat(x)) for k, x in v.items()) if isinstance(v, dict) else str(v)
for f, w in want.items():
    d = json.loads((R / f).read_text(encoding="utf-8"))
    for k, v in d.items():
        if ("seam_decision" in k or "merge_decision" in k) and (w is None or any(x in k for x in w)):
            o.append("## %s %s" % (f, k)); o += ["- %s: %s" % (a, flat(b)) for a, b in v.items()] if isinstance(v, dict) else [flat(v)]
t = "\n".join(o); (S / "hard_extract.md").write_text(t, encoding="utf-8", newline="\n"); print("chars", len(t), "seams", t.count("## "))
d = json.loads((R / "ruling_PB_W5.json").read_text(encoding="utf-8")); print([k for k in d][:30])
