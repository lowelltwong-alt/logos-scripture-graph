import json, os, re, sys, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_PBRW4B\work"
def lines(f):
    return open(os.path.join(SP, "Rev", f), encoding="utf-8").read().split("\n")
def vmap(f):
    d = {}
    for l in lines(f):
        if "\t" in l:
            k, v = l.split("\t", 1); d[k] = v
    return d
RP = vmap("Rev_rp.txt"); SBL = vmap("Rev_sbl.txt")
mode = sys.argv[1]
def inrange(k, lo, hi):
    m = re.match(r"(?:Rev\.)?(\d+)[.:](\d+)", str(k))
    if not m: return False
    t = (int(m.group(1)), int(m.group(2)))
    return lo <= t <= hi
if mode == "struct":
    web = lines("Rev_web_clean.txt")
    print("WEB sample:", [ascii(l[:70]) for l in web[:6]])
    hits = [i for i, l in enumerate(web) if re.search(r"\b7[:.]1\b", l[:20])]
    print("WEB 7:1 hit idx", hits[:5], [ascii(web[i][:60]) for i in hits[:3]])
    pm = json.load(open(os.path.join(SP, "Rev", "pmarks_Rev.json"), encoding="utf-8"))
    for k in ("rp_paragraph_starts", "web_paragraph_starts", "web_paragraph_midverse", "rp_sbl_differences", "rp_paragraph_midverse_without_start"):
        v = pm[k]; print(k, "sample", v[:3], "| in 6:12-8:7:", [x for x in v if inrange(x if not isinstance(x, dict) else x.get("verse", x.get("ref", "")), (6, 12), (8, 7))])
    for k in ("rp_paragraph_midverse", "rp_paragraph_midverse_offsets", "sbl_variant_sites"):
        v = pm[k]; print(k, "| in 6:12-8:7:", {a: b for a, b in v.items() if inrange(a, (6, 12), (8, 7))})
    print("rp_paragraph_note", pm["rp_paragraph_note"]); print("midverse_note", pm["rp_paragraph_midverse_note"])
    di = json.load(open(os.path.join(SP, "Rev", "rev_device_inventory.json"), encoding="utf-8"))
    def walk(o, path, depth):
        if isinstance(o, dict):
            if depth < 2:
                for k, v in o.items():
                    print("  " * depth + str(k), type(v).__name__, (len(v) if hasattr(v, "__len__") else v) if not isinstance(v, str) else ascii(v[:80]))
                    walk(v, path + [k], depth + 1)
    walk(di, [], 0)
    sp = json.load(open(os.path.join(SP, "Rev", "strategy_plan_Rev.json"), encoding="utf-8"))
    print("plan keys", {k: type(v).__name__ for k, v in sp.items()})
if mode == "verses":
    lo = tuple(int(x) for x in sys.argv[2].split(".")); hi = tuple(int(x) for x in sys.argv[3].split("."))
    for k in RP:
        if inrange(k, lo, hi):
            print(k, "RP :", RP[k]); print(k, "SBL:", SBL.get(k))
if mode == "quotes":
    rows = [json.loads(l) for l in open(os.path.join(W, "W4_rows.jsonl"), encoding="utf-8").read().split("\n") if l.strip()]
    WEBTXT = "\n".join(lines("Rev_web_clean.txt"))
    for rid in sys.argv[2:]:
        r = [x for x in rows if x["decision_id"] == rid][0]
        blob = []
        for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "literature_type_guess"):
            blob.append((f, r[f]))
        for i, e in enumerate(r["boundary_evidence_refs"]):
            blob.append(("ref%d" % i, e if isinstance(e, str) else json.dumps(e, ensure_ascii=False)))
        for i, e in enumerate(r["observed_substrate_signals"]):
            blob.append(("sig%d" % i, e if isinstance(e, str) else json.dumps(e, ensure_ascii=False)))
        n = ok = 0; bad = []
        grk = r"[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2e00-\u2e2f]"
        for f, t in blob:
            for m in re.finditer(r"((?:%s)(?:%s|[ ,.;·\u0387\u037e\u2019\u02bc'()\[\]\-\u2014])*%s)" % (grk, grk, grk), t):
                run = m.group(1); tail = t[m.end():m.end() + 400]
                c = re.search(r"\((rp|sbl):Rev\.(\d+)\.(\d+)\)", tail)
                n += 1
                src = None
                if c:
                    d = RP if c.group(1) == "rp" else SBL
                    src = "%s:Rev.%s.%s" % (c.group(1), c.group(2), c.group(3))
                    line = d.get("Rev.%s.%s" % (c.group(2), c.group(3)), "")
                    if run in line: ok += 1; continue
                # fallback any verse
                found = [k for k in RP if run in RP[k]] or ["sbl:" + k for k in SBL if run in SBL[k]]
                bad.append((f, run, src, found[:3]))
            for m in re.finditer(r"\u201c([^\u201d]+)\u201d\s*\((web:Rev\.\d+\.\d+)\)", t):
                n += 1
                if m.group(1) in WEBTXT: ok += 1
                else: bad.append((f, m.group(1), m.group(2), "WEB?"))
        print(rid, "runs", n, "exact at cited verse", ok, "others:")
        for b in bad: print("   ", b)
        print("  CR bytes in row:", json.dumps(r, ensure_ascii=False).count("\r"), "| newline chars in fields:", sum(str(v).count("\n") for v in r.values()))
