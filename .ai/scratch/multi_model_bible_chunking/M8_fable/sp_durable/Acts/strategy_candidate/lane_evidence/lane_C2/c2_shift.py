"""Lane C2: measure places where RP and SBLGNT put the same words on different sides of a verse boundary
(first words of RP v+1 found at the end of SBL v, or last words of RP v found at the start of SBL v+1).
Own accent stripping (unicodedata); output = refs + short skeleton slices only. Writes c2_boundary_shift.json (LF)."""
import json, re, unicodedata
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_C2"
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
def load(name):
    d, order = {}, []
    with open(SP + "\\Acts\\" + name, encoding="utf-8") as f:
        for ln in f.read().split("\n"):
            if "\t" in ln:
                r, t = ln.split("\t", 1); d[r] = t; order.append(r)
    return d, order
def sk(t):
    t = unicodedata.normalize("NFD", t)
    t = "".join(ch for ch in t if not unicodedata.combining(ch))
    t = re.sub(r"[\u2E00-\u2E03]", "", t).lower().replace("\u03c2", "\u03c3")
    return re.findall(r"[\u03b1-\u03c9]+", t)
rp, rpo = load("Acts_rp.txt"); sbl, _ = load("Acts_sbl.txt")
res = []
for i in range(len(rpo) - 1):
    a, b = rpo[i], rpo[i + 1]
    if a.split(".")[1] != b.split(".")[1]:
        pass
    if a not in sbl:
        continue
    ra, rb = sk(rp[a]), sk(rp[b])
    sa = sk(sbl[a]); sb = sk(sbl.get(b, ""))
    for k in (4, 3, 2):
        if len(rb) >= k and len(sa) >= k and sa[-k:] == rb[:k] and ra[-k:] != rb[:k]:
            res.append({"after": a[5:], "kind": "rp_next_head_at_sbl_end", "words": " ".join(rb[:k])}); break
    for k in (4, 3, 2):
        if sb and len(ra) >= k and sb[:k] == ra[-k:] and rb[:k] != ra[-k:]:
            res.append({"after": a[5:], "kind": "rp_tail_at_sbl_next_head", "words": " ".join(ra[-k:])}); break
with open(OUT + r"\c2_boundary_shift.json", "w", encoding="utf-8", newline="\n") as f:
    json.dump({"method": "skeleton compare at RP verse boundaries", "hits": res}, f, ensure_ascii=False, indent=1)
for h in res:
    print(h["after"], h["kind"], h["words"])
print("hits", len(res))
for r in ("Acts.5.39", "Acts.5.40", "Acts.15.17", "Acts.15.18", "Acts.23.25"):
    print(r[5:], "RP:", rp[r][-90:] if r != "Acts.5.40" and r != "Acts.15.18" else rp[r][:90])
    print(r[5:], "SBL:", sbl[r][-90:] if r != "Acts.5.40" and r != "Acts.15.18" else sbl[r][:90])
