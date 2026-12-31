import json
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W7\work"
out = []
for p, k in ((r"\Rev\phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"),
             (r"\Rev\phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"),
             (r"\Rev\phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")):
    v = json.load(open(SP + p, encoding="utf-8"))[k]
    out.append("##### " + p + " " + k + " " + type(v).__name__ + " " + str(len(v)))
    it = v.items() if isinstance(v, dict) else enumerate(v)
    for a, b in it:
        out.append(f"({a}) " + (b if isinstance(b, str) else json.dumps(b, ensure_ascii=False)))
open(W + r"\rules_view.txt", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print(sum(len(x) for x in out))
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
for k in ("numbering", "sbl_only_verses", "sbl_only_note", "sbl_split_note", "rp_paragraph_midverse", "rp_paragraph_midverse_offsets", "rp_paragraph_midverse_without_start", "rp_paragraph_midverse_note", "rp_paragraph_note", "web_paragraph_note", "web_paragraph_midverse", "sbl_variant_note", "rp_sbl_note", "tally"):
    print(k, json.dumps(pm[k], ensure_ascii=False))
def inr(r):
    c, v = map(int, r.replace("Rev.", "").replace(":", ".").split(".")[:2]); return (14, 1) <= (c, v) <= (17, 1) or (c, v) == (13, 18)
print("rp starts", [x for x in pm["rp_paragraph_starts"] if inr(x)])
print("web starts", [x for x in pm["web_paragraph_starts"] if inr(x)])
print("sbl sites", {k: v for k, v in pm["sbl_variant_sites"].items() if inr(k)})
print("diffs", [x for x in pm["rp_sbl_differences"] if inr(x)])
print("fn", {k: v for k, v in pm["web_footnote_verses"].items() if inr(k)})
