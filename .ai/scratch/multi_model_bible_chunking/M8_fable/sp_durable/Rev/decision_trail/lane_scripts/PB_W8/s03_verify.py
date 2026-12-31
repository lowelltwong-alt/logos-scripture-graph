# -*- coding: utf-8 -*-
# PB W8 boss lane: re-measure the byte facts the rulings rely on. Writes work\verify_out.txt and work\layer_out.txt.
import json, re, sys, unicodedata, traceback

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W8"
out = []
P = out.append

def load(path):
    d = {}
    for line in open(path, "r", encoding="utf-8", newline="\n").read().split("\n"):
        if "\t" in line:
            ref, txt = line.split("\t", 1)
            m = re.match(r"^Rev\.(\d+)\.(\d+)$", ref)
            if m:
                d[(int(m.group(1)), int(m.group(2)))] = txt
    return d

RP = load(SP + r"\Rev\Rev_rp.txt")
SBL = load(SP + r"\Rev\Rev_sbl.txt")

def fold(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").lower().replace("ς", "σ")
    return s

def toks(s):
    return [t for t in re.split(r"[^a-zα-ω]+", fold(s)) if t]

def sect(name, fn):
    P("")
    P("=== " + name)
    try:
        fn()
    except Exception:
        P("ERROR " + traceback.format_exc()[-700:])

def A():
    P("verses rp=%d sbl=%d" % (len(RP), len(SBL)))
    for cv in [(17,14),(17,15),(17,16),(18,7),(18,8),(18,9),(18,16),(18,17),(18,18),(18,19),(18,20),(18,21),(19,3),(19,5),(19,6),(19,7),(19,8),(19,9),(19,10),(21,5),(22,6),(14,13)]:
        P("RP  %d:%d %s" % (cv[0], cv[1], RP.get(cv)))
        if cv in [(17,15),(18,17),(19,3),(19,5),(19,6),(21,5),(22,6),(18,20),(18,8),(18,9)]:
            P("SBL %d:%d %s" % (cv[0], cv[1], SBL.get(cv)))
sect("A TEXT", A)

def B():
    for name, W in (("RP", RP), ("SBL", SBL)):
        hits = []
        for cv in sorted(W):
            if 17 <= cv[0] <= 19:
                n = sum(1 for t in toks(W[cv]) if "πορν" in t)
                if n:
                    hits.append("%d:%d x%d" % (cv[0], cv[1], n))
        P(name + " porn-stem ch17-19: " + ", ".join(hits))
sect("B HARLOT STEM", B)

def C():
    for name, W in (("RP", RP), ("SBL", SBL)):
        hits = []
        for cv in sorted(W):
            t = toks(W[cv])
            n = sum(1 for i in range(len(t) - 2) if t[i:i+3] == ["και", "λεγει", "μοι"])
            if n:
                hits.append("%d:%d x%d" % (cv[0], cv[1], n))
        P(name + " 'kai legei moi': " + ", ".join(hits))
        hits = [("%d:%d" % cv) for cv in sorted(W) if "γραψον" in toks(W[cv])]
        P(name + " grapson verses: " + ", ".join(hits))
        hits = [("%d:%d" % cv) for cv in sorted(W) if cv[0] == 19 and cv[1] <= 8 and "ημων" in toks(W[cv])]
        P(name + " hemon in 19:1-19:8: " + ", ".join(hits))
        hits = [("%d:%d" % cv) for cv in sorted(W) if "ἔκρινεν" in W[cv]]
        P(name + " bytes ἔκρινεν: " + ", ".join(hits))
        hits = [("%d:%d" % cv) for cv in sorted(W) if "εν πνευματι" in " ".join(toks(W[cv]))]
        P(name + " en pneumati: " + ", ".join(hits))
    see = {"ειδον", "ιδον", "ειδεσ", "ηκουσα"}
    for cv in sorted(RP):
        if (17, 1) <= cv <= (19, 11):
            t = toks(RP[cv])
            s = [x for x in t if x in see]
            lg = [x for x in t if x.startswith("λεγ") or x in ("ειπεν", "ειρηκεν", "ειρηκαν", "εκραξεν", "εκραζον")]
            if s or lg:
                P("  RP %d:%d see/hear=%s speech=%s" % (cv[0], cv[1], s, lg))
    P("RP 18:8 contains κρίνας: %s ; RP 19:10 slice: %s" % ("κρίνας" in RP[(18, 8)], RP[(19, 10)][:0]))
sect("C FORMULA COUNTS", C)

def D():
    pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", "r", encoding="utf-8"))
    P("keys: " + ", ".join("%s(%s%s)" % (k, type(v).__name__, len(v) if hasattr(v, "__len__") else "") for k, v in pm.items()))
    def inrange(ref, lo, hi):
        m = re.match(r"^Rev\.(\d+)\.(\d+)", ref)
        return bool(m) and lo <= (int(m.group(1)), int(m.group(2))) <= hi
    for k, v in pm.items():
        if isinstance(v, list):
            items = [x if isinstance(x, str) else json.dumps(x, ensure_ascii=False) for x in v]
        elif isinstance(v, dict):
            items = list(v.keys())
        else:
            continue
        sel = [x for x in items if inrange(x.strip('"{} '), (16, 21), (19, 11)) or re.search(r"Rev\.(16\.21|17\.|18\.|19\.([1-9]|10|11)\b)", x)]
        P("%s in 16:21-19:11 (%d): %s" % (k, len(sel), "; ".join(s[:60] for s in sel)[:900]))
sect("D PMARKS", D)

def E():
    inv = json.load(open(SP + r"\Rev\rev_device_inventory.json", "r", encoding="utf-8"))
    P("keys: " + ", ".join(inv.keys()))
    f = inv.get("formulae") or {}
    P("formulae type %s n=%d" % (type(f).__name__, len(f)))
    def show(k):
        e = f.get(k) if isinstance(f, dict) else next((x for x in f if x.get("key") == k or x.get("id") == k), None)
        if e is None:
            P("  %s: ABSENT" % k)
            return
        P("  %s: %s" % (k, json.dumps({a: b for a, b in e.items() if a in ("family", "verses_rp", "verses_sbl", "count_rp", "count_sbl", "role", "witness_disagreements")}, ensure_ascii=False)[:600]))
    for k in ("kai_edothe", "houtoi_hoi_logoi", "kyrios_ho_theos_ho_pantokrator", "pantokrator_any", "woe_ouai", "meta_tauta_ekousa", "nations_list_three_of_four"):
        show(k)
    if isinstance(f, dict):
        P("  keys with 'logoi' or 'true' or 'woe': " + ", ".join(k for k in f if re.search("logoi|true|woe|aleth|pisto", k)))
    c = inv.get("citation_sweep_constants") or {}
    P("constants keys: " + ", ".join(c.keys()))
    for k, v in c.items():
        if isinstance(v, list):
            sel = [x for x in v if isinstance(x, (list, tuple)) and len(x) == 2 and (17, 1) <= (x[0], x[1]) <= (19, 11)]
            if sel or k.startswith("TRUE") or k.startswith("WOE"):
                P("  %s in 17:1-19:11: %s%s" % (k, sel, (" ; ALL=" + json.dumps(v)) if k.startswith("TRUE") else ""))
sect("E DEVICE INVENTORY", E)

def F():
    for name, path, key in (("T1B", SP + r"\Rev\phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"), ("T3B", SP + r"\Rev\phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"), ("FXB", SP + r"\Rev\phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")):
        v = json.load(open(path, "r", encoding="utf-8")).get(key)
        P("%s.%s: %s n=%s" % (name, key, type(v).__name__, len(v) if v is not None else None))
        for i, x in enumerate(v or []):
            s = x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)
            P("  [%d] %s" % (i, s[:520]))
sect("F PHASE-0 BINDINGS", F)

ROWS = {}
LEM = []
HDR = {}
def G():
    global HDR
    n = 0
    with open(SP + r"\Rev\review\extracts\W8_word_study.v1.jsonl", "r", encoding="utf-8", newline="\n") as fh:
        for line in fh:
            if not line.strip():
                continue
            r = json.loads(line)
            n += 1
            if n == 1:
                HDR = r
                continue
            rid = None
            for k, v in r.items():
                if isinstance(v, str) and re.match(r"^(rp|sbl):Rev\.\d+\.\d+:\d+$", v):
                    rid = v
                    break
            if rid:
                ROWS[rid] = r
            else:
                LEM.append(r)
    P("lines=%d word_rows=%d lemma_rows=%d header_keys=%s" % (n, len(ROWS), len(LEM), list(HDR.keys())))
    P("SAMPLE word row rp:Rev.19.3:1: " + json.dumps(ROWS.get("rp:Rev.19.3:1"), ensure_ascii=False)[:1700])
    P("SAMPLE word row sbl:Rev.19.3:1: " + json.dumps(ROWS.get("sbl:Rev.19.3:1"), ensure_ascii=False)[:1300])
    if LEM:
        P("SAMPLE lemma row keys: " + json.dumps({k: (v if isinstance(v, (int, float, bool)) or v is None else (v[:80] if isinstance(v, str) else type(v).__name__ + str(len(v)))) for k, v in LEM[0].items()}, ensure_ascii=False)[:900])
sect("G EXTRACT SCHEMA", G)

def val(r, k):
    v = r.get(k)
    if isinstance(v, dict) and "value" in v:
        return v["value"]
    return v

def brief(rid):
    r = ROWS.get(rid)
    if r is None:
        return rid + " ABSENT"
    parts = [rid]
    for k in r:
        if re.search(r"surface|^word$|^form$|^text$|parse|lemma$|strong|^twin$|decode", k):
            v = r[k]
            s = json.dumps(v, ensure_ascii=False) if not isinstance(v, str) else v
            parts.append("%s=%s" % (k, s[:150]))
    return " | ".join(parts)

def H():
    for rid in ("rp:Rev.19.3:1", "sbl:Rev.19.3:1", "rp:Rev.19.3:2", "sbl:Rev.19.3:2", "rp:Rev.19.6:23", "rp:Rev.18.8:24", "rp:Rev.18.15:9", "rp:Rev.18.17:25", "rp:Rev.19.8:1", "rp:Rev.19.10:15"):
        P(brief(rid))
    def verse_rows(w, c, v):
        pre = "%s:Rev.%d.%d:" % (w, c, v)
        return sorted((k for k in ROWS if k.startswith(pre)), key=lambda k: int(k.rsplit(":", 1)[1]))
    def pc(rid):
        r = ROWS[rid]
        for k in r:
            if "parse_code" in k:
                return str(val(r, k))
        return "?"
    def sf(rid):
        r = ROWS[rid]
        for k in ("surface", "word", "form", "text", "token"):
            if k in r:
                return str(val(r, k))
        return "?"
    for (c, v) in ((18, 7), (18, 8), (18, 9)):
        ids = verse_rows("rp", c, v)
        P("rp %d:%d n=%d V/P tokens: %s" % (c, v, len(ids), "; ".join("%s %s %s" % (i.rsplit(":", 1)[1], sf(i), pc(i)) for i in ids if pc(i)[:2] in ("V-", "P-"))))
        P("   second-person codes: %s" % [i for i in ids if re.search(r"-2[SP]\b|2[SP]$", pc(i))])
    for w in ("rp", "sbl"):
        for (c, v) in ((18, 21), (18, 22), (18, 23)):
            ids = verse_rows(w, c, v)
            P("%s %d:%d verbs: %s" % (w, c, v, "; ".join("%s %s %s" % (i.rsplit(":", 1)[1], sf(i), pc(i)) for i in ids if pc(i).startswith("V"))))
    for (c, v) in ((19, 7), (19, 8), (19, 9)):
        ids = verse_rows("rp", c, v)
        P("rp %d:%d verbs: %s" % (c, v, "; ".join("%s %s %s" % (i.rsplit(":", 1)[1], sf(i), pc(i)) for i in ids if pc(i).startswith("V"))))
    g = [i for i in ROWS if i.startswith("rp:") and "G2919" in json.dumps(ROWS[i], ensure_ascii=False)[:1500]]
    P("rp word rows whose first 1500 chars hold G2919: %s" % sorted(g))
    for L in LEM:
        s = json.dumps(L, ensure_ascii=False)
        if '"G2919"' in s[:400]:
            bo = L.get("book_occurrences")
            P("lemma row G2919 head: %s" % s[:260])
            P("  book_occurrences: %s" % json.dumps(bo, ensure_ascii=False)[:700])
            break
    cnt = sum(1 for L in LEM if "K_AS_LEMMA_UNNUMBERED" in json.dumps(L, ensure_ascii=False))
    P("lemma rows holding K_AS_LEMMA_UNNUMBERED: %d" % cnt)
    # part-wide: identical surface, differing first letter of parse family between twins
    diff = []
    pairs = 0
    for i in sorted(ROWS):
        if not i.startswith("rp:"):
            continue
        tw = val(ROWS[i], "twin")
        if isinstance(tw, str) and tw in ROWS:
            pairs += 1
            if sf(i) == sf(tw):
                a, b = pc(i), pc(tw)
                if (a[:1] == "V") != (b[:1] == "V") or (a.startswith("ADV") and not b.startswith("D")) :
                    diff.append("%s %s [%s] vs [%s]" % (i, sf(i), a, b))
    P("twin pairs=%d ; identical surface with verb/non-verb or ADV/non-adverb split: %d : %s" % (pairs, len(diff), "; ".join(diff[:25])))
sect("H LAYER TOKENS", H)

def N():
    txt = open(SP + r"\Rev\Rev_web_clean.txt", "r", encoding="utf-8").read()
    for needle in ("A second said", "Fallen, fallen is Babylon the great"):
        i = txt.find(needle)
        P("WEB %r found=%s count=%d context=%r" % (needle, i >= 0, txt.count(needle), txt[max(0, i - 70):i + 40] if i >= 0 else ""))
sect("N WEB", N)

open(OUT + r"\work\verify_out.txt", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")

# ---- layer_recheck comparison
lo = []
for L in ("L2", "L2O"):
    d = json.load(open(SP + r"\Rev\review\landed\lens_%s_W8.json" % L, "r", encoding="utf-8"))
    cnt = {}
    for rc in d["rows_checked"]:
        for rec in rc.get("layer_recheck") or []:
            cnt[rec.get("verdict")] = cnt.get(rec.get("verdict"), 0) + 1
    lo.append("=== %s layer_recheck verdict counts: %s ; record keys: %s" % (L, cnt, sorted({k for rc in d["rows_checked"] for rec in (rc.get("layer_recheck") or []) for k in rec})))
    for rc in d["rows_checked"]:
        for n, rec in enumerate(rc.get("layer_recheck") or []):
            cl = rec.get("claim") or {}
            line = "%s %s #%d %s | %s | fid=%s | tok=%s | %s" % (L, rc["row_id"], n, rec.get("verdict"), cl.get("field"), rec.get("finding_id"), ",".join((rec.get("tokens") or [])[:4]), (cl.get("text") or "")[:150])
            lo.append(line)
            if rec.get("verdict") != "HOLDS":
                extra = {k: v for k, v in rec.items() if k not in ("claim", "tokens", "layer_rows", "verdict", "finding_id")}
                lo.append("    FULL claim: %s" % (cl.get("text") or ""))
                lo.append("    tokens: %s ; layer_rows: %s ; extra: %s" % (rec.get("tokens"), json.dumps(rec.get("layer_rows"), ensure_ascii=False)[:500], json.dumps(extra, ensure_ascii=False)[:600]))
        st = [c for c in rc["checks"] if c["step"].lower().startswith("8")]
        for c in st:
            lo.append("  %s %s step8: %s" % (L, rc["row_id"], c["result"][:700]))
        if rc["row_id"] in ("W8-002", "W8-003", "W8-007", "W8-008", "W8-010", "W8-011", "W8-012"):
            for c in rc["checks"]:
                if c["step"].lower().startswith("4"):
                    lo.append("  %s %s step4: %s" % (L, rc["row_id"], c["result"][:900]))
open(OUT + r"\work\layer_out.txt", "w", encoding="utf-8", newline="\n").write("\n".join(lo) + "\n")
print("verify_out lines=%d chars=%d ; layer_out lines=%d chars=%d" % (len(out), sum(len(x) for x in out), len(lo), sum(len(x) for x in lo)))
