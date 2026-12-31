import json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = SP + "\\Rev\\"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_PBRW4\work"
def verses(fn):
    d = {}
    for l in open(R + fn, encoding="utf-8").read().split("\n"):
        if "\t" in l:
            k, v = l.split("\t", 1)
            d[k] = v
    return d
RP = verses("Rev_rp.txt"); SBL = verses("Rev_sbl.txt")
def rows(part):
    return [json.loads(l) for l in open(WORK + "\\%s_rows.jsonl" % part, encoding="utf-8").read().split("\n") if l.strip()]
def key(ref):
    m = re.match(r"(?:Rev\.)?(\d+)[.:](\d+)", ref)
    return (int(m.group(1)), int(m.group(2)))
def inrange(ref, a, b):
    return key(a) <= key(ref) <= key(b)
GR = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e0f][\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2e00-\u2e0f ,.;·:\u2019\u02bc'()\[\]\u2014-]*[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2e00-\u2e0f]")
TOK = re.compile(r"(rp|sbl):Rev\.(\d+)\.(\d+)")
def greek_check(part, ids=None):
    tot = 0; bad = []
    for r in rows(part):
        if ids and r["decision_id"] not in ids:
            continue
        n = 0
        texts = []
        for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "literature_type_guess"):
            texts.append((f, r[f]))
        for i, e in enumerate(r["boundary_evidence_refs"]):
            texts.append(("refs[%d]" % i, e))
        for i, e in enumerate(r["observed_substrate_signals"]):
            texts.append(("sig[%d]" % i, e))
        cited = set()
        for f, t in texts:
            for m in TOK.finditer(t):
                cited.add((m.group(1), "Rev.%s.%s" % (m.group(2), m.group(3))))
        for f, t in texts:
            for m in GR.finditer(t):
                g = m.group(0).strip(" ,.;:()")
                n += 1
                # nearest following token within 40 chars, else any cited verse
                after = t[m.end():m.end() + 30]
                tm = re.match(r"\s*\((rp|sbl):Rev\.(\d+)\.(\d+)\)", after)
                ok = False
                if tm:
                    src = RP if tm.group(1) == "rp" else SBL
                    ok = g in src.get("Rev.%s.%s" % (tm.group(2), tm.group(3)), "")
                    how = "tok"
                if not ok:
                    for w, v in cited:
                        if g in (RP if w == "rp" else SBL).get(v, ""):
                            ok = True
                if not ok:
                    bad.append((r["decision_id"], f, g))
        tot += n
        print(part, r["decision_id"], "greek runs", n)
    print("TOTAL", tot, "FAIL", len(bad))
    for b in bad:
        print("  FAIL", b)
def inv():
    for r in rows("W4"):
        br = r["boundary_rationale"]
        m = re.search(r"Onset, near side of (\d+:\d+)/(\d+:\d+)", br)
        near = [e.split(" ")[0] for e in r["boundary_evidence_refs"] if "[WARRANT-onset:near]" in e]
        far = [e.split(" ")[0] for e in r["boundary_evidence_refs"] if "[WARRANT-onset:far]" in e]
        cn = [e.split(" ")[0] for e in r["boundary_evidence_refs"] if "[WARRANT-close:near]" in e]
        cf = [e.split(" ")[0] for e in r["boundary_evidence_refs"] if "[WARRANT-close:far]" in e]
        mc = re.search(r"Close, near side of (\d+:\d+)/(\d+:\d+)", br)
        i1 = br.find("Onset, near side"); i2 = br.find("Onset, far side")
        seg = br[i1:i2]
        t = TOK.search(seg)
        print(r["decision_id"], r["span"], "prose-onset-pair", m.groups() if m else None, "first tok after 'near side'", t.group(0) if t else None,
              "| refs near", near, "far", far, "| close prose", mc.groups() if mc else None, "refs close near", cn, "far", cf)
def marks(a, b):
    p = json.load(open(R + "pmarks_Rev.json", encoding="utf-8"))
    print("rp starts", [x for x in p["rp_paragraph_starts"] if inrange(x, a, b)])
    print("rp midverse offsets", {k: v for k, v in p["rp_paragraph_midverse_offsets"].items() if inrange(k, a, b)})
    print("web starts", [x for x in p["web_paragraph_starts"] if inrange(x, a, b)])
    print("web mid", [x for x in p["web_paragraph_midverse"] if inrange(x, a, b)])
    print("sbl signs", {k: v for k, v in p["sbl_variant_sites"].items() if inrange(k, a, b)})
    cov = [("Rev.%d.%d" % (c, v)) for c in range(key(a)[0], key(b)[0] + 1) for v in range(1, 30)]
    print("rp/sbl diff verses", [x for x in p["rp_sbl_differences"] if inrange(x, a, b)])
    print("web footnotes", {k: v for k, v in p["web_footnote_verses"].items() if inrange(k, a, b)})
    d = json.load(open(R + "rev_web_departures.v1.json", encoding="utf-8"))
    for e in d["departure_list"]:
        if inrange(e["ref"], a, b):
            print("departure", e["ref"], e.get("class"), e.get("subclass"), e.get("disclosure_line"))
def dev(a, b):
    d = json.load(open(R + "rev_device_inventory.json", encoding="utf-8"))
    first = True
    for k, e in d["formulae"].items():
        if first:
            print("formula entry keys", list(e.keys()))
            first = False
        s = json.dumps({kk: vv for kk, vv in e.items() if kk not in ("gloss", "pattern")}, ensure_ascii=False)
        hits = sorted(set(m.group(0) for m in re.finditer(r"Rev\.\d+\.\d+", s) if inrange(m.group(0), a, b)), key=key)
        if hits:
            print(e.get("family"), k, hits)
    cs = d["citation_sweep_constants"]
    for k, v in cs.items():
        if k.endswith("_PAIRS") and isinstance(v, list):
            h = [x for x in v if isinstance(x, list) and len(x) == 2 and key(a) <= tuple(x) <= key(b)]
            if h:
                print("PAIRS", k, h)
def ext(part):
    W = {}; L = {}
    with open(R + "review\\extracts\\%s_word_study.v1.jsonl" % part, encoding="utf-8") as f:
        for i, line in enumerate(f):
            if i == 0:
                continue
            o = json.loads(line)
            if "witness" in o:
                W[o["id"]] = o
            else:
                L[o["key"]] = o
    return W, L
def tok(part, ids):
    W, L = ext(part)
    for i in ids:
        if i.endswith(":*"):
            sel = sorted([k for k in W if k.startswith(i[:-1])], key=lambda k: int(k.rsplit(":", 1)[1]))
        else:
            sel = [i]
        for j in sel:
            o = W.get(j)
            if not o:
                print(j, "NOT IN EXTRACT"); continue
            pd = o.get("parse_decoded") or {}
            st = o.get("strongs") or {}
            tw = o.get("twin")
            print(j, o["token"], "| parse", (o.get("parse_code") or {}).get("value"), (o.get("parse_code") or {}).get("tier"), (o.get("parse_code") or {}).get("src"),
                  "| dec", pd.get("summary") or pd.get("value"), pd.get("tier"),
                  "| lemma", (o.get("lemma") or {}).get("value"), "| strongs", st.get("value"), st.get("tier"), st.get("key"),
                  "| keys", o.get("lexeme_keys"), "| twin", json.dumps(tw, ensure_ascii=False)[:160],
                  "| other", [k for k in o if k not in ("id", "ref", "witness", "index", "token", "aligned", "edition_word", "strongs", "parse_code", "parse_decoded", "lemma", "lexeme_keys", "twin")])
def lem(part, keys):
    W, L = ext(part)
    for k in keys:
        o = L.get(k)
        if not o:
            print(k, "NOT IN EXTRACT"); continue
        bo = o["book_occurrences"]
        print(k, o["kind"], "head", (o.get("headwords") or {}).get("value"), "| rp", bo["rp"]["count"], bo["rp"]["refs"][:12], "| sbl", bo["sbl"]["count"], bo["sbl"]["refs"][:12])
        lx = o.get("lexicon") or {}
        for name, e in (lx.items() if isinstance(lx, dict) else []):
            s = json.dumps(e, ensure_ascii=False)
            tiers = sorted(set(re.findall(r'"tier": "(\w+)"', s)))
            keys_ = sorted(set(re.findall(r'"key": "(\w+)"', s)))
            gl = re.findall(r'"(?:gloss|definition|text|entry)": "([^"]{0,260})', s)
            print("   ", name, "tiers", tiers, "keys", keys_, "|", (gl[0] if gl else s[:260]))
def cnt():
    c = json.load(open(WORK + "\\corr.json", encoding="utf-8"))
    cur = {}
    for part in ("W4", "W2"):
        for r in rows(part):
            cur[r["decision_id"]] = r
    for x in c:
        v = cur[x["row_id"]][x["field"]]
        if isinstance(v, str):
            n = v.count(x["old"])
            print(x["n"], x["row_id"], x["field"], "occurs", n)
            if n == 1:
                cur[x["row_id"]][x["field"]] = v.replace(x["old"], x["new"])
        else:
            print(x["n"], x["row_id"], x["field"], "whole-equal", v == x["old"])
            if v == x["old"]:
                cur[x["row_id"]][x["field"]] = x["new"]
def vs(w, refs):
    for r in refs:
        r2 = "Rev.%d.%d" % key(r)
        print(w, r2, (RP if w == "rp" else SBL).get(r2))
def web(a, b):
    out = []; c = None; on = False
    L = open(R + "Rev_web_clean.txt", encoding="utf-8").read().split("\n")
    print("web sample lines", [x[:50] for x in L[:6]])
def field(part, rid, f):
    for r in rows(part):
        if r["decision_id"] == rid:
            v = r[f]
            print(v if isinstance(v, str) else json.dumps(v, ensure_ascii=False, indent=0))
def grep(fn, pat, width=500):
    for i, l in enumerate(open(R + fn, encoding="utf-8").read().split("\n")):
        if re.search(pat, l):
            print(fn, i + 1, l[:int(width)])
cmd = sys.argv[1]; a = sys.argv[2:]
if cmd == "greek": greek_check("W4"); greek_check("W2", {"W2-003", "W2-006", "W2-007"})
elif cmd == "inv": inv()
elif cmd == "marks": marks(a[0], a[1])
elif cmd == "dev": dev(a[0], a[1])
elif cmd == "tok": tok(a[0], a[1:])
elif cmd == "lem": lem(a[0], a[1:])
elif cmd == "cnt": cnt()
elif cmd == "vs": vs(a[0], a[1:])
elif cmd == "web": web(a[0], a[1])
elif cmd == "field": field(a[0], a[1], a[2])
elif cmd == "grep": grep(*a)
