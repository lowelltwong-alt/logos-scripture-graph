"""L1 W7 byte checks: Greek collation, WEB quotes, pilcrows, signs, devices, onset list, lexicon, tier words.
Reads pinned files read-only by exact path; prints a summary."""
import importlib.util, json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W7\work"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rl = importlib.util.module_from_spec(spec); spec.loader.exec_module(rl)
wit = rl.load_witnesses()
rows = [json.loads(l) for l in open(W + r"\W7_rows.jsonl", encoding="utf-8") if l.strip()]
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
dev = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
plan = json.load(open(SP + r"\Rev\strategy_plan_Rev.json", encoding="utf-8"))
out = []
P = out.append

def key(r):
    c, v = r.split(".")[1:]; return (int(c), int(v))
def order(cv):
    return cv[0] * 1000 + cv[1]
def span_pairs(span):
    a, b = span.split("-"); return key(a), key(b)
def verses_between(a, b):
    res = []; c, v = a
    while order((c, v)) <= order(b):
        res.append((c, v)); v += 1
        if v > rl.LAST_VERSE[c]: c, v = c + 1, 1
    return res
def nxt(cv):
    c, v = cv; v += 1
    if v > rl.LAST_VERSE[c]: c, v = c + 1, 1
    return (c, v)
def cvs(cv): return f"{cv[0]}:{cv[1]}"

# raw file facts
rp_raw = open(SP + r"\Rev\Rev_rp.txt", encoding="utf-8").read()
P(f"Rev_rp.txt pilcrow U+00B6 count: {rp_raw.count(chr(0xB6))}; CR count: {rp_raw.count(chr(13))}")

# Greek collation
GR = re.compile(r"[\u0370-\u03FF\u1F00-\u1FFF\u2E00-\u2E05](?:[\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F\u2E00-\u2E05 ,·\u0387;.']*[\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F\u2E00-\u2E05])?")
REFP = re.compile(r"^\s*\((rp|sbl|web):Rev\.(\d+)\.(\d+)\)")
REFH = re.compile(r"^(rp|sbl|web):Rev\.(\d+)\.(\d+)")
nstr = 0; bad = []
def texts(row):
    for k, v in row.items():
        if isinstance(v, str): yield k, v
        elif isinstance(v, list):
            for i, s in enumerate(v):
                if isinstance(s, str): yield f"{k}[{i}]", s
for row in rows:
    for fld, s in texts(row):
        head = REFH.match(s)
        for m in GR.finditer(s):
            q = m.group(0).rstrip(" ,.;·")
            if not q: continue
            nstr += 1
            rm = REFP.match(s[m.end():])
            if rm: sp_, c, v = rm.group(1), int(rm.group(2)), int(rm.group(3))
            elif head: sp_, c, v = head.group(1), int(head.group(2)), int(head.group(3))
            else: sp_, c, v = None, None, None
            if sp_ in ("rp", "sbl"):
                ok = q in wit[sp_].get((c, v), "")
            else:
                ok = False
            if not ok:
                where = [f"{w}:{cc}:{vv}" for w in ("rp", "sbl") for (cc, vv), t in wit[w].items() if q in t and 13 <= cc <= 17]
                bad.append((row["decision_id"], fld, q, f"{sp_}:{c}:{v}", where[:4]))
P(f"GREEK runs checked: {nstr}; not found at cited verse: {len(bad)}")
for b in bad: P(f"  GREEK-MISS {b}")

# WEB quotes in curly or single quotes followed by (web:...) or in device_notes
WQ = re.compile(r"[“']([^”']{3,80})[”']\s*(?:\((web):Rev\.(\d+)\.(\d+)\))?")
for row in rows:
    for fld, s in texts(row):
        for m in WQ.finditer(s):
            q = m.group(1)
            if GR.search(q): continue
            if m.group(2):
                cv = (int(m.group(3)), int(m.group(4)))
                P(f"WEBQ {row['decision_id']} {fld} {q!r} at {cvs(cv)} found={rl.web_quote_found(q, [wit['web'][cv]])}")
            else:
                hits = [cvs(k) for k, t in wit['web'].items() if 14 <= k[0] <= 16 and rl.web_quote_found(q, [t])]
                P(f"WEBQ-UNCITED {row['decision_id']} {fld} {q!r} found_in={hits[:5]}")

# Pilcrows, signs, differences per row
starts = set(key(r) for r in pm["rp_paragraph_starts"])
signs = {key(r): v for r, v in pm["sbl_variant_sites"].items()}
diffs = set(key(r) for r in pm["rp_sbl_differences"])
webp = set(key(r) for r in pm["web_paragraph_starts"])
fns = {key(r): v for r, v in pm["web_footnote_verses"].items()}
chapter_firsts_with_pilcrow = [k for k in starts if k[1] == 1]
P(f"RP pilcrow starts on a chapter's first verse: {len(chapter_firsts_with_pilcrow)}")
# onset list
def find_key(o, name):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == name: return v
            r = find_key(v, name)
            if r is not None: return r
    elif isinstance(o, list):
        for x in o:
            r = find_key(x, name)
            if r is not None: return r
    return None
cno = find_key(plan, "cal_no_onset")
cno_verses = None
if isinstance(cno, dict):
    for k, v in cno.items():
        if isinstance(v, list) and v and isinstance(v[0], str) and re.match(r"(Rev\.)?\d+[.:]\d+", v[0]):
            cno_verses = set((int(a), int(b)) for a, b in (re.findall(r"(\d+)[.:](\d+)", x)[0] for x in v)); P(f"cal_no_onset list key {k}: {len(cno_verses)}")
# device hits per verse (RP)
fam_of = {}
for fam, keys in dev["citation_sweep_constants"]["family_members"].items():
    for k in keys: fam_of.setdefault(k, set()).add(fam)
hits_rp = {}; hits_sbl = {}
for k, e in dev["formulae"].items():
    fams = fam_of.get(k, {e.get("family", "?") + ":" + k})
    for r in e.get("verses_rp", []): hits_rp.setdefault(key(r), set()).update(fams)
    for r in e.get("verses_sbl", []):
        if r != "Rev.12.18": hits_sbl.setdefault(key(r), set()).update(fams)
FAMS = set(dev["citation_sweep_constants"]["family_role"].keys())
for row in rows:
    a, b = span_pairs(row["span"]); vs = verses_between(a, b); after = nxt(b)
    alltext = json.dumps(row, ensure_ascii=False)
    P(f"--- {row['decision_id']} {cvs(a)}-{cvs(b)} parent={row['parent_collection'][:4]} type={row['unit_type']} conf={row['confidence']}")
    P(f"  first in cal_no_onset: {a in cno_verses if cno_verses else 'UNKNOWN'}")
    P(f"  RP pilcrows first/interior/after: first={a in starts} interior={[cvs(v) for v in vs[1:] if v in starts]} after({cvs(after)})={after in starts}")
    P(f"  SBL sign verses in span: {[cvs(v) for v in vs if v in signs]}; diff verses in span: {[cvs(v) for v in vs if v in diffs]}")
    P(f"  WEB fn verses in span: {[cvs(v) for v in vs if v in fns]}")
    dv = {cvs(v): sorted(hits_rp.get(v, [])) for v in [verses_between((a[0], a[1]), b)[0]] + vs[1:] + [after] if hits_rp.get(v)}
    P(f"  RP device hits span+after: {dv}")
    sd = {cvs(v): sorted(hits_sbl.get(v, set()) ^ hits_rp.get(v, set())) for v in vs + [after] if hits_sbl.get(v, set()) ^ hits_rp.get(v, set())}
    if sd: P(f"  RP/SBL device disagreement: {sd}")
    named = sorted(f for f in FAMS if re.search(r"\b" + f + r"\b", alltext))
    P(f"  families named by row: {named}")
    span_fams = set().union(*[hits_rp.get(v, set()) for v in vs]) if vs else set()
    P(f"  span families not named: {sorted(span_fams - set(named))}")
    # lexicon
    for fld in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "literature_type_guess"):
        s = row[fld]
        for m in re.finditer(r"\b(before|after|during|again|sequel|flashback|recapitulat\w*|parallel|restart\w*|later|earlier|meanwhile|precede\w*|then|preterist|historicist|futurist|idealist|millennial\w*|Rome|Roman|Nero|church|Israel|Jew\w*|Exodus|Joel|Isaiah|Daniel|Ezekiel|Jeremiah|Psalm\w*|Genesis|Zechariah|Moses|accounts for)\b", s):
            P(f"  LEX {fld}: ...{s[max(0, m.start()-70):m.end()+50]}...")
    # sentences without a tier word
    TIER = re.compile(r"\b(MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\b")
    for fld in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        for sent in re.split(r"(?<=[.)])\s+(?=[A-Z0-9ἀ-ῼΑ-Ω])", row[fld]):
            if not TIER.search(sent) and not sent.startswith(("Greek witnesses:", "World English Bible")):
                P(f"  NOTIER {fld}: {sent[:200]}")
open(W + r"\check_out.txt", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print(f"lines={len(out)} greek_checked={nstr} greek_miss={len(bad)}")
