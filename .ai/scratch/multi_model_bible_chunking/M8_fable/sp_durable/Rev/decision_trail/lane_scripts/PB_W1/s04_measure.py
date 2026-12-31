# Byte and layer measurements for the PB W1 ruling. Prints a summary only.
import json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W1"
def tsv(name):
    d = {}
    for line in open(SP + "\\Rev\\" + name, encoding="utf-8"):
        line = line.rstrip("\n")
        if "\t" in line:
            k, v = line.split("\t", 1); d[k] = v
    return d
RP, SBL, WEB = tsv("Rev_rp.txt"), tsv("Rev_sbl.txt"), tsv("Rev_web_clean.txt")
SIGNS = "⸀⸁⸂⸃⸄⸅"
rows = [json.loads(l) for l in open(OUT + r"\work\W1_rows.jsonl", encoding="utf-8").read().split("\n") if l.strip()]
G = r"[\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F" + SIGNS + r"’᾽]"
RUN = re.compile(G + r"+(?:[ ,;·.]+" + G + r"+)*")
TOK = re.compile(r"\((rp|sbl):(Rev\.\d+\.\d+)\)")
HEAD = re.compile(r"^(rp|sbl):(Rev\.\d+\.\d+) ")
def runs(row):
    out = []
    for fld in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "literature_type_guess"):
        s = row[fld]
        for m in RUN.finditer(s):
            t = TOK.match(s, m.end() + 1) if s[m.end():m.end() + 1] == " " else None
            out.append((fld, m.group(0), (t.group(1), t.group(2)) if t else None))
    for e in row["boundary_evidence_refs"]:
        h = HEAD.match(e)
        for m in RUN.finditer(e):
            out.append(("refs", m.group(0), (h.group(1), h.group(2)) if h else None))
    return out
tot = bad = unc = 0
quotes = {}
for r in rows:
    for fld, g, cite in runs(r):
        tot += 1
        if cite is None:
            unc += 1
            ok = any(g in v for v in RP.values()) or any(g in v for v in SBL.values())
        else:
            ok = g in (RP if cite[0] == "rp" else SBL).get(cite[1], "")
        if not ok:
            bad += 1; print("NOT FOUND", r["decision_id"], fld, g, cite)
        if cite and cite[0] == "rp":
            quotes.setdefault(r["decision_id"], []).append((fld, g, cite[1]))
print("GREEK RUNS total %d, not found %d, uncited %d" % (tot, bad, unc))
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
diff = [v for v in pm["rp_sbl_differences"] if v.startswith("Rev.1.") or v == "Rev.2.1"]
print("DIFF verses ch1+2:1:", diff)
print("RP starts ch1+2:1:", [v for v in pm["rp_paragraph_starts"] if v.startswith("Rev.1.") or v == "Rev.2.1"])
print("midverse 2:1:", pm["rp_paragraph_midverse"].get("Rev.2.1"), pm["rp_paragraph_midverse_offsets"].get("Rev.2.1"), "without_start:", pm["rp_paragraph_midverse_without_start"])
print("sbl sites ch1+2:1:", {k: v for k, v in pm["sbl_variant_sites"].items() if k.startswith("Rev.1.") or k == "Rev.2.1"})
print("RP 2:1 [:41]=%r | [41:51]=%r" % (RP["Rev.2.1"][:41], RP["Rev.2.1"][41:51]))
print("== RP quotations at difference verses or sign verses: contiguity in SBL")
for rid, qs in quotes.items():
    seen = set()
    for fld, g, v in qs:
        if (g, v) in seen: continue
        seen.add((g, v))
        if v in diff or v in pm["sbl_variant_sites"]:
            s = SBL.get(v, "")
            byte = g in s
            stripped = g in "".join(c for c in s if c not in SIGNS)
            print("  %s %s %-30s byte_in_sbl=%s in_sbl_signs_stripped=%s :: %s" % (rid, v, fld, byte, stripped, g))
for v in ("Rev.1.4", "Rev.1.5", "Rev.1.6", "Rev.1.8", "Rev.1.12", "Rev.1.16", "Rev.2.1"):
    print("RP ", v, RP[v]); print("SBL", v, SBL[v])
print("RP 1:19 tail %r | SBL 1:19 tail %r" % (RP["Rev.1.19"][-14:], SBL["Rev.1.19"][-14:]))
print("RP 1:20 head %r | SBL 1:20 head %r" % (RP["Rev.1.20"][:40], SBL["Rev.1.20"][:40]))
print("WEB 1:12:", WEB.get("Rev.1.12")); print("WEB 1:13:", WEB.get("Rev.1.13"))
inv = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
print("INV formulae keys with Rev.1.8:", [k for k, v in inv["formulae"].items() if '"Rev.1.8"' in json.dumps(v)])
k0 = next(iter(inv["formulae"])); print("INV formula sample keys:", k0, list(inv["formulae"][k0].keys()) if isinstance(inv["formulae"][k0], dict) else type(inv["formulae"][k0]))
csc = inv["citation_sweep_constants"]
print("INV *_PAIRS naming 1:8:", [k for k, v in csc.items() if isinstance(v, list) and any(x == [1, 8] or x == (1, 8) for x in v)])
print("INV *_PAIRS naming 1:12/1:17:", [k for k, v in csc.items() if isinstance(v, list) and any(x in ([1, 12], [1, 17]) for x in v)])
invtxt = open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8").read()
form = RP["Rev.1.8"].split()[7:11]
print("1:8 words 7-10:", " ".join(form), "| inventory holds 'λέγει κύριος':", " ".join(form[:2]) in invtxt, "| 'legei kyrios' ascii:", "legei kyrios" in invtxt.lower())
# layer
words, lem = {}, {}
with open(SP + r"\Rev\review\extracts\W1_word_study.v1.jsonl", encoding="utf-8") as f:
    for i, line in enumerate(f):
        if i == 0: continue
        o = json.loads(line)
        if "id" in o: words[o["id"]] = o
        else: lem[o["key"]] = o
def pc(i):
    w = words.get(i)
    if not w: return "<absent>"
    p = w.get("parse_code") or {}
    return "%s[%s %s]" % (p.get("value"), p.get("tier"), p.get("src"))
def tw(i):
    w = words.get(i); t = (w or {}).get("twin") or {}
    return t.get("value")
print("== LAYER tokens: id token parse | twin parse")
want = ["rp:Rev.1.8:0", "rp:Rev.1.8:1", "rp:Rev.1.8:7", "rp:Rev.1.8:8", "rp:Rev.1.8:10", "rp:Rev.1.9:0", "rp:Rev.1.9:17",
        "rp:Rev.1.12:0", "rp:Rev.1.12:1", "rp:Rev.1.12:2", "rp:Rev.1.12:5", "rp:Rev.1.12:11", "rp:Rev.1.12:12",
        "rp:Rev.1.17:1", "rp:Rev.1.17:2", "rp:Rev.1.17:4", "rp:Rev.1.17:18", "rp:Rev.1.20:0", "rp:Rev.1.20:1", "rp:Rev.1.20:12", "rp:Rev.1.20:14",
        "rp:Rev.1.7:0", "rp:Rev.1.18:7", "rp:Rev.1.2:11", "rp:Rev.1.7:23", "rp:Rev.1.10:10", "rp:Rev.1.10:13",
        "rp:Rev.1.14:8", "rp:Rev.1.14:11", "rp:Rev.1.14:17", "rp:Rev.1.15:6", "rp:Rev.1.15:14", "rp:Rev.1.16:22", "rp:Rev.1.17:9", "rp:Rev.1.17:19"]
for i in want:
    t = tw(i)
    print("  %s %s %s | %s %s" % (i, words[i]["token"] if i in words else "?", pc(i), t, pc(t) if t else ""))
print("== verb-coded tokens 1:13-1:16 by witness")
for wit in ("rp", "sbl"):
    hits = []
    for i, w in words.items():
        if w["witness"] == wit and w["ref"] in ("Rev.1.13", "Rev.1.14", "Rev.1.15", "Rev.1.16"):
            v = (w.get("parse_code") or {}).get("value") or ""
            if v.startswith("V"): hits.append("%s %s %s" % (i, w["token"], v))
    print("  ", wit, hits)
def low(d): return {k: str(v).lower() for k, v in (d or {}).items()} if isinstance(d, dict) else {}
npairs = ndiff = 0; dl = []
for i, w in words.items():
    if w["witness"] != "rp": continue
    t = tw(i)
    if not t or t not in words: continue
    npairs += 1
    a, b = low((w.get("parse_decoded") or {}).get("value")), low((words[t].get("parse_decoded") or {}).get("value"))
    for k in ("case", "gender", "number", "person", "mood"):
        if k in a and k in b and a[k] != b[k]:
            ndiff += 1; dl.append((i, t, k, a[k], b[k]))
print("TWIN pairs %d; decoded case/gender/number/person/mood value differences %d %s" % (npairs, ndiff, dl[:12]))
print("== Abbott-Smith entry keys of cited lemma rows")
for k in ("G1063", "G5034", "G2540", "G1451", "G3068", "G2064", "G3483", "G0281", "G3004", "G1125", "G3753", "G1563", "G3708", "G2400"):
    o = lem.get(k)
    if not o: print("  ", k, "<no lemma row in extract>"); continue
    print("  ", k, [(e.get("key"), e.get("tier")) for e in o["lexicon"].get("abbott_smith", [])], "tbesg gloss:", [e.get("columns", {}).get("gloss") for e in o["lexicon"].get("tbesg", [])][:2])
unn = [k for k, o in lem.items() if any(e.get("key") == "K_AS_LEMMA_UNNUMBERED" for e in o["lexicon"].get("abbott_smith", []))]
print("lemma rows in extract with a K_AS_LEMMA_UNNUMBERED Abbott-Smith entry:", len(unn), unn[:20])
print("== strategy lines")
for n, line in enumerate(open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8"), 1):
    l = line.lower()
    if ("no pilcrow" in l or "no verse-start pilcrow" in l or "never decides" in l or "informs" in l
            or "| interpretation" in l or "| oracle" in l or "| vision_report" in l or "| audition" in l or "one-verse" in l):
        print("  L%d: %s" % (n, line.strip()[:330]))
