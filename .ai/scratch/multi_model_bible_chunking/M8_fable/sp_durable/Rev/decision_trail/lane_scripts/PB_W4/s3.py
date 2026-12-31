import json, os, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W4\work"
out = open(os.path.join(W, "v_facts.txt"), "w", encoding="utf-8", newline="\n")
def P(*a):
    out.write(" ".join(str(x) for x in a) + "\n")
def wit(name):
    d = {}
    for ln in open(os.path.join(SP, "Rev", name), encoding="utf-8").read().split("\n"):
        if "\t" in ln:
            k, v = ln.split("\t", 1); d[k] = v
    return d
rp = wit("Rev_rp.txt"); sbl = wit("Rev_sbl.txt"); web = wit("Rev_web_clean.txt")
rows = {}
for ln in open(os.path.join(W, "W4_rows.jsonl"), encoding="utf-8").read().split("\n"):
    if ln.strip():
        r = json.loads(ln); rows[r["decision_id"]] = r
P("row keys", list(rows["W4-001"].keys()))
# context of needles
needles = [
 ("W4-002","boundary_rationale","and the red horse,"),
 ("W4-002","literature_type_guess","the red horse"),
 ("W4-002","device_notes","Which reading stands behind each sign is UNAVAILABLE"),
 ("W4-003","device_notes","The variant behind each sign cannot be recovered"),
 ("W4-003","strongest_rejected_alternative","I reject it because book_strategy_Rev.md section 2"),
 ("W4-004","boundary_rationale","Seen from the far side as well,"),
 ("W4-004","boundary_rationale","the fourth rider is given authority"),
 ("W4-004","device_notes","Their content is UNAVAILABLE,"),
 ("W4-004","device_notes","Greek runs"),
 ("W4-005","boundary_rationale","the fourth rider's grant ends 6:8"),
 ("W4-006","boundary_rationale","the sky and the earth's people answer the sixth seal"),
 ("W4-006","boundary_rationale","the kings speak,"),
 ("W4-006","device_notes","The referent is unchanged. RP reads"),
 ("W4-006","device_notes","the sign content is UNAVAILABLE"),
 ("W4-007","boundary_rationale","The command σφραγίσωμεν"),
 ("W4-007","boundary_rationale","The tribe list opens and closes on the same participle,"),
 ("W4-007","strongest_rejected_alternative","whom 7:3 orders to be sealed"),
 ("W4-007","strongest_rejected_alternative","but book_strategy_Rev.md section 6 reads the pilcrows of the tribe list as list items (EXTRACTED)"),
 ("W4-008","boundary_rationale","Each edge carries"),
 ("W4-008","device_notes","SBLGNT prints a sign at 7:9"),
 ("W4-009","boundary_rationale",", a narrative verb with a new subject,"),
 ("W4-009","boundary_rationale","There is no RP pilcrow at 8:1"),
 ("W4-009","strongest_rejected_alternative","with verbs I read as future,"),
 ("W4-009","device_notes","Which reading stands behind each sign is UNAVAILABLE"),
 ("W4-010","boundary_rationale","The seal's content is one clause,"),
 ("W4-010","boundary_rationale","By pmarks_Rev.json the RP paragraph that starts at 7:13"),
 ("W4-010","boundary_rationale","No RP pilcrow stands at 8:1"),
 ("W4-010","strongest_rejected_alternative","as one row, following the RP layout, so that"),
 ("W4-010","strongest_rejected_alternative","I reject the rival because"),
 ("W4-011","boundary_rationale","the angel casts the censer down, "),
 ("W4-011","boundary_rationale","which gen_w4_rows.py finds on the RP skeleton"),
 ("W4-011","device_notes","The reading behind that sign is UNAVAILABLE"),
 ("W4-011","strongest_rejected_alternative","I reject this rival because"),
]
for rid, f, n in needles:
    v = rows[rid][f]
    c = v.count(n)
    i = v.find(n)
    P("##", rid, f, "count", c, "::", v[max(0, i-260): i+len(n)+330].replace("\n", " ") if i >= 0 else "NOT FOUND")
P("== W4-010 SRA whole:", rows["W4-010"]["strongest_rejected_alternative"])
P("== W4-011 SRA whole:", rows["W4-011"]["strongest_rejected_alternative"])
P("== W4-008 rationale tail:", rows["W4-008"]["boundary_rationale"][-700:])
for rid in ("W4-006", "W4-010", "W4-007", "W4-008"):
    P("== refs", rid, json.dumps(rows[rid]["boundary_evidence_refs"], ensure_ascii=False))
# witness lines
for v in ("6.4","6.6","6.8","6.14","6.15","6.16","7.3","7.4","7.5","7.8","7.9","7.15","7.16","7.17","8.1","8.2","8.3","8.4","8.5"):
    P("RP", v, rp["Rev."+v]); P("SBL", v, sbl["Rev."+v])
P("WEB keys sample", list(web.keys())[:3], len(web))
for ln in open(os.path.join(SP, "Rev", "Rev_web_clean.txt"), encoding="utf-8").read().split("\n"):
    if re.match(r"\D*(Rev\.?\s*)?(6[.:]4|8[.:]5|6[.:]14)\b", ln[:14]): P("WEB", ln[:400])
# pmarks
pm = json.load(open(os.path.join(SP, "Rev", "pmarks_Rev.json"), encoding="utf-8"))
P("pmarks keys", list(pm.keys()))
def inrange(ref):
    m = re.match(r"Rev\.(\d+)\.(\d+)", ref); c, v = int(m.group(1)), int(m.group(2))
    return (5, 14) <= (c, v) <= (8, 6)
st = pm["rp_paragraph_starts"]
P("rp starts total", len(st), "chapter-first", [x for x in st if x.endswith(".1")], "in range", [x for x in st if inrange(x)])
mo = pm["rp_paragraph_midverse_offsets"]
P("midverse 7.5-7.8", {k: mo[k] for k in mo if k.startswith("Rev.7.")})
sv = pm["sbl_variant_sites"]
P("sbl sites type", type(sv).__name__)
if isinstance(sv, dict):
    P("sbl 7.9", sv.get("Rev.7.9"), "8.3", sv.get("Rev.8.3"), "7.10-12", [sv.get("Rev.7.%d" % i) for i in (10, 11, 12)])
# inventory
inv = json.load(open(os.path.join(SP, "Rev", "rev_device_inventory.json"), encoding="utf-8"))
def walk(o, path=""):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ("SEAL_ERCHOU_PAIRS", "SEAL_PAIRS", "AMEN_PAIRS", "DOXOLOGY_PAIRS", "AUDITION_PAIRS", "VISION_PAIRS"):
                P("inv", path + "/" + k, [x for x in v if (isinstance(x, list) and (5, 14) <= (x[0], x[1]) <= (8, 6))] if isinstance(v, list) else str(v)[:300])
            walk(v, path + "/" + k)
walk(inv)
dep = json.load(open(os.path.join(SP, "Rev", "rev_web_departures.v1.json"), encoding="utf-8"))
for d in dep["departure_list"]:
    if d.get("ref") == "Rev.6.14":
        dl = d["disclosure_line"]; P("dep 6.14 line:", dl, "| in W4-006 device_notes:", rows["W4-006"]["device_notes"].count(dl))
# strategy lines
for i, ln in enumerate(open(os.path.join(SP, "Rev", "book_strategy_Rev.md"), encoding="utf-8").read().split("\n"), 1):
    if ("AUDITION" in ln and "opens a row" in ln) or "eight mid-verse pilcrows" in ln or "no pilcrow at 8:1" in ln or "neither for nor against" in ln or "rests on" in ln and "difference" in ln:
        P("strat", i, ln[:700])
for i, ln in enumerate(open(os.path.join(SP, "Rev", "tools", "TOOLKIT.md"), encoding="utf-8").read().split("\n"), 1):
    if "manuscript" in ln.lower() or "behind a sign" in ln.lower() or "apparatus" in ln.lower():
        P("toolkit", i, ln[:600])
# extract
want = {"rp:Rev.6.4:4","sbl:Rev.6.4:4","rp:Rev.6.8:20","sbl:Rev.6.8:23","rp:Rev.6.14:15","rp:Rev.6.14:16","rp:Rev.7.3:2","rp:Rev.7.3:13","sbl:Rev.7.3:12","rp:Rev.7.5:5","rp:Rev.7.8:15","rp:Rev.7.11:5","sbl:Rev.7.11:5",
        "rp:Rev.7.15:2","rp:Rev.7.15:9","rp:Rev.7.15:24","rp:Rev.7.16:1","rp:Rev.7.16:4","rp:Rev.7.17:8","rp:Rev.7.17:11","rp:Rev.7.17:18","sbl:Rev.7.17:8","sbl:Rev.7.17:11","rp:Rev.8.1:2","rp:Rev.8.1:7","rp:Rev.8.1:8","rp:Rev.8.5:5","rp:Rev.8.5:15"}
n = 0; kinds = {}; shown = False; as_unnum = 0; nom81 = []; acc85 = []
with open(os.path.join(SP, "Rev", "review", "extracts", "W4_word_study.v1.jsonl"), encoding="utf-8") as f:
    for ln in f:
        n += 1
        if n == 1:
            h = json.loads(ln); P("extract header keys", list(h.keys())); continue
        if "K_AS_LEMMA_UNNUMBERED" in ln: as_unnum += 1
        r = json.loads(ln)
        rid = r.get("id") or r.get("word_id") or r.get("row_id")
        kinds[r.get("kind") or r.get("row_type") or ("word" if "parse_code" in r else "lemma")] = kinds.get(r.get("kind") or r.get("row_type") or ("word" if "parse_code" in r else "lemma"), 0) + 1
        if not shown and "parse_code" in ln:
            shown = True; P("sample word row keys", {k: str(v)[:80] for k, v in r.items()})
        if rid in want:
            P("W", rid, {k: (str(v)[:160]) for k, v in r.items() if k in ("surface", "form", "text", "parse_code", "parse_decoded", "lemma", "strongs", "tier", "src", "twin", "alt_parse", "parse_tier", "tiers")})
        if isinstance(rid, str) and rid.startswith("rp:Rev.8.1:") and "-N" in str(r.get("parse_code", "")): nom81.append((rid, r.get("parse_code")))
        if rid in ("G4442", "G4450") or r.get("key") in ("G4442", "G4450"):
            P("L", rid or r.get("key"), {k: str(v)[:260] for k, v in r.items() if k not in ("concordance",)})
P("extract lines", n, "kinds", kinds, "lines with K_AS_LEMMA_UNNUMBERED", as_unnum, "nominative-coded rp 8.1", nom81)
out.close()
print("ok")
