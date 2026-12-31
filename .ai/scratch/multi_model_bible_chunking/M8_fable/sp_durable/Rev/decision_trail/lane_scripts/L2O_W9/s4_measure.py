"""L2O W9 byte/mark/witness measurement. Reads pinned files read-only; prints a summary; writes work/s4_out.json."""
import importlib.util, json, re, sys, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W9\work"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rl = importlib.util.module_from_spec(spec); sys.modules["rev_lib"] = rl; spec.loader.exec_module(rl)
gl = sys.modules["greek_lib"]
skel = getattr(rl, "skeleton", None) or gl.skeleton
wit = rl.load_witnesses()
pm = rl.load_pmarks()
rows = [json.loads(l) for l in open(W + r"\W9_rows.jsonl", encoding="utf-8")]
REFTOK = re.compile(r"(?<![\w.])(web|rp|sbl):Rev\.(\d+)\.(\d+)(?:-Rev\.(\d+)\.(\d+))?")
SIGNS = "⸀⸁⸂⸃⸄⸅"

def k(r):
    c, v = r.replace("Rev.", "").split(".")
    return (int(c), int(v))

def order():
    return [(c, v) for c in sorted(rl.LAST_VERSE) for v in range(1, rl.LAST_VERSE[c] + 1)]
ORD = order(); IDX = {cv: i for i, cv in enumerate(ORD)}

def span_verses(span):
    a, b = span.split("-")
    return ORD[IDX[k(a)]: IDX[k(b)] + 1]

def verses_of(m):
    face = m.group(1); c1, v1 = int(m.group(2)), int(m.group(3))
    if m.group(4):
        vs = ORD[IDX[(c1, v1)]: IDX[(int(m.group(4)), int(m.group(5)))] + 1]
    else:
        vs = [(c1, v1)]
    return face, vs

out = {"collation": [], "bad": [], "diffquotes": [], "marks": {}, "departures": []}
nstr = 0
for r in rows:
    rid = r["decision_id"]
    fields = []
    for f, v in r.items():
        if isinstance(v, str): fields.append((f, None, v))
        elif isinstance(v, list):
            for i, s in enumerate(v):
                if isinstance(s, str): fields.append((f, i, s))
    for f, i, s in fields:
        toks = list(REFTOK.finditer(s))
        for m in rl.GREEK_RUN.finditer(s):
            run = m.group(0).strip(" ,.;·’'")
            if not run or not any(unicodedata.name(ch, "").startswith("GREEK") for ch in run):
                continue
            nxt = [t for t in toks if t.start() >= m.end()]
            prv = [t for t in toks if t.end() <= m.start()]
            t = nxt[0] if nxt else (prv[0] if prv else None)
            if t is None:
                out["bad"].append([rid, f, i, run, "NO_REF"]); continue
            face, vs = verses_of(t)
            if face == "web":
                out["bad"].append([rid, f, i, run, "WEB_FACE"]); continue
            hay = " ".join(wit[face].get(cv, "") for cv in vs)
            res = rl.collate(run, hay)
            nstr += 1
            rec = [rid, f, i, run, face, "%d.%d" % vs[0], res]
            if res != "byte":
                out["bad"].append(rec)
            # RP quote at a difference verse: contiguity / sign test in SBLGNT
            if face == "rp" and len(vs) == 1 and rl.ref(*vs[0]) in pm["rp_sbl_differences"]:
                sv = wit["sbl"][vs[0]]
                words = sv.split()
                sk = [skel(w).strip() for w in words]
                q = [w for w in skel(run).split() if w]
                hit = None
                flat = [(j, x) for j, w in enumerate(sk) for x in w.split()]
                fw = [x for _, x in flat]
                for a in range(len(fw) - len(q) + 1):
                    if fw[a:a + len(q)] == q:
                        hit = (flat[a][0], flat[a + len(q) - 1][0]); break
                if hit is None:
                    status = "NOT_CONTIGUOUS_IN_SBL"
                else:
                    seg = words[hit[0]: hit[1] + 1]
                    inside = any(ch in SIGNS for w in seg for ch in w)
                    # a ⸂ before the segment whose ⸃ falls inside or after also crosses
                    pre = " ".join(words[:hit[0]]); post = " ".join(words[hit[1] + 1:])
                    open_before = pre.count("⸂") > pre.count("⸃")
                    status = "ON_OR_ACROSS_SIGN" if (inside or open_before) else "CLEAN"
                disc = bool(re.search(r"sbl:Rev\.%d\.%d\b" % vs[0], json.dumps(r, ensure_ascii=False)))
                out["diffquotes"].append([rid, f, i, run, "%d.%d" % vs[0], status, disc])
print("greek strings checked:", nstr, "non-byte:", len(out["bad"]))
for b in out["bad"]: print("  BAD", b)
need = [d for d in out["diffquotes"] if d[5] != "CLEAN"]
print("rp quotes at diff verses:", len(out["diffquotes"]), "needing disclosure:", len(need))
for d in need: print("  NEED", d[0], d[1], d[4], d[5], "row has sbl token at verse:", d[6], "|", d[3][:60])

# marks per row
starts = set(pm["rp_paragraph_starts"]); mid = pm["rp_paragraph_midverse"]; sites = pm["sbl_variant_sites"]; diffs = set(pm["rp_sbl_differences"])
for r in rows:
    vs = span_verses(r["span"]); after = ORD[IDX[vs[-1]] + 1]; before = ORD[IDX[vs[0]] - 1]
    refs = [rl.ref(*cv) for cv in vs]
    m = {"first_start": rl.ref(*vs[0]) in starts, "interior_starts": [x for x in refs[1:] if x in starts],
         "after": [rl.ref(*after), rl.ref(*after) in starts], "mid": [x for x in refs if x in mid],
         "sites": [x.replace("Rev.", "") for x in refs if x in sites], "diffs": [x.replace("Rev.", "") for x in refs if x in diffs],
         "sites_without_diff": [x.replace("Rev.", "") for x in refs if x in sites and x not in diffs],
         "diffs_without_site": [x.replace("Rev.", "") for x in refs if x in diffs and x not in sites]}
    dn = r["device_notes"]
    ms = re.search(r"sbl_variant_sites: ([0-9:, ]+) \(", dn); md = re.search(r"wording differs at ([0-9:, and]+), from", dn)
    claim_sites = re.findall(r"\d+:\d+", ms.group(1)) if ms else None
    claim_diffs = re.findall(r"\d+:\d+", md.group(1)) if md else None
    m["claim_sites_ok"] = claim_sites == [x.replace(".", ":") for x in m["sites"]]
    m["claim_diffs_ok"] = claim_diffs == [x.replace(".", ":") for x in m["diffs"]]
    m["claim_sites"] = claim_sites; m["claim_diffs"] = claim_diffs
    out["marks"][r["decision_id"]] = m
    print(r["decision_id"], json.dumps(m, ensure_ascii=False))
# sbl sign verse sites detail and web departures
dep = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
for d in dep["departure_list"]:
    s = json.dumps(d, ensure_ascii=False)
    refs = re.findall(r"(?:Rev\.)?(\d+)[.:](\d+)", s)
    if any((int(c), int(v)) in IDX and IDX[(19, 10)] <= IDX[(int(c), int(v))] <= IDX[(21, 9)] for c, v in refs if 0 < int(c) <= 22 and int(v) > 0 and (int(c), int(v)) in IDX):
        out["departures"].append(d); print("DEP", s[:400])
print("departures keys sample:", list(dep["departure_list"][0].keys()))
json.dump(out, open(W + r"\s4_out.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
