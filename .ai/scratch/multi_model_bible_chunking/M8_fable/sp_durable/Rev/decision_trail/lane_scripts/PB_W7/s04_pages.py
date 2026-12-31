# PB W7: build per-row reading pages (row, measured facts, every lens finding, checks, layer records).
import json, os, re, sys, importlib.util, difflib, collections, unicodedata

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W7\work"

spec = importlib.util.spec_from_file_location("rev_lib", os.path.join(SP, r"Rev\tools\rev_lib.py"))
rev_lib = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rev_lib)
WIT = rev_lib.load_witnesses()
RP, SBL, WEB = WIT["rp"], WIT["sbl"], WIT["web"]


def J(rel):
    return json.load(open(os.path.join(SP, rel), encoding="utf-8"))


def is_greek_char(ch):
    o = ord(ch)
    return 0x0370 <= o <= 0x03FF or 0x1F00 <= o <= 0x1FFF or 0x0300 <= o <= 0x036F


PUNCT = set(" ,.;:\u00b7\u0387\u2019\u02bc'()\u2014\u2013-!?")
OPENERS = set("\u2e02\u2e04[\u27e6")
CLOSERS = set("\u2e03\u2e05]\u27e7")


def is_sign(ch):
    return not is_greek_char(ch) and ch not in PUNCT


def clean_tok(t):
    return unicodedata.normalize("NFC", "".join(c for c in t if is_greek_char(c)))


def skel(t):
    """Accent-, case- and punctuation-free Greek letters of a token (own skeleton, for the contiguity test)."""
    d = unicodedata.normalize("NFD", t)
    d = "".join(c for c in d if 0x0370 <= ord(c) <= 0x03FF or 0x1F00 <= ord(c) <= 0x1FFF)
    return d.lower().replace("ς", "σ")


def nosign(s):
    return re.sub(r" +", " ", "".join(c for c in s if not is_sign(c) or c == " ")).strip()


def sbl_status(run, key):
    """Where an RP run stands in the SBLGNT verse: CONTIG | ON_SIGN | NOT_CONTIG, with the collate words."""
    s = SBL.get(key)
    if s is None:
        return "no-sbl-verse"
    raw = s.split()
    cl = [skel(t) for t in raw]
    rt = [skel(t) for t in run.split()]
    rt = [t for t in rt if t]
    depth = 0
    inpair = []
    for t in raw:
        d0 = depth
        has = False
        for c in t:
            if c in OPENERS:
                depth += 1
                has = True
            elif c in CLOSERS:
                depth -= 1
                has = True
            elif is_sign(c):
                has = True
        inpair.append(has or d0 > 0)
    idx = [i for i, t in enumerate(cl) if t]
    seq = [cl[i] for i in idx]
    hit = None
    for a in range(len(seq) - len(rt) + 1):
        if seq[a:a + len(rt)] == rt:
            hit = a
            break
    c_raw = rev_lib.collate(run, s)
    c_ns = rev_lib.collate(run, nosign(s))
    if hit is None:
        return "NOT_CONTIG(collate raw=%s nosign=%s)" % (c_raw, c_ns)
    cov = idx[hit:hit + len(rt)]
    onsign = any(inpair[i] for i in cov)
    return ("ON_SIGN" if onsign else "CONTIG") + "(collate raw=%s nosign=%s)" % (c_raw, c_ns)


def refkey(s):
    m = re.match(r"Rev\.(\d+)\.(\d+)$", s)
    return (int(m.group(1)), int(m.group(2)))


def rname(k):
    return "Rev.%d.%d" % k


ALL = sorted(RP.keys())
PART = [k for k in ALL if (14, 1) <= k <= (16, 21)]
VIEW = [(13, 18)] + PART + [(17, 1)]

L = "[\u0370-\u03FF\u1F00-\u1FFF]"
WORD = L + "(?:" + L + "|[\u0300-\u036F\u2019\u02BC])*"
RUN = re.compile(WORD + "(?:[,.;\u00b7\u0387]? " + WORD + ")*")
TOK = re.compile(r"\b(rp|sbl|web):Rev\.(\d+)\.(\d+)")
WTOK = re.compile(r"\b(?:rp|sbl):Rev\.\d+\.\d+:\d+")

rows = [json.loads(l) for l in open(os.path.join(WORK, "W7_rows.jsonl"), encoding="utf-8").read().split("\n") if l.strip()]
lens = {ln: J(r"Rev\review\landed\lens_%s_W7.json" % ln) for ln in ["L1", "L1F", "L2", "L2O"]}
pm = J(r"Rev\pmarks_Rev.json")
dev = J(r"Rev\rev_device_inventory.json")
dep = J(r"Rev\rev_web_departures.v1.json")
plan = J(r"Rev\strategy_plan_Rev.json")

# extract
words, lemmas = {}, {}
with open(os.path.join(SP, r"Rev\review\extracts\W7_word_study.v1.jsonl"), encoding="utf-8") as f:
    f.readline()
    for line in f:
        r = json.loads(line)
        if "id" in r and "token" in r:
            words[r["id"]] = r
        else:
            lemmas[r["key"]] = r


def word_line(wid):
    w = words.get(wid)
    if not w:
        return "%s: NOT IN EXTRACT" % wid
    parts = [wid, w["token"]]
    for k, v in w.items():
        if k in ("id", "ref", "witness", "index", "token", "aligned", "edition_word"):
            continue
        if isinstance(v, dict) and "value" in v:
            val = v["value"]
            if k == "parse_decoded":
                val = v.get("summary") or val
            sval = val if isinstance(val, str) else json.dumps(val, ensure_ascii=False)
            extra = ""
            for kk in v:
                if kk not in ("value", "tier", "src", "key", "summary", "line", "rule"):
                    extra += " %s=%s" % (kk, json.dumps(v[kk], ensure_ascii=False)[:120])
            parts.append("%s=%s(%s,%s)%s" % (k, sval[:90], v.get("tier", "?"), v.get("src", v.get("rule", "")), extra))
        else:
            parts.append("%s=%s" % (k, json.dumps(v, ensure_ascii=False)[:120]))
    return " | ".join(parts)


# device hits per verse
acc = collections.defaultdict(set)
REFRE = re.compile(r"^Rev\.\d+\.\d+$")


def walk(node, path):
    if isinstance(node, dict):
        for k, v in node.items():
            if isinstance(k, str) and REFRE.match(k):
                acc[k].add(path[0] + ":" + (path[-1] if len(path) > 1 else "") + "{k}")
            walk(v, path + [str(k)])
    elif isinstance(node, list):
        for x in node:
            walk(x, path)
    elif isinstance(node, str) and REFRE.match(node):
        acc[node].add(path[0] + ":" + (path[-1] if len(path) > 1 else ""))


for name, fobj in dev["formulae"].items():
    walk(fobj, [name])


def marks_line(k):
    r = rname(k)
    out = []
    for key, v in pm.items():
        if isinstance(v, list) and r in v:
            out.append(key)
        elif isinstance(v, dict) and r in v:
            out.append("%s=%s" % (key, json.dumps(v[r], ensure_ascii=False)[:80]))
    return ", ".join(out) if out else "-"


def diff_line(k):
    a = RP[k].split()
    b = SBL[k].split()
    sm = difflib.SequenceMatcher(None, [clean_tok(t) for t in a], [clean_tok(t) for t in b], autojunk=False)
    ops = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != "equal":
            ops.append("rp[%d:%d]<%s> / sbl[%d:%d]<%s>" % (i1, i2, " ".join(a[i1:i2]), j1, j2, " ".join(b[j1:j2])))
    signs = ["sbl[%d]<%s>" % (j, t) for j, t in enumerate(b) if any(is_sign(c) for c in t)]
    return ("DIFF " + "; ".join(ops) if ops else "same words") + " || SIGN TOKENS: " + (", ".join(signs) if signs else "none")


def span_keys(span):
    a, b = span.split("-")
    ka, kb = refkey(a), refkey(b)
    return [k for k in ALL if ka <= k <= kb]


def fields_of(r):
    out = []
    for fld in ["boundary_rationale", "strongest_rejected_alternative", "device_notes", "literature_type_guess"]:
        out.append((fld, r[fld]))
    for i, e in enumerate(r["boundary_evidence_refs"]):
        out.append(("boundary_evidence_refs[%d]" % i, e))
    for i, e in enumerate(r["observed_substrate_signals"]):
        out.append(("observed_substrate_signals[%d]" % i, e))
    return out


def field_value(r, fld):
    v = r.get(fld)
    return v


sizes = {}
total_runs = 0
total_miss = 0
for ri, r in enumerate(rows, 1):
    o = []
    P = lambda *a: o.append(" ".join(str(x) for x in a))
    rid = r["decision_id"]
    keys = span_keys(r["span"])
    i0 = ALL.index(keys[0])
    i1 = ALL.index(keys[-1])
    win = ALL[max(0, i0 - 1):i1 + 2]
    P("=== ROW", rid, r["span"], "| unit_type", r["unit_type"], "| confidence", r["confidence"], "|", r["parent_collection"])
    for k in ["literature_type_guess", "strong_or_hebrew_tags_used", "wj_or_red_letter_considered", "frontier_flag_considered",
              "non_authorizing", "review_status", "language", "writer_attempt_id", "model_id", "chunk_index_in_book"]:
        P("  %s: %s" % (k, json.dumps(r[k], ensure_ascii=False)))
    P("[boundary_rationale]", r["boundary_rationale"])
    P("[strongest_rejected_alternative]", r["strongest_rejected_alternative"])
    P("[device_notes]", r["device_notes"])
    for i, e in enumerate(r["boundary_evidence_refs"]):
        P("[ref %d]" % i, e)
    P("[signals]", json.dumps(r["observed_substrate_signals"], ensure_ascii=False))
    P("")
    P("--- FACTS (measured by s04_pages.py from the pinned files)")
    for k in win:
        tag = "IN " if k in keys else "ADJ"
        P(tag, rname(k), "RP:", RP[k])
        P("   ", "WEB:", WEB[k])
        P("   ", "SBL vs RP:", diff_line(k))
        P("   ", "MARKS:", marks_line(k))
        d = sorted(set(x.split(":")[0] for x in acc.get(rname(k), [])))
        P("   ", "DEVICES:", (", ".join(d)) if d else "-")
    for e in dep["departure_list"]:
        s = json.dumps(e, ensure_ascii=False)
        if any(rname(k) in s for k in keys):
            P("DEPARTURE:", s[:600])
    P("")
    P("--- GREEK RUNS in the row (run | field | cited token | found?); a refs run already shown with the same token is not repeated")
    shown = set()
    for fld, txt in fields_of(r):
        first_tok = TOK.match(txt)
        for m in RUN.finditer(txt):
            run = m.group(0).rstrip("\u2019")
            total_runs += 1
            a2 = TOK.search(txt, m.end(), min(len(txt), m.end() + 40))
            ck = (run, a2.group(0) if (a2 and a2.start() - m.end() <= 12) else (first_tok.group(0) if first_tok else None))
            if ck in shown and (run in RP.get((0, 0), "") or True) and any(run in src.get(k, "") for src in (RP, SBL) for k in win):
                continue
            shown.add(ck)
            after = TOK.search(txt, m.end(), min(len(txt), m.end() + 40))
            cited = None
            if after and after.start() - m.end() <= 12:
                cited = after
            elif first_tok and fld.startswith("boundary_evidence_refs"):
                cited = first_tok
            rp_in = [rname(k) for k in win if run in RP[k]]
            sbl_in = [rname(k) for k in win if run in SBL[k]]
            line = "%s | %s" % (run, fld)
            if cited:
                wname, c, v = cited.group(1), int(cited.group(2)), int(cited.group(3))
                src = {"rp": RP, "sbl": SBL, "web": WEB}[wname]
                ok = run in src.get((c, v), "")
                line += " | %s:Rev.%d.%d %s" % (wname, c, v, "OK" if ok else "MISS")
                if not ok:
                    total_miss += 1
                if wname == "rp" and ok:
                    line += " | SBL there: " + sbl_status(run, (c, v))
            else:
                line += " | (no token) rp_in=%s sbl_in=%s" % (rp_in, sbl_in)
                if not rp_in and not sbl_in:
                    anyrp = [rname(k) for k in ALL if run in RP[k]][:3]
                    anysb = [rname(k) for k in ALL if run in SBL[k]][:3]
                    line += " book_rp=%s book_sbl=%s" % (anyrp, anysb)
                    if not anyrp and not anysb:
                        total_miss += 1
                for nm in rp_in:
                    line += " | SBL@%s: %s" % (nm, sbl_status(run, refkey(nm)))
            P(line)
    P("")
    P("--- FINDINGS on this row")
    spans = []
    tokens_wanted = []
    for ln in ["L1", "L1F", "L2", "L2O"]:
        for f in lens[ln]["findings"]:
            if f["row_id"] != rid:
                continue
            P("## %s | %s | tier-class %s | field %s" % (f["id"], f["kind"], f["tier"], f["field"]))
            ev = f["evidence"] if isinstance(f["evidence"], list) else [f["evidence"]]
            for e in ev:
                P("   ev:", e if isinstance(e, str) else json.dumps(e, ensure_ascii=False))
                tokens_wanted += WTOK.findall(e if isinstance(e, str) else json.dumps(e, ensure_ascii=False))
            ec = f.get("exact_correction")
            if ec:
                fld = ec.get("field", f["field"])
                cur = field_value(r, fld)
                old = ec.get("old")
                if isinstance(cur, str) and isinstance(old, str):
                    n = cur.count(old)
                    pos = cur.find(old)
                    P("   CORR field=%s count_old=%d pos=%d-%d" % (fld, n, pos, pos + len(old)))
                    spans.append((fld, pos, pos + len(old), f["id"]))
                elif isinstance(cur, list):
                    hit = [i for i, x in enumerate(cur) if isinstance(old, str) and old in x]
                    eq = cur == old
                    P("   CORR field=%s (list) whole_equal=%s old_in_elements=%s" % (fld, eq, hit))
                else:
                    P("   CORR field=%s cur_type=%s" % (fld, type(cur).__name__))
                P("   OLD:", old if isinstance(old, str) else json.dumps(old, ensure_ascii=False))
                P("   NEW:", ec.get("new") if isinstance(ec.get("new"), str) else json.dumps(ec.get("new"), ensure_ascii=False))
                newtxt = ec.get("new") if isinstance(ec.get("new"), str) else json.dumps(ec.get("new"), ensure_ascii=False)
                oldtxt = old if isinstance(old, str) else json.dumps(old, ensure_ascii=False)
                chk = []
                for m in RUN.finditer(newtxt):
                    run = m.group(0).rstrip("’")
                    if run in oldtxt:
                        continue
                    after = TOK.search(newtxt, m.end(), min(len(newtxt), m.end() + 40))
                    if after and after.start() - m.end() <= 12:
                        src = {"rp": RP, "sbl": SBL, "web": WEB}[after.group(1)]
                        ok = run in src.get((int(after.group(2)), int(after.group(3))), "")
                        chk.append("%s@%s:%s.%s=%s" % (run, after.group(1), after.group(2), after.group(3), "OK" if ok else "MISS"))
                    else:
                        chk.append("%s (no token; rp %s; sbl %s)" % (run, [rname(k) for k in VIEW if run in RP[k]][:4],
                                                                   [rname(k) for k in VIEW if run in SBL[k]][:4]))
                if chk:
                    P("   NEW-GREEK not in old:", " ; ".join(chk))
                for kk in ec:
                    if kk not in ("field", "old", "new"):
                        P("   corr.%s: %s" % (kk, json.dumps(ec[kk], ensure_ascii=False)))
            else:
                P("   CORR: none")
            if f.get("no_correction_reason"):
                P("   no_correction_reason:", f["no_correction_reason"])
            for kk in f:
                if kk not in ("id", "row_id", "field", "kind", "tier", "evidence", "exact_correction", "no_correction_reason"):
                    P("   %s: %s" % (kk, json.dumps(f[kk], ensure_ascii=False)))
    ov = []
    for a in range(len(spans)):
        for b in range(a + 1, len(spans)):
            A, B = spans[a], spans[b]
            if A[0] == B[0] and A[1] >= 0 and B[1] >= 0 and A[1] < B[2] and B[1] < A[2]:
                ov.append("%s~%s(%s)" % (A[3], B[3], A[0]))
    P("OVERLAPPING CORRECTIONS:", ", ".join(ov) if ov else "none")
    P("")
    P("--- CHECKS per lens")
    for ln in ["L1", "L1F", "L2", "L2O"]:
        for rc in lens[ln]["rows_checked"]:
            if rc["row_id"] != rid:
                continue
            for c in rc["checks"]:
                if isinstance(c, dict):
                    P("%s [%s] %s" % (ln, c.get("step"), c.get("result")) +
                      "".join(" | %s=%s" % (k, json.dumps(v, ensure_ascii=False)) for k, v in c.items() if k not in ("step", "result")))
                else:
                    P(ln, json.dumps(c, ensure_ascii=False))
    P("")
    P("--- LAYER RECHECK records (verdict | finding | field: claim | tokens | layer rows as row.field(tier,src))")
    for ln in ["L2", "L2O"]:
        for rc in lens[ln]["rows_checked"]:
            if rc["row_id"] != rid:
                continue
            for x in rc.get("layer_recheck", []):
                cl = x.get("claim", {})
                grp = collections.OrderedDict()
                for y in x.get("layer_rows", []):
                    if isinstance(y, dict):
                        fl = str(y.get("field")) + ("" if y.get("tier") == "REPORTED" else "!" + str(y.get("tier")))
                        grp.setdefault(str(y.get("row")), []).append(fl)
                    else:
                        grp.setdefault(str(y), [])
                if x.get("verdict") == "HOLDS":
                    nonrep = [k + "[" + ",".join(f for f in v if "!" in f) + "]" for k, v in grp.items() if any("!" in f for f in v)]
                    lr = "lemma/lexicon rows: " + ",".join(k for k in grp if ":" not in k or k.startswith("lemma:")) + \
                         ("; non-REPORTED: " + ";".join(nonrep) if nonrep else "")
                else:
                    lr = "; ".join(k + "[" + ",".join(v) + "]" for k, v in grp.items())
                extra = "".join(" | %s=%s" % (k, json.dumps(v, ensure_ascii=False)) for k, v in x.items()
                                if k not in ("claim", "tokens", "layer_rows", "verdict", "finding_id"))
                P("%s [%s] %s | %s: %s | tok %s | %s%s" % (ln, x.get("verdict"), x.get("finding_id"),
                                                           cl.get("field") if isinstance(cl, dict) else "", cl.get("text") if isinstance(cl, dict) else cl,
                                                           ",".join(x.get("tokens", [])), lr, extra))
                if x.get("verdict") != "HOLDS" or x.get("finding_id"):
                    tokens_wanted += x.get("tokens", [])
    seen = []
    for t in tokens_wanted:
        if t not in seen:
            seen.append(t)
    P("")
    P("--- EXTRACT WORD ROWS for tokens named in findings and in non-HOLDS or finding-bearing layer records")
    for t in seen:
        P(word_line(t))
    txt = "\n".join(o) + "\n"
    open(os.path.join(WORK, "page_%02d.txt" % ri), "w", encoding="utf-8", newline="\n").write(txt)
    sizes["page_%02d" % ri] = len(txt)

# header page
o = []
P = lambda *a: o.append(" ".join(str(x) for x in a))
signchars = collections.Counter(c for k in ALL for c in SBL[k] if is_sign(c))
P("SBL sign characters over the book (char U+code count):", ", ".join("%s U+%04X %d" % (c, ord(c), n) for c, n in signchars.items()))
rpodd = collections.Counter(c for k in ALL for c in RP[k] if is_sign(c))
P("RP non-Greek non-punct characters:", dict(rpodd))
P("rev_lib.SIGLA:", repr(getattr(rev_lib, "SIGLA", None))[:300])
P("PMARKS keys:")
for k, v in pm.items():
    if isinstance(v, str):
        P("  %s: %s" % (k, v[:500]))
    elif isinstance(v, list):
        inpart = [x for x in v if isinstance(x, str) and REFRE.match(x) and refkey(x) in VIEW]
        P("  %s: list[%d]; in 13:18..17:1: %s" % (k, len(v), inpart))
    elif isinstance(v, dict):
        inpart = {x: y for x, y in v.items() if isinstance(x, str) and REFRE.match(x) and refkey(x) in VIEW}
        P("  %s: dict[%d] keys %s; in view: %s" % (k, len(v), list(v.keys())[:8], json.dumps(inpart, ensure_ascii=False)[:600]))
P("DEVICE paragraph_marks:", json.dumps(dev.get("paragraph_marks"), ensure_ascii=False)[:1500])
P("DEVICE formula names:", ", ".join(dev["formulae"].keys()))
fk = [k for k in dev["formulae"] if "bowl" in k.lower()]
for k in fk[:3]:
    P("DEVICE formula %s:" % k, json.dumps(dev["formulae"][k], ensure_ascii=False)[:1600])
for k in dev:
    if k not in ("formulae", "paragraph_marks", "inputs", "produced_by", "witness", "numbering", "web_format", "totals", "position_census"):
        P("DEVICE top key %s:" % k, json.dumps(dev[k], ensure_ascii=False)[:900])


def find_plan(node, path):
    if isinstance(node, dict):
        if node.get("id") in ("P24", "P25", "P26", "P27", "P28") or node.get("part") == "W7" or node.get("id") == "W7":
            P("PLAN %s: %s" % ("/".join(path), json.dumps(node, ensure_ascii=False)[:1100]))
        for k, v in node.items():
            find_plan(v, path + [str(k)])
    elif isinstance(node, list):
        for i, x in enumerate(node):
            find_plan(x, path + [str(i)])


P("PLAN top keys:", list(plan.keys()))
find_plan(plan, [])
for rel, key in [(r"Rev\phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"),
                 (r"Rev\phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"),
                 (r"Rev\phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")]:
    P(key, rel, ":", json.dumps(J(rel)[key], ensure_ascii=False))
P("DEPARTURES count", dep["count"], "refs:", [json.dumps(e, ensure_ascii=False)[:160] for e in dep["departure_list"]])
P("Greek runs in rows:", total_runs, "not found:", total_miss)
for ln in ["L2", "L2O"]:
    c = collections.Counter(x.get("verdict") for rc in lens[ln]["rows_checked"] for x in rc.get("layer_recheck", []))
    P(ln, "layer_recheck verdicts:", dict(c))
txt = "\n".join(o) + "\n"
open(os.path.join(WORK, "page_00.txt"), "w", encoding="utf-8", newline="\n").write(txt)
sizes["page_00"] = len(txt)

# strategy excerpt page: lines naming the part's parents, its chapters or the conventions the findings cite
o = []
strat = open(os.path.join(SP, r"Rev\book_strategy_Rev.md"), encoding="utf-8").read().split("\n")
sec = ""
keep = re.compile(r"\bP2[4-8]\b|\b1[4-6]:\d+|one-verse|WARRANT|tier word|EXTRACTED; |what a signal means|absence|transition parent|BOWL|bowl")
tot = 0
for i, line in enumerate(strat, 1):
    if line.startswith("## "):
        sec = line[:60]
    if sec.startswith("## §8") or sec.startswith("## §10") or sec.startswith("## §11"):
        continue
    if keep.search(line):
        s = "%s L%d: %s" % (sec[3:9], i, line[:900])
        tot += len(s)
        if tot > 16000:
            P("... strategy excerpt capped at 16000 chars")
            break
        P(s)
txt = "\n".join(o) + "\n"
open(os.path.join(WORK, "page_00b.txt"), "w", encoding="utf-8", newline="\n").write(txt)
sizes["page_00b"] = len(txt)

# lens meta page
o = []
for ln in ["L1", "L1F", "L2", "L2O"]:
    d = lens[ln]
    P("===== LENS", ln, "model_ordered:", d.get("model_ordered"), "| rows_file:", json.dumps(d.get("rows_file")))
    for k in ["target_answers", "tool_runs", "unresolved_uncertainty", "end_review"]:
        for x in d.get(k, []):
            P("%s.%s: %s" % (ln, k, json.dumps(x, ensure_ascii=False)))
    for k in ["greek_collation", "summary", "e19_selfreport", "limit", "rows_reviewed"]:
        P("%s.%s: %s" % (ln, k, json.dumps(d.get(k), ensure_ascii=False)))
    for k in d:
        if k not in ("target_answers", "tool_runs", "unresolved_uncertainty", "end_review", "greek_collation", "summary",
                     "e19_selfreport", "limit", "rows_reviewed", "findings", "rows_checked", "attempt_id", "execution_id",
                     "book", "lane", "part", "model_ordered", "rows_file"):
            P("%s.%s (other): %s" % (ln, k, json.dumps(d[k], ensure_ascii=False)[:500]))
txt = "\n".join(o) + "\n"
open(os.path.join(WORK, "page_99.txt"), "w", encoding="utf-8", newline="\n").write(txt)
sizes["page_99"] = len(txt)
print(json.dumps(sizes))
print("runs", total_runs, "miss", total_miss, "words", len(words), "lemmas", len(lemmas))
