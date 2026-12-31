"""L1 W4 review helper (lane rev_review_l1_w4_a1#e1). Read-only on SP; writes only beside itself in OUT/work.
Usage: python -B s2_review.py <rows_copy.jsonl> <out_txt>
Produces: a dump of every row, the mark/sign/device facts of 5:14-8:8, and per-row mechanical checks
(Greek-run collation, WEB-quote membership, attribution lines, lexicon hits, disclosure coverage)."""
import json, re, sys
from pathlib import Path

SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
sys.path.insert(0, str(SP / "Rev" / "tools"))  # local import of rev_lib only (brief: IMPORT allowed)
import rev_lib as RL  # noqa: E402

rows_path, out_path = Path(sys.argv[1]), Path(sys.argv[2])
OUT = []


def p(*a):
    OUT.append(" ".join(str(x) for x in a))


W = RL.load_witnesses()
PM = RL.load_pmarks()
DV = json.loads((SP / "Rev/rev_device_inventory.json").read_text(encoding="utf-8"))
DEP = json.loads((SP / "Rev/rev_web_departures.v1.json").read_text(encoding="utf-8"))
PLAN = json.loads((SP / "Rev/strategy_plan_Rev.json").read_text(encoding="utf-8"))

ORDER = [(c, v) for c in sorted(RL.LAST_VERSE) for v in range(1, RL.LAST_VERSE[c] + 1)]
IDX = {cv: i for i, cv in enumerate(ORDER)}


def k(r):
    m = re.match(r"(?:(?:web|rp|sbl):)?Rev\.(\d+)\.(\d+)$", r)
    return (int(m.group(1)), int(m.group(2))) if m else None


def cvs(cv):
    return "%d:%d" % cv


LO, HI = IDX[(5, 14)], IDX[(8, 8)]
RANGE = ORDER[LO:HI + 1]

# ---------- facts ----------
p("##### FACTS 5:14-8:8")
rp_starts = {k(r) for r in PM["rp_paragraph_starts"]}
rp_mid = {k(r): v for r, v in PM["rp_paragraph_midverse_offsets"].items()}
sbl_sites = {k(r): v for r, v in PM["sbl_variant_sites"].items()}
diffs = {k(r) for r in PM["rp_sbl_differences"]}
fns = {k(r): v for r, v in PM["web_footnote_verses"].items()}
web_starts = {k(r) for r in PM["web_paragraph_starts"]}
deps = {k(d["ref"]): d for d in DEP["departure_list"]}
fam_by_verse = {}
for key, f in DV["formulae"].items():
    for r in f.get("verses_rp", []):
        cv = k(r)
        if cv and LO <= IDX.get(cv, -1) <= HI:
            pos = (f.get("positions_rp") or {}).get(r) if isinstance(f.get("positions_rp"), dict) else None
            fam_by_verse.setdefault(cv, []).append("%s/%s%s" % (f.get("family"), key, ("@" + json.dumps(pos, ensure_ascii=False)[:60]) if pos else ""))
csc = DV["citation_sweep_constants"]
pairs_by_verse = {}
sample_shown = False
for name, val in csc.items():
    if not name.endswith("_PAIRS") or name.endswith("_SBL_ONLY_PAIRS"):
        continue
    if not sample_shown:
        p("pairs sample", name, json.dumps(val, ensure_ascii=False)[:120])
        sample_shown = True
    items = val if isinstance(val, list) else list(val)
    for it in items:
        cv = None
        if isinstance(it, str):
            cv = k(it)
        elif isinstance(it, (list, tuple)) and len(it) == 2 and all(isinstance(x, int) for x in it):
            cv = tuple(it)
        elif isinstance(it, (list, tuple)) and it and isinstance(it[0], str):
            cv = k(it[0])
        elif isinstance(it, (list, tuple)) and it and isinstance(it[0], (list, tuple)):
            cv = tuple(it[0])
        if cv and cv in IDX and LO <= IDX[cv] <= HI:
            pairs_by_verse.setdefault(cv, []).append(name[:-6])
cal = set()
for s in re.findall(r"\b\d+:\d+\b", json.dumps(PLAN["cal_no_onset"], ensure_ascii=False)):
    c, v = s.split(":")
    cal.add((int(c), int(v)))
for cv in RANGE:
    flags = []
    if cv in rp_starts: flags.append("RPstart")
    if cv in rp_mid: flags.append("RPmid%s" % rp_mid[cv])
    if cv in web_starts: flags.append("WEBstart")
    if cv in sbl_sites: flags.append("SBLsign%s" % json.dumps(sbl_sites[cv]))
    if cv in diffs: flags.append("RPSBLdiff")
    if cv in fns: flags.append("WEBfn%s" % fns[cv])
    if cv in deps: flags.append("DEPART:%s" % deps[cv]["disclosure_line"][:150])
    if cv in cal: flags.append("CAL")
    p(cvs(cv), "|", " ".join(flags), "| PAIRS:", ",".join(pairs_by_verse.get(cv, [])), "| FORM:", "; ".join(fam_by_verse.get(cv, [])))
p("RP first words:")
for cv in RANGE:
    p("  ", cvs(cv), W["rp"][cv][:90])

# ---------- rows ----------
rows = [json.loads(l) for l in rows_path.read_text(encoding="utf-8").splitlines() if l.strip()]
p("\n##### ROWS", len(rows), [r["decision_id"] for r in rows])
ATTR_G, ATTR_E = DV["attribution"]["greek"], DV["attribution"]["english"]
TIER = re.compile(r"\b(MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\b")
BANNED_ORDER = re.compile(r"\b(sequel|flashback|recapitulat\w*|parallel|cycle|restart\w*|interlude|interrupt\w*|chronolog\w*|meanwhile|afterwards?|earlier|later|before|after|during|again|resum\w*|then)\b", re.I)
RECEPTION = re.compile(r"\b(preterist|historicist|futurist|idealist|\w*millenni\w*|church|martyr\w*|jews?|jewish|gentiles?|israel\w*|rome|roman|nero|domitian|empire|imperial|pope|papal|catholic|protestant|tribulation|rapture|antichrist|christ|jesus|messiah\w*)\b", re.I)
BOOKS = re.compile(r"\b(Genesis|Exodus|Leviticus|Numbers|Deuteronomy|Joshua|Judges|Kings|Isaiah|Jeremiah|Ezekiel|Daniel|Hosea|Joel|Amos|Zechariah|Zephaniah|Malachi|Psalms?|Old Testament|LXX|Septuagint|Matthew|Mark|Luke|John|Paul)\b")
GR = RL.GREEK_RUN
REFTOK = re.compile(r"\((?:(web|rp|sbl):)?Rev\.(\d+)\.(\d+)\)")

all_greek = 0
bad_greek = []
for r in rows:
    rid = r["decision_id"]
    p("\n========", rid, "fields:", len(r))
    for f, v in r.items():
        s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
        p("--", f, ":", s)
    m = re.match(r"Rev\.(\d+)\.(\d+)-Rev\.(\d+)\.(\d+)$", r["span"])
    a, b = (int(m.group(1)), int(m.group(2))), (int(m.group(3)), int(m.group(4)))
    span = ORDER[IDX[a]:IDX[b] + 1]
    nxt = ORDER[IDX[b] + 1] if IDX[b] + 1 < len(ORDER) else None
    prv = ORDER[IDX[a] - 1]
    p("  CHECK span", cvs(a), "-", cvs(b), "n=%d" % len(span), "prev", cvs(prv), "next", cvs(nxt) if nxt else None)
    # marks to disclose
    need = []
    if a in rp_starts: need.append(("first", a))
    for cv in span[1:]:
        if cv in rp_starts: need.append(("interior", cv))
    for cv in span:
        if cv in rp_mid: need.append(("midverse%s" % rp_mid[cv], cv))
    if nxt in rp_starts: need.append(("after-last", nxt))
    text_all = json.dumps(r, ensure_ascii=False)
    prose = " ".join(str(r.get(f, "")) for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"))
    for kind, cv in need:
        hit = re.search(r"(?<![\d.:])%d:%d(?!\d)" % cv, prose) is not None
        p("  MARK need", kind, cvs(cv), "mentioned-in-prose:", hit, "pilcrow-word-near:", bool(re.search(r"pilcrow[^.]{0,80}%d:%d(?!\d)|%d:%d(?!\d)[^.]{0,80}pilcrow" % (cv + cv), prose)))
    signs = [cv for cv in span if cv in sbl_sites]
    p("  SBL sign verses in span:", [cvs(x) for x in signs], "listed in device_notes:",
      [cvs(x) for x in signs if re.search(r"(?<![\d.:])%d:%d(?!\d)" % x, r.get("device_notes", ""))])
    p("  RP/SBL diff verses in span:", [cvs(x) for x in span if x in diffs])
    p("  departures in span:", [cvs(x) for x in span if x in deps])
    p("  first verse CAL:", a in cal, "FORM first:", fam_by_verse.get(a), "PAIRS first:", pairs_by_verse.get(a))
    p("  PAIRS in span:", {cvs(x): pairs_by_verse[x] for x in span if x in pairs_by_verse})
    p("  next verse PAIRS:", pairs_by_verse.get(nxt), "prev verse PAIRS:", pairs_by_verse.get(prv))
    p("  attribution greek present:", ATTR_G in text_all, "english present:", ATTR_E in text_all)
    # lexicon checks on prose fields (own voice) - report hits with context
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "literature_type_guess"):
        val = str(r.get(f, ""))
        masked = re.sub(r"'[^']*'|‘[^’]*’|“[^”]*”", " ", val)
        for rx, lab in ((BANNED_ORDER, "ORDER"), (RECEPTION, "RECEP"), (BOOKS, "BOOK")):
            for mm in rx.finditer(masked):
                ctx = masked[max(0, mm.start() - 50): mm.end() + 40].replace("\n", " ")
                p("  LEX", lab, f, repr(mm.group(0)), "::", ctx)
    # sentence tier coverage
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        sents = re.split(r"(?<=[.)])\s+(?=[A-Z\u0391-\u03A9])", str(r.get(f, "")))
        untiered = [s for s in sents if s.strip() and not TIER.search(s) and not s.startswith(("Greek witnesses", "World English Bible"))]
        if untiered:
            p("  UNTIERED", f, len(untiered), "::", " || ".join(x[:140] for x in untiered))
    # Greek collation
    for f, v in r.items():
        vals = []
        if isinstance(v, str):
            vals = [v]
        elif isinstance(v, list):
            vals = [x for x in v if isinstance(x, str)]
        for s in vals:
            for gm in GR.finditer(s):
                run = gm.group(0).strip(" ,.;·:")
                if not re.search(r"[\u0370-\u03FF\u1F00-\u1FFF]", run) or len(run) < 2:
                    continue
                all_greek += 1
                after = s[gm.end(): gm.end() + 40]
                before = s[max(0, gm.start() - 160): gm.start()]
                rm = REFTOK.search(after)
                face, cv = None, None
                if rm:
                    face, cv = (rm.group(1) or "rp"), (int(rm.group(2)), int(rm.group(3)))
                else:
                    em = re.match(r"(web|rp|sbl):Rev\.(\d+)\.(\d+)", s)
                    if em:
                        face, cv = em.group(1), (int(em.group(2)), int(em.group(3)))
                if face == "web":
                    face = "rp"
                where = []
                for fc in ("rp", "sbl"):
                    for vv, t in W[fc].items():
                        if run in t:
                            where.append("%s:%s" % (fc, cvs(vv)))
                tier = RL.collate(run, W[face][cv]) if (face and cv in W.get(face, {})) else "noref"
                ok = tier == "byte"
                if not ok:
                    bad_greek.append((rid, f, run, face, cv, tier, where[:6]))
    # English quotes
    eng = re.findall(r"'([^'\n]{3,200})'|‘([^’]{3,200})’|“([^”]{3,200})”", text_all)
    pool = [W["web"][cv] for cv in ORDER[max(0, IDX[a] - 2): IDX[b] + 3]]
    for g in eng:
        q = next(x for x in g if x)
        if re.search(r"[\u0370-\u03FF\u1F00-\u1FFF]", q):
            continue
        found = RL.web_quote_found(q, pool)
        if not found:
            glob_hit = [cvs(cv) for cv, t in W["web"].items() if RL.web_quote_found(q, [t])][:4]
            p("  ENG-NOTFOUND-in-span+-2:", repr(q[:120]), "elsewhere:", glob_hit)
        else:
            p("  ENG-ok:", repr(q[:80]))

p("\n##### GREEK runs checked:", all_greek, "non-byte or unbound:", len(bad_greek))
for b in bad_greek:
    p("  BADGREEK", b)
out_path.write_bytes(("\n".join(OUT) + "\n").encode("utf-8"))
print("wrote", out_path, "lines", len(OUT), "greek", all_greek, "bad", len(bad_greek))
