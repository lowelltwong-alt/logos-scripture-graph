import json, os, re, sys
sys.dont_write_bytecode = True
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBF\work"
def rd(rel): return open(os.path.join(SP, rel), encoding="utf-8").read()
def tsv(rel):
    d = {}
    for ln in rd(rel).split("\n"):
        if "\t" in ln:
            k, v = ln.split("\t", 1); d[k[4:].replace(".", ":")] = v
    return d
RP = tsv("Rev\\Rev_rp.txt"); SBL = tsv("Rev\\Rev_sbl.txt")
PM = json.loads(rd("Rev\\pmarks_Rev.json"))
INV = json.loads(rd("Rev\\rev_device_inventory.json"))
PLAN = json.loads(rd("Rev\\strategy_plan_Rev.json"))
STRAT = rd("Rev\\book_strategy_Rev.md")
CSC = INV["citation_sweep_constants"]
ROLE = CSC["family_role"]
PIL = set(x[4:].replace(".", ":") for x in PM["rp_paragraph_starts"])
MID = {k[4:].replace(".", ":"): v for k, v in PM["rp_paragraph_midverse_offsets"].items()}
WEBP = set(x[4:].replace(".", ":") for x in PM["web_paragraph_starts"])
def _pairs(v):
    out = set()
    for p in v:
        if isinstance(p, (list, tuple)) and len(p) == 2: out.add("%s:%s" % (p[0], p[1]))
        elif isinstance(p, str): out.add(p[4:].replace(".", ":") if p.startswith("Rev.") else p)
    return out
FAM = {k[:-6]: _pairs(v) for k, v in CSC.items() if k.endswith("_PAIRS") and isinstance(v, list)}
def fams(v): return sorted(f for f, s in FAM.items() if v in s)
def info(verses):
    for v in verses:
        fs = fams(v)
        print("%-6s pil=%s mid=%s fam=%s" % (v, "Y" if v in PIL else "n", MID.get(v, "-"), ",".join("%s[%s]" % (f, str(ROLE.get(f, ROLE.get(f.replace("_SBL_ONLY", ""), "?")))[:5]) for f in fs)))
def has(v, s, w="rp"): return s in (RP if w == "rp" else SBL)[v]
def strat(pat, n=200):
    for i, ln in enumerate(STRAT.split("\n"), 1):
        if re.search(pat, ln): print("  strat L%d: %s" % (i, ln[:n]))
def rows(name):
    return [json.loads(l) for l in open(os.path.join(WORK, name), encoding="utf-8") if l.strip()]
def row(rid, name="after.jsonl"):
    for r in rows(name):
        if r["decision_id"] == rid: return r
def ctx(rid, field, pat, w=90, name="after.jsonl"):
    t = row(rid, name)[field]
    if isinstance(t, list): t = " || ".join(t)
    for m in re.finditer(pat, t):
        print("  %s.%s: ...%s..." % (rid, field, t[max(0, m.start() - w): m.end() + w]))
