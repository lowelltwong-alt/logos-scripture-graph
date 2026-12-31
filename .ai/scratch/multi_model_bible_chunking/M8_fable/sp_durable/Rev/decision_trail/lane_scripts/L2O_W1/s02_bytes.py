import json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = SP + r"\Rev"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W1\work"
sys.path.insert(0, R + r"\tools")
import rev_lib
def tsv(n):
    return dict(l.split("\t", 1) for l in open(R + "\\" + n, encoding="utf-8", newline="").read().split("\n") if l.strip())
RP, SB = tsv("Rev_rp.txt"), tsv("Rev_sbl.txt")
rows = [json.loads(l) for l in open(W + r"\W1_rows_copy.jsonl", encoding="utf-8")]
SIGN = "\u2e00\u2e01\u2e02\u2e03\u2e04\u2e05"
GK = r"[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e05\u0300-\u036f]"
RUN = re.compile(GK + r"(?:[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e05\u0300-\u036f ,.;·\u2019\u02bc\u2014-]*" + GK + ")?")
sk = rev_lib.skeleton if hasattr(rev_lib, "skeleton") else rev_lib.greek_lib.skeleton
def strings(v, p=""):
    if isinstance(v, str): yield p, v
    elif isinstance(v, list):
        for i, x in enumerate(v): yield from strings(x, f"{p}[{i}]")
    elif isinstance(v, dict):
        for k, x in v.items(): yield from strings(x, f"{p}.{k}")
M = json.load(open(R + r"\pmarks_Rev.json", encoding="utf-8"))
diffs = set(M["rp_sbl_differences"])
out = []
tot = bad = 0
for r in rows:
    for f, v in r.items():
        for p, s in strings(v, f):
            entry = re.match(r"(rp|sbl|web):(Rev\.\d+\.\d+)", s) if p.startswith("boundary_evidence_refs") else None
            for m in RUN.finditer(s):
                q = m.group(0); tot += 1
                tail = re.match(r"\s*\((rp|sbl):(Rev\.\d+\.\d+)\)", s[m.end():])
                cite = tail or entry
                if not cite:
                    out.append(("NOCITE", r["decision_id"], p, q)); bad += 1; continue
                wit, ref = cite.group(1), cite.group(2)
                src = (RP if wit == "rp" else SB)[ref]
                ok = q in src
                bound = bool(re.search(r"(?<![^\W\d_])" + re.escape(q) + r"(?![^\W\d_])", src))
                info = ""
                if wit == "rp":
                    s1, s2 = sk(q), sk(SB[ref])
                    contig = (" " + s1 + " ") in (" " + s2 + " ")
                    # sign crossing: find skeleton words in SBL surface tokens
                    toks = SB[ref].split()
                    tsk = [sk(t) for t in toks]
                    qs = s1.split(); cross = None
                    flat = [(x, i) for i, t in enumerate(tsk) for x in t.split()]
                    fw = [x for x, _ in flat]
                    for i in range(len(fw) - len(qs) + 1):
                        if fw[i:i+len(qs)] == qs:
                            seg = toks[flat[i][1]:flat[i+len(qs)-1][1]+1]
                            cross = any(c in SIGN for t in seg for c in t)
                            break
                    if not contig or cross or ref in diffs:
                        info = f"diffverse={ref in diffs} sbl_contig={contig} sbl_sign={cross}"
                if not (ok and bound): bad += 1
                out.append(("OK" if ok and bound else "BAD", r["decision_id"], p, wit + ":" + ref, q, info))
open(W + r"\o_quotes.txt", "w", encoding="utf-8", newline="\n").write("\n".join(" | ".join(map(str, x)) for x in out))
print("greek runs", tot, "bad", bad)
for x in out:
    if x[0] != "OK" or x[-1]: print(" | ".join(map(str, x)))
# WEB quotes
web = {f"Rev.{c}.{v}": t for (c, v), t in rev_lib.load_web_clean().items()}
for r in rows:
    for f, v in r.items():
        for p, s in strings(v, f):
            for m in re.finditer("\u201c([^\u201d]+)\u201d\\s*\\((web):(Rev\\.\\d+\\.\\d+)\\)", s):
                print("WEBQ", r["decision_id"], p, m.group(1), m.group(3), m.group(1) in web[m.group(3)])
# marks
V = [f"Rev.1.{i}" for i in range(1, 21)] + ["Rev.2.1", "Rev.2.2"]
print("RPstart", [v for v in V if v in M["rp_paragraph_starts"]])
print("mid", {v: (M["rp_paragraph_midverse"].get(v), M["rp_paragraph_midverse_offsets"].get(v)) for v in V if v in M["rp_paragraph_midverse"]})
print("index of Tade in 2:1", RP["Rev.2.1"].index("Τάδε"), "end gives", RP["Rev.2.1"][:41])
print("sblsites", {v: M["sbl_variant_sites"][v] for v in V if v in M["sbl_variant_sites"]})
print("signs in bytes", [v for v in V if any(c in SIGN for c in SB[v])])
print("diffs", [v for v in V if v in diffs], "recomputed", [v for v in V if sk(RP[v]) != sk(SB[v])])
print("webfn", {v: M["web_footnote_verses"].get(v) for v in V if v in M["web_footnote_verses"]})
D = json.load(open(R + r"\rev_device_inventory.json", encoding="utf-8"))
C = D["citation_sweep_constants"]
print("const keys sample", [k for k in C if not k.endswith("PAIRS")])
for k, v in C.items():
    if k.endswith("_PAIRS"):
        h = [x for x in v if isinstance(x, (list, tuple)) and (x[0] == 1 or (x[0], x[1]) == (2, 1))]
        if h: print(k, h)
def walk(o, path=""):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == "witness_disagreements" and v:
                t = json.dumps(v, ensure_ascii=False)
                if re.search(r"1[.:]18\b", t): print("DISAG", path, t[:400])
            walk(v, path + "/" + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): walk(v, path + f"[{i}]")
walk(D)
DEP = json.load(open(R + r"\rev_web_departures.v1.json", encoding="utf-8"))
print("DEP refs", [d["ref"] for d in DEP["departure_list"]], json.dumps(DEP["routed_to_end_review"], ensure_ascii=False)[:500])
print("roles", {k: C["family_role"].get(k) for k in ("BEATITUDE", "EN_PNEUMATI", "AMEN", "DOXOLOGY", "VISION", "KAGO_IOANNES")} if "family_role" in C else "")
print("en_pneumati", [(k, {kk: v[kk] for kk in v if kk in ("family", "label", "role")}) for k, v in D["formulae"].items() if "pneum" in k or "amen" in k or "doxa" in k or "aion" in k])
