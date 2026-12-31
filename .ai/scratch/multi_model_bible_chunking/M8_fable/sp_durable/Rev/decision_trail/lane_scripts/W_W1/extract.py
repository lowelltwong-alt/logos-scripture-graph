import json, sys
sys.dont_write_bytecode = True
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
sys.path.insert(0, SP + r"\Rev\tools")
import rev_lib as R

W = R.load_witnesses()
rp, sbl, web = W["rp"], W["sbl"], W["web"]
pm = R.load_pmarks()
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_w\lane_W1\work"
vv = [(1, v) for v in range(1, 21)] + [(2, v) for v in range(1, 8)]
with open(OUT + r"\ch1_text.txt", "w", encoding="utf-8", newline="\n") as f:
    for x in vv:
        f.write("== %d:%d\nRP : %s\nSBL: %s\nWEB: %s\n" % (x[0], x[1], rp[x], sbl[x], web[x]))
print("pmarks keys:", sorted(pm.keys()))
def inch(lst):
    out = []
    for r in lst:
        if isinstance(r, str) and (r.startswith("Rev.1.") or r.startswith("Rev.2.")):
            c, v = map(int, r.split(".")[1:])
            if c == 1 or (c == 2 and v <= 8):
                out.append(r)
    return out
for k in ("rp_paragraph_starts", "web_paragraph_starts", "sbl_variant_sites", "rp_sbl_differences", "web_footnote_verses"):
    v = pm.get(k)
    if isinstance(v, list):
        print(k, inch(v))
    else:
        print(k, type(v).__name__)
mv = pm.get("rp_paragraph_midverse_offsets")
print("midverse:", {k: v for k, v in (mv or {}).items() if k.startswith("Rev.1.") or k in ("Rev.2.1",)})
print("GREEK_RUN" in dir(R), "skeleton" in dir(R), "is_letter" in dir(R))
