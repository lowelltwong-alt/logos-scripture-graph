import json, re, sys, unicodedata, importlib.util
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W3\work"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rl = importlib.util.module_from_spec(spec); spec.loader.exec_module(rl)
def load(f):
    d = {}
    for l in open(SP + "\\Rev\\" + f, encoding="utf-8", newline=""):
        l = l.rstrip("\r\n")
        if "\t" in l:
            a, b = l.split("\t", 1); d[a] = b
    return d
rp, sb = load("Rev_rp.txt"), load("Rev_sbl.txt")
webraw = open(SP + r"\Rev\Rev_web_clean.txt", encoding="utf-8").read()
SIG = "\u2e00\u2e01\u2e02\u2e03"
rows = [json.loads(l) for l in open(W + r"\W3_rows.jsonl", encoding="utf-8") if l.strip()]
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
diff = set(pm["rp_sbl_differences"]); signs = pm["sbl_variant_sites"]
GR = re.compile("[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e03][\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e03\u2019\u02bc ,\u00b7.;]*[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e03\u2019\u02bc]|[\u0370-\u03ff\u1f00-\u1fff]")
def sk(s): return rl.skeleton(s).split()
def sites(v):
    """skeleton word indexes of SBLGNT words that carry/stand in a sign"""
    out = set(); inside = False; i = 0
    for tok in sb[v].split():
        n = len(sk(tok))
        if "\u2e02" in tok: inside = True
        if inside or "\u2e00" in tok or "\u2e01" in tok:
            out.update(range(i, i + n))
        if "\u2e03" in tok: inside = False
        i += n
    return out
def contig(q, s):
    return [i for i in range(len(s) - len(q) + 1) if s[i:i + len(q)] == q]
tot = 0; badn = 0
summary = {}
for r in rows:
    rid = r["decision_id"]; seen = 0; bad = []; meet = {}
    webq = 0
    def test(q, space, ref, where):
        global tot, badn
        txt = (rp if space == "rp" else sb).get(ref)
        ok = txt is not None and q in txt
        tot += 1
        if not ok:
            badn += 1; bad.append((where, q, space, ref))
        if ok and space == "rp" and ref in diff | set(signs):
            a, s = sk(q), sk(sb[ref]); c = contig(a, s); st = sites(ref)
            hit = [i for i in c if set(range(i, i + len(a))) & st]
            if not c: meet[(ref, q)] = "NOT CONTIGUOUS IN SBL"
            elif hit: meet[(ref, q)] = "FALLS ON SIGN"
    for k, v in r.items():
        if k == "boundary_evidence_refs":
            for i, e in enumerate(v):
                m = re.match(r"(rp|sbl|web):(Rev\.\d+\.\d+)", e)
                for g in GR.findall(e):
                    g = g.strip(" ,.;\u00b7")
                    sp = m.group(1); sp = "rp" if sp == "web" else sp
                    seen += 1; test(g, sp, m.group(2), "refs[%d]" % i)
        elif isinstance(v, str):
            for m in GR.finditer(v):
                g = m.group(0).strip(" ,.;\u00b7")
                tail = v[m.end():m.end() + 60]
                t = re.match(r"[ ,.;\u00b7]*\((rp|sbl):(Rev\.\d+\.\d+)\)", tail)
                seen += 1
                if t: test(g, t.group(1), t.group(2), k)
                else:
                    tot += 1; badn += 1; bad.append((k, g, "UNCITED", tail[:40]))
            for m in re.finditer("\u201c([^\u201d]+)\u201d \\(web:Rev\\.(\\d+)\\.(\\d+)\\)", v):
                webq += 1
                print(rid, "WEB quote", m.group(1)[:60], "in file:", m.group(1) in webraw.replace("\n", " "), m.group(2), m.group(3))
    rep = re.search(r"Quotation check: (\d+) Greek and (\d+) WEB", r["device_notes"])
    print("\n==", rid, "greek strings", seen, "row reports", rep.groups(), "web", webq, "bad", len(bad))
    for b in bad: print("   BAD", b)
    for k, v in meet.items(): print("   MEET", v, k)
    a, b = [tuple(map(int, x.split(".")[1:])) for x in r["span"].split("-")]
    vs = ["Rev.%d.%d" % (a[0], n) for n in range(a[1], b[1] + 1)]
    print("   signs computed", [v[4:] for v in vs if any(c in sb[v] for c in SIG)], "pmarks", [v[4:] for v in vs if v in signs])
    print("   diffs computed", [v[4:] for v in vs if sk(rp[v]) != sk(sb[v])], "pmarks", [v[4:] for v in vs if v in diff])
    print("   rp starts", [v for v in vs if v in pm["rp_paragraph_starts"]], "mid", [v for v in vs if v in pm["rp_paragraph_midverse"]])
    nx = "Rev.%d.%d" % (b[0], b[1] + 1)
    print("   web starts", [v for v in vs + [nx, "Rev.5.1", "Rev.6.1"] if v in pm["web_paragraph_starts"]])
print("\nTOTAL", tot, "bad", badn)
for v in ["Rev.3.22", "Rev.4.9", "Rev.5.1", "Rev.5.11", "Rev.6.1"]:
    print(v, "rp start", v in pm["rp_paragraph_starts"], "sbl", signs.get(v), "diff", v in diff)
