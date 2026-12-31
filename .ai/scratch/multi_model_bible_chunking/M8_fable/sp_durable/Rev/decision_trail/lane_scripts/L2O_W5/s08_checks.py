"""Tier-less sentences, sign-list equality, pilcrow disclosure, chapter-first absence claims, lexicon snippets."""
import json, re, sys
sys.dont_write_bytecode = True
SP = "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable"
W = "C:/Users/lowel/AppData/Local/Temp/claude/s/436798171448/scratchpad/rev_r/lane_L2O_W5/work"
sys.path.insert(0, SP + "/Rev/tools")
import rev_lib as R
pm = R.load_pmarks()
rows = [json.loads(l) for l in open(W + "/W5_rows.jsonl", encoding="utf-8")]
TIER = r"\((?:MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\)"
rp = {R._k(x) for x in pm["rp_paragraph_starts"]}; sb = {R._k(x) for x in pm["sbl_variant_sites"]}
df = {R._k(x) for x in pm["rp_sbl_differences"]}
for r in rows:
    sp = R.expand_ref_token(r["span"])
    nxt = (sp[-1][0], sp[-1][1] + 1)
    if nxt[1] > R.LAST_VERSE[nxt[0]]:
        nxt = (nxt[0] + 1, 1)
    signs = [v for v in sp if v in sb]
    m = re.search(r"(?:span: |sign at )((?:\d+:\d+(?:, )?)+)", r["device_notes"])
    said = [tuple(map(int, x.split(":"))) for x in re.findall(r"\d+:\d+", m.group(1))] if m else None
    marks = [v for v in sp + [nxt] if v in rp]
    named = {v: ("%d:%d" % v) in r["device_notes"] for v in marks}
    sig = sorted(x for x in r["observed_substrate_signals"] if "SBLGNT sign" in x)
    print(r["decision_id"], "signs", "EQUAL" if said == signs else ("DIFF", said, signs), "| nodiff-sign", [v for v in signs if v not in df],
          "| diff-nosign", [v for v in sp if v in df and v not in sb], "| RP marks onset/interior/next", marks, all(named.values()),
          "| signals field lists", len(sig), "of", len(signs))
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        s = r[f]
        s = s.split("Greek witnesses: Robinson-Pierpont")[0]
        parts = re.split(r"(?<=[.)])\s+(?=[A-Z0-9\u0370-\u1fff])", s)
        for p in parts:
            if p.strip() and not re.search(TIER, p):
                print("   NO TIER", f, "|", p[:260])
        for mm in re.finditer(r"[^.]*no RP pilcrow at (?:9:1|10:1|11:1)\b[^.]*\.(?:json)?[^.]*\.", s):
            print("   CH-FIRST ABSENCE", f, "|", mm.group(0)[:200])
lem = {}
with open(SP + "/Rev/review/extracts/W5_word_study.v1.jsonl", encoding="utf-8") as f:
    for l in f:
        if l.startswith('{"key"') or '"kind": "strongs"' in l[:80] or '"kind":"strongs"' in l[:80]:
            o = json.loads(l); lem[o["key"]] = o
def snip(key, pats):
    o = lem.get(key)
    if not o:
        print(key, "not in extract"); return
    for lx in ("abbott_smith", "tbesg"):
        for e in o["lexicon"][lx]:
            t = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", e["text"]))
            for p in pats:
                for m in list(re.finditer(p, t))[:2]:
                    print(key, lx, e["tier"], e["key"], "|", t[max(0, m.start() - 110):m.end() + 60])
snip("G1520", [r"ordinal", r"9[:.]12"])
snip("G1909", [r"10[:.]11", r"Re 10"])
for k in ("G4413", "G1208", "G5154", "G5067", "G3991", "G1623", "G1442"):
    snip(k, [r"ordin", r"[Nn]umer", r"first"])
snip("G4591", [r"x"])
