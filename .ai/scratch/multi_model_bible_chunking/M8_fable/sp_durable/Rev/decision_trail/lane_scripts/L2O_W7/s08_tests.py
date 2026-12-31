"""Fact tests behind the W7 findings: pilcrow bytes, verse-final claims, repeated onset clause, device pairs, tierless sentences, lexicon probes."""
import json, re, sys
sys.path.insert(0, r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W7\work")
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W7\work"
def load(p):
    d = {}
    for l in open(p, encoding="utf-8", newline=""):
        l = l.rstrip("\n")
        if "\t" in l: k, v = l.split("\t", 1); d[k] = v
    return d
rp = load(SP + r"\Rev\Rev_rp.txt"); sb = load(SP + r"\Rev\Rev_sbl.txt")
rows = [json.loads(l) for l in open(W + r"\W7_rows.jsonl", encoding="utf-8") if l.strip()]
raw = open(SP + r"\Rev\Rev_rp.txt", encoding="utf-8", newline="").read()
print("T1 pilcrow U+00B6 in Rev_rp.txt:", raw.count("\u00b6"), "lines", len(rp))
for r in rows:
    hits = [s for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes") for s in re.split(r"(?<=\))\. ", r[f]) if "pilcrow" in s.lower() and "Rev_rp.txt" in s]
    hits += [s for s in r["boundary_rationale"].split(". ") if "pilcrow of RP falls" in s and s not in hits]
    print("   ", r["decision_id"], len(hits), [h[:75] for h in hits])
inv = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))["citation_sweep_constants"]
for v in ((14, 15), (14, 17), (14, 18), (15, 2), (16, 1), (16, 13), (16, 15), (16, 18), (15, 7)):
    print("T2 families at", v, [k for k, x in inv.items() if k.endswith("_PAIRS") and isinstance(x, list) and list(v) in x])
print("T2 roles", {k: inv["family_role"][k] for k in ("THEOPHANY_CATALOGUE", "AUDITION", "VISION", "BEATITUDE", "DOXOLOGY")})
q = "\u039a\u03b1\u1f76 \u1f04\u03bb\u03bb\u03bf\u03c2 \u1f04\u03b3\u03b3\u03b5\u03bb\u03bf\u03c2 \u1f10\u03be\u1fc6\u03bb\u03b8\u03b5\u03bd \u1f10\u03ba \u03c4\u03bf\u1fe6 \u03bd\u03b1\u03bf\u1fe6"
print("T3 clause of 14:17 in RP verses:", [k for k, v in rp.items() if " ".join(rp["Rev.14.17"].split()[:7]) in v], "first 4 words:", [k for k, v in rp.items() if " ".join(rp["Rev.14.17"].split()[:4]) in v])
GR = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff\u2019][\u0370-\u03ff\u1f00-\u1fff\u2019 ,.;\u00b7\u0387]*")
for r in rows:
    for e in r["boundary_evidence_refs"]:
        if re.search(r"\bends?\b|completes", e) and e.startswith("rp:"):
            ref = e.split(" ")[0][3:]; g = [m.group(0).strip(" ,") for m in GR.finditer(e)]
            fin = [rp[ref].rstrip(".;\u00b7,- ").endswith(x.rstrip(".;\u00b7,")) for x in g]
            if not all(fin): print("T4 not verse-final:", r["decision_id"], e[:60], list(zip(g, fin)), "| verse tail:", rp[ref][-60:])
TI = re.compile(r"\b(MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\b")
for r in rows:
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        for s in re.split(r"(?<=[.)'])(?<!Rev)\. |(?<=\)\.) |(?<='\.) ", r[f]):
            if s.strip() and not TI.search(s) and "attribution terms" not in s: print("T5 no tier:", r["decision_id"], f, s[:190])
        for s in re.findall(r"[^.]*against the RP wording quoted here", r[f]): print("T6", r["decision_id"], s[-110:])
lem = {}
for i, l in enumerate(open(SP + r"\Rev\review\extracts\W7_word_study.v1.jsonl", encoding="utf-8")):
    if i == 0: continue
    if l.startswith('{"key"'): o = json.loads(l); lem[o["key"]] = o
print("lemma rows", len(lem), "G2808 (closing verb) in extract:", "G2808" in lem)
for k in ("G2325", "G2326"):
    for src in ("abbott_smith", "tbesg", "lsj"):
        for e in lem[k]["lexicon"][src]:
            t = re.sub(r"<[^>]+>", "", e.get("text", "")); print("T7", k, src, e.get("tier"), e.get("key"), [t[max(0, m.start() - 35):m.end() + 25] for m in re.finditer(r"\b(corn|grain|crop|reap|mow|harvest)\b", t)][:4])
for k in ("G5480", "G3340", "G3025", "G0455", "G0243", "G0987", "G1096", "G3528", "G5603", "G5166"):
    if k in lem: print("T8", k, [re.sub(r"<[^>]+>", "", e["text"]).split("\t")[6:7] + re.sub(r"<[^>]+>", "", e["text"]).split("\t")[7:8] for e in lem[k]["lexicon"]["tbesg"]].__repr__()[:170])
