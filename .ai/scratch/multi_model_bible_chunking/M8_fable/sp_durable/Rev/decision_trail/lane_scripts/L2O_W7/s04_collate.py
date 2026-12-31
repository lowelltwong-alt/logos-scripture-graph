"""Byte collation, witness-difference duty (rule 10 / C6), sign and mark facts for W7 rows. Writes only under work."""
import sys, json, re
sys.dont_write_bytecode = True
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W7\work"
sys.path.insert(0, SP + r"\Rev\tools")
import rev_lib as L
def load(p):
    d = {}
    for l in open(p, encoding="utf-8", newline=""):
        l = l.rstrip("\n")
        if "\t" in l:
            k, v = l.split("\t", 1); d[k] = v
    return d
rp = load(SP + r"\Rev\Rev_rp.txt"); sb = load(SP + r"\Rev\Rev_sbl.txt")
web = {f"Rev.{c}.{v}": t for (c, v), t in L.load_web_clean().items()}
sk = L.greek_lib.skeleton if hasattr(L, "greek_lib") else L.skeleton
rows = [json.loads(l) for l in open(W + r"\W7_rows.jsonl", encoding="utf-8") if l.strip()]
GR = r"[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e05\u0300-\u036f\u02bc\u2019]"
RUN = re.compile(r"(?:%s+)(?:[ ,.;\u00b7\u0387\u2014\-]*%s+)*" % (GR, GR))
def toks(v):
    """SBL words with sign flags"""
    out = []; span = False
    for w in v.split():
        fl = False
        if "\u2e02" in w: span = True
        if span or "\u2e00" in w or "\u2e01" in w: fl = True
        s = sk(w).split()
        for x in s: out.append((x, fl))
        if "\u2e03" in w: span = False
    return out
def duty(q, ref):
    qs = sk(q).split(); st = toks(sb[ref]); words = [a for a, _ in st]
    hits = [i for i in range(len(words) - len(qs) + 1) if words[i:i + len(qs)] == qs]
    if not hits: return "NOT_CONTIGUOUS"
    if all(any(st[j][1] for j in range(i, i + len(qs))) for i in hits): return "ON_SIGN"
    if any(any(st[j][1] for j in range(i, i + len(qs))) for i in hits): return "ONE_OF_SEVERAL_ON_SIGN"
    return "clear"
n = 0; bad = []; duties = []; alls = []
for r in rows:
    for f, v in r.items():
        items = v if isinstance(v, list) else [v]
        for idx, s in enumerate(items):
            if not isinstance(s, str): continue
            runs = [(m.start(), m.end(), m.group(0)) for m in RUN.finditer(s) if re.search(r"[\u0370-\u03ff\u1f00-\u1fff]", m.group(0))]
            for a, b, q in runs:
                q = q.strip(" ,.;")
                if f == "boundary_evidence_refs":
                    m = re.match(r"(rp|sbl|web):(Rev\.\d+\.\d+)", s)
                    face, ref = m.group(1), m.group(2)
                else:
                    m = re.match(r"[\s,.;\u00b7]*\((rp|sbl):(Rev\.\d+\.\d+)\)", s[b:])
                    face, ref = (m.group(1), m.group(2)) if m else (None, None)
                n += 1
                src = {"rp": rp, "sbl": sb}.get(face, {}).get(ref)
                ok = bool(src) and q in src
                rec = dict(row=r["decision_id"], field=f, idx=idx, q=q, face=face, ref=ref, ok=ok)
                if not ok: bad.append(rec)
                if face == "rp" and ok: rec["duty"] = duty(q, ref)
                alls.append(rec)
print("greek runs", n, "bad", len(bad))
for b in bad: print("BAD", b)
for r in rows:
    d = {}
    for x in alls:
        if x["row"] == r["decision_id"] and x.get("duty") not in (None, "clear"):
            d.setdefault((x["ref"], x["q"], x["duty"]), []).append(x["field"][:22])
    disc = sorted({(x["ref"], x["q"]) for x in alls if x["row"] == r["decision_id"] and x["face"] == "sbl"})
    a, b = [tuple(map(int, p.split(".")[1:])) for p in r["span"].split("-")]
    inn = [k for k in sb if a <= tuple(map(int, k.split(".")[1:])) <= b]
    sg = [k[4:] for k in inn if re.search("[\u2e00-\u2e05]", sb[k])]
    df = [k[4:] for k in inn if sk(sb[k]).split() != sk(rp[k]).split()]
    print("--", r["decision_id"], r["span"], "signs", sg, "diffs", df, "diff_no_sign", sorted(set(df) - set(sg)), "sign_no_diff", sorted(set(sg) - set(df)))
    for k, fs in d.items(): print("   DUTY", k, sorted(set(fs)))
    print("   SBL disclosed", disc)
json.dump(alls, open(W + r"\collation.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=0)
# WEB quotes and view
for r in rows:
    for f, v in r.items():
        for s in (v if isinstance(v, list) else [v]):
            if isinstance(s, str):
                for m in re.finditer(r"\u201c([^\u201d]+)\u201d \(web:(Rev\.\d+\.\d+)\)", s):
                    print("WEBQ", r["decision_id"], f, m.group(1), m.group(2), m.group(1) in web[m.group(2)])
open(W + r"\web_view.txt", "w", encoding="utf-8", newline="\n").write("\n".join(f"{k} {web[k]}" for k in web if (13, 18) <= tuple(map(int, k.split(".")[1:])) <= (17, 1)) + "\n")
