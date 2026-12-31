# s03_analyze.py -- lane L2 W9: byte collation, rule-10 duty, numbering, marks, devices, versional face,
# seam tokens and layer data. Exact paths only; no listing, no glob, no existence check. Prints a summary.
import json, re, sys, importlib.util

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W9"
WORK = OUT + "\\work"

spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rev_lib = importlib.util.module_from_spec(spec)
sys.modules["rev_lib"] = rev_lib
spec.loader.exec_module(rev_lib)
skel = getattr(rev_lib, "skeleton", None) or sys.modules["greek_lib"].skeleton

W = rev_lib.load_witnesses()
pm = rev_lib.load_pmarks()
with open(WORK + "\\W9_rows.jsonl", encoding="utf-8") as f:
    rows = [json.loads(l) for l in f.read().split("\n") if l.strip()]
with open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8") as f:
    inv = json.load(f)
with open(SP + r"\Rev\strategy_plan_Rev.json", encoding="utf-8") as f:
    plan = json.load(f)
with open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8") as f:
    dep = json.load(f)

def cvs(s):
    m = re.match(r"^Rev\.(\d+)\.(\d+)$", s)
    return (int(m.group(1)), int(m.group(2)))
def col(cv):
    return "%d:%d" % cv
ORDER = sorted(W["rp"].keys())
POS = {cv: i for i, cv in enumerate(ORDER)}

def span_of(r):
    m = re.match(r"^Rev\.(\d+)\.(\d+)-Rev\.(\d+)\.(\d+)$", r["span"])
    a = (int(m.group(1)), int(m.group(2))); b = (int(m.group(3)), int(m.group(4)))
    return ORDER[POS[a]:POS[b] + 1]

# ---------------- B. Greek runs and collation
GL = "\u0370-\u03FF\u1F00-\u1FFF"
SIG = "\u2E00-\u2E05"
WORD = "[%s]*[%s][%s\u0300-\u036F\u2019\u02BC]*[%s]*" % (SIG, GL, GL, SIG)
RUN = re.compile("%s(?:[ ,.;\u00B7]+%s)*" % (WORD, WORD))
CITE = re.compile(r"^\s*[\u201D\"]?\s*\((rp|sbl|web):Rev\.(\d+)\.(\d+)\)")
HEAD = re.compile(r"^(rp|sbl|web):Rev\.(\d+)\.(\d+)(?:-Rev\.(\d+)\.(\d+))?\s+\[([A-Za-z-]+(?::[a-z]+)?)\]")

def strings_of(r):
    for k, v in r.items():
        if isinstance(v, str):
            yield k, None, v
        elif isinstance(v, list):
            for i, x in enumerate(v):
                if isinstance(x, str):
                    yield k, i, x

runs = []
for r in rows:
    for field, idx, text in strings_of(r):
        head = HEAD.match(text) if field == "boundary_evidence_refs" else None
        for m in RUN.finditer(text):
            run = m.group(0)
            c = CITE.match(text[m.end():m.end() + 40])
            if c:
                wit, vv = c.group(1), [(int(c.group(2)), int(c.group(3)))]
                bound = "cite"
            elif head:
                wit = head.group(1)
                a = (int(head.group(2)), int(head.group(3)))
                b = (int(head.group(4)), int(head.group(5))) if head.group(4) else a
                vv = ORDER[POS[a]:POS[b] + 1]
                bound = "head"
            else:
                wit, vv, bound = None, [], "unbound"
            ok = False; where = None
            if wit in ("rp", "sbl"):
                for cv in vv:
                    if run in W[wit].get(cv, ""):
                        ok = True; where = cv
            tier = None; found = []
            if not ok:
                if wit in ("rp", "sbl") and vv:
                    tier = rev_lib.collate(run, W[wit].get(vv[0], ""))
                for ww in ("rp", "sbl"):
                    for cv in ORDER:
                        if run in W[ww][cv]:
                            found.append("%s %s" % (ww, col(cv)))
            runs.append({"row": r["decision_id"], "field": field, "idx": idx, "run": run, "wit": wit,
                         "verses": [col(x) for x in vv], "bound": bound, "ok": ok, "where": col(where) if where else None,
                         "tier": tier, "found": found[:6]})
with open(WORK + "\\runs.json", "w", encoding="utf-8", newline="\n") as f:
    json.dump(runs, f, ensure_ascii=False, indent=0)
print("== B. GREEK RUNS: total %d; byte-found at cited verse %d; failures %d; unbound %d" % (
    len(runs), sum(1 for x in runs if x["ok"]), sum(1 for x in runs if not x["ok"]), sum(1 for x in runs if x["bound"] == "unbound")))
for r in rows:
    rr = [x for x in runs if x["row"] == r["decision_id"]]
    print("  %s runs %d ok %d (rp %d, sbl %d; by cite %d, by head %d)" % (r["decision_id"], len(rr), sum(1 for x in rr if x["ok"]),
          sum(1 for x in rr if x["wit"] == "rp"), sum(1 for x in rr if x["wit"] == "sbl"),
          sum(1 for x in rr if x["bound"] == "cite"), sum(1 for x in rr if x["bound"] == "head")))
for x in runs:
    if not x["ok"]:
        print("  FAIL", x["row"], x["field"], x["idx"], "|", x["run"], "|", x["wit"], x["verses"], x["bound"], "tier", x["tier"], "found", x["found"])
# multi-verse quotes (T1B W5) cannot pass the substring test; quotes bound by range heads:
print("  runs bound by a range head:", [(x["row"], x["idx"], x["run"][:30], x["verses"][0] + "-" + x["verses"][-1]) for x in runs if x["bound"] == "head" and len(x["verses"]) > 1])

# ---------------- C. rule 10 duty
DIFF = set(cvs(s) for s in pm["rp_sbl_differences"])
SIGNV = {cvs(k): v for k, v in pm["sbl_variant_sites"].items() if k != "Rev.12.18"}
SIGCH = set("\u2E00\u2E01\u2E02\u2E03\u2E04\u2E05")
def toks(text):
    out = []
    for i, w in enumerate(text.split()):
        for t in skel(w).split():
            out.append((t, i, any(ch in SIGCH for ch in w), w))
    return out
print("== C. RULE 10: RP quotations at difference verses")
duty = []
for x in runs:
    if x["wit"] != "rp" or not x["ok"]:
        continue
    cv = tuple(int(n) for n in x["where"].split(":"))
    if cv not in DIFF:
        continue
    q = [t for t, _, _, _ in toks(x["run"])]
    st = toks(W["sbl"][cv])
    wins = [i for i in range(len(st) - len(q) + 1) if [t for t, _, _, _ in st[i:i + len(q)]] == q]
    if not wins:
        kind = "NOT_CONTIGUOUS"
    else:
        on = [any(s for _, _, s, _ in st[i:i + len(q)]) for i in wins]
        kind = "ON_SIGN" if all(on) else None
    if kind:
        disc = [y["run"] for y in runs if y["row"] == x["row"] and y["wit"] == "sbl" and y["ok"] and y["where"] == x["where"]]
        qs = set(q)
        cover = [d for d in disc if qs & set(t for t, _, _, _ in toks(d))]
        duty.append((x["row"], x["field"], x["where"], kind, x["run"], len(disc), len(cover)))
seen = set()
for d in duty:
    key = (d[0], d[2], d[4])
    if key in seen:
        continue
    seen.add(key)
    print("  %s %s %s %s | %s | sbl disclosures at verse %d, sharing a word %d %s" % (d[0], d[1][:12], d[2], d[3], d[4], d[5], d[6], "" if d[6] else "<<< NO COVERING DISCLOSURE"))
print("  duty cases (distinct row/verse/quote): %d; without a covering disclosure: %d" % (len(seen), len(set((d[0], d[2], d[4]) for d in duty if not d[6]))))
# sbl runs: signs carried?
print("  sbl-bound runs %d, all byte-found: %s" % (sum(1 for x in runs if x["wit"] == "sbl"), all(x["ok"] for x in runs if x["wit"] == "sbl")))
# quotes at sign-only verses (no difference) crossing a sign
for x in runs:
    if x["wit"] == "rp" and x["ok"]:
        cv = tuple(int(n) for n in x["where"].split(":"))
        if cv in SIGNV and cv not in DIFF:
            q = [t for t, _, _, _ in toks(x["run"])]
            st = toks(W["sbl"][cv])
            wins = [i for i in range(len(st) - len(q) + 1) if [t for t, _, _, _ in st[i:i + len(q)]] == q]
            if wins and all(any(s for _, _, s, _ in st[i:i + len(q)]) for i in wins):
                print("  sign-only verse, quote crosses the sign:", x["row"], x["field"][:12], x["where"], "|", x["run"])

# ---------------- D. numbering
print("== D. NUMBERING")
parents = {p["id"]: p for p in plan["parents"]}
def pcv(s):
    a, b = s.split(":"); return (int(a), int(b))
for r in rows:
    sp = span_of(r)
    toksn = 0; bad = []
    for field, idx, text in strings_of(r):
        for m in rev_lib.REF.finditer(text):
            toksn += 1
            face = m.group(1) or "web"
            c, v = int(m.group(2)), int(m.group(3))
            lv = rev_lib.SBL_LAST_VERSE if face == "sbl" else rev_lib.LAST_VERSE
            if c not in lv or not (1 <= v <= lv[c]) or (c, v) == (12, 18):
                bad.append(m.group(0))
    pid = r["parent_collection"].split(" ")[0]
    p = parents[pid]
    inside = POS[pcv(p["start"])] <= POS[sp[0]] and POS[sp[-1]] <= POS[pcv(p["end"])]
    title_ok = r["parent_collection"] == "%s (%s)" % (pid, p["title"])
    print("  %s span %s (%d vv) parent %s inside=%s title_matches_plan=%s ref tokens %d bad %s; web:/dual tokens %d" % (
        r["decision_id"], r["span"], len(sp), pid, inside, title_ok, toksn, bad,
        sum(len(re.findall(r"web:Rev|= ?(?:web|rp|sbl):", t)) for _, _, t in strings_of(r))))
allv = [cv for r in rows for cv in span_of(r)]
print("  tiling by my script: verses covered %d, distinct %d, first %s last %s, contiguous=%s" % (
    len(allv), len(set(allv)), col(allv[0]), col(allv[-1]), allv == ORDER[POS[(19, 11)]:POS[(21, 8)] + 1]))

# ---------------- E. marks
print("== E. MARKS")
RPS = set(cvs(s) for s in pm["rp_paragraph_starts"])
RPM = {cvs(k): v for k, v in pm["rp_paragraph_midverse_offsets"].items()}
def lst(s):
    return [pcv(x) for x in re.findall(r"\d+:\d+", s)]
for r in rows:
    sp = span_of(r)
    alltext = " ".join(t for _, _, t in strings_of(r))
    nxt = ORDER[POS[sp[-1]] + 1]
    expect = {sp[0]: sp[0] in RPS, nxt: nxt in RPS}
    for cv in sp[1:]:
        if cv in RPS:
            expect[cv] = True
    claims = {}
    for m in re.finditer(r"(no )?RP pilcrow at (\d+):(\d+)", alltext, flags=re.I):
        cv = (int(m.group(2)), int(m.group(3)))
        claims.setdefault(cv, set()).add(not m.group(1))
    prob = []
    for cv, has in expect.items():
        if cv not in claims:
            prob.append("undisclosed %s (pilcrow=%s)" % (col(cv), has))
        elif claims[cv] != {has}:
            prob.append("wrong polarity %s (pmarks=%s, row=%s)" % (col(cv), has, sorted(claims[cv])))
    for cv, pol in claims.items():
        if cv not in expect and pol != {cv in RPS}:
            prob.append("extra claim wrong %s" % col(cv))
    mid = [col(cv) for cv in sp if cv in RPM]
    m1 = re.search(r"SBLGNT sign verses in this span, from pmarks_Rev\.json sbl_variant_sites: ([^()]*)\(EXTRACTED\)", r["device_notes"])
    m2 = re.search(r"RP and SBLGNT wording differs at ([^()]*?), from pmarks_Rev\.json rp_sbl_differences", r["device_notes"])
    c_sign = lst(m1.group(1)) if m1 else None
    c_diff = lst(m2.group(1)) if m2 else None
    e_sign = [cv for cv in sp if cv in SIGNV]; e_diff = [cv for cv in sp if cv in DIFF]
    signonly = [col(cv) for cv in sp if cv in SIGNV and cv not in DIFF]
    so_claim = re.findall(r"(\d+:\d+) is an SBLGNT sign verse without", r["device_notes"])
    print("  %s pilcrow set %s row claims %s problems %s | midverse %s | signs ok=%s diffs ok=%s | sign-only %s claimed %s | WEB-paragraph mentions %d" % (
        r["decision_id"], {col(k): v for k, v in expect.items()}, {col(k): sorted(v) for k, v in claims.items()}, prob, mid,
        c_sign == e_sign, c_diff == e_diff, signonly, so_claim, len(re.findall(r"WEB paragraph", alltext))))
    if c_sign != e_sign or c_diff != e_diff:
        print("     expected signs", [col(x) for x in e_sign], "claimed", c_sign, "expected diffs", [col(x) for x in e_diff], "claimed", c_diff)

# ---------------- F. devices
print("== F. DEVICES")
csc = inv["citation_sweep_constants"]
def to_cv(x):
    if isinstance(x, (list, tuple)) and len(x) == 2 and all(isinstance(n, int) for n in x):
        return (x[0], x[1])
    if isinstance(x, str):
        m = re.search(r"(\d+)[.:](\d+)$", x)
        if m:
            return (int(m.group(1)), int(m.group(2)))
    return None
PAIRS = {}
for k, v in csc.items():
    if k.endswith("_PAIRS") and isinstance(v, list):
        PAIRS[k] = set(to_cv(x) for x in v)
print("  pair constants %d; sample VISION_PAIRS item: %s" % (len(PAIRS), json.dumps(csc.get("VISION_PAIRS", [None])[:1])))
RNG = ORDER[POS[(19, 10)]:POS[(21, 9)] + 1]
for cv in RNG:
    fams = sorted(k[:-6] for k, s in PAIRS.items() if cv in s)
    if fams:
        print("   %s: %s" % (col(cv), ", ".join(fams)))
print("  verses of the range with no pair in any family:", [col(cv) for cv in RNG if not any(cv in s for s in PAIRS.values())])
for r in rows:
    out = []
    for sgn in r["observed_substrate_signals"]:
        m = re.match(r"^([A-Z_]+) at (\d+):(\d+)", sgn)
        if m:
            fam, cv = m.group(1), (int(m.group(2)), int(m.group(3)))
            ks = [k for k in PAIRS if k in (fam + "_PAIRS", fam + "_SBL_ONLY_PAIRS")]
            out.append("%s@%s=%s" % (fam, col(cv), (cv in PAIRS.get(fam + "_PAIRS", set())) if ks else "NO_CONSTANT"))
    print("  %s signals: %s" % (r["decision_id"], "; ".join(out)))
print("  cal_no_onset has 21:5:", "21:5" in plan["cal_no_onset"]["verses_web"], "| has 20:7:", "20:7" in plan["cal_no_onset"]["verses_web"],
      "| row first verses in list:", [(r["decision_id"], col(span_of(r)[0]), col(span_of(r)[0]) in plan["cal_no_onset"]["verses_web"]) for r in rows])
print("  WJ_SPACE_VERSES len:", len(rev_lib.WJ_SPACE_VERSES))

# ---------------- G. versional face
print("== G. VERSIONAL")
for d in dep["departure_list"]:
    cv = cvs(d["ref"])
    if cv in RNG:
        print("  departure", json.dumps(d, ensure_ascii=False))
        for r in rows:
            if cv in span_of(r):
                print("     row %s carries the disclosure_line verbatim in device_notes: %s" % (r["decision_id"], d["disclosure_line"] in r["device_notes"]))
print("  departure_list refs:", [d["ref"] for d in dep["departure_list"]])
for i, x in enumerate(dep.get("routed_to_end_review", [])):
    print("  routed[%d]" % i, json.dumps(x, ensure_ascii=False)[:420])
for r in rows:
    for field, idx, text in strings_of(r):
        for m in re.finditer(r"'([^']{6,120})'|\u2018([^\u2019]{6,120})\u2019", text):
            q = m.group(1) or m.group(2)
            hit = [col(cv) for cv in RNG if rev_lib.web_quote_found(q, [W["web"][cv]])]
            print("  english quote %s %s | %s | found in WEB %s" % (r["decision_id"], field[:14], q, hit))
print("  RP 19:9 holds the 21:5 formula:", rev_lib.skeleton("Καὶ λέγει μοι, Γράψον") if False else ("Καὶ λέγει μοι, Γράψον" in W["rp"][(19, 9)]), "| SBL 19:9 head:", W["sbl"][(19, 9)][:40])
C7 = r"recapitulat|sequel|flashback|parallel account|cycle|chronolog|millenn|preteris|historicis|futuris|idealis|Christ|Jesus|Messiah|Antichrist|Rome|Roman|church|Second Coming|Parousia|Armageddon|rapture|Trinit|Gog|Ezekiel|Daniel|Isaiah|Genesis|Psalm|Zechariah"
for r in rows:
    for field, idx, text in strings_of(r):
        for m in re.finditer(C7, text, flags=re.I):
            print("  C7/C11 lexicon hit %s %s: ...%s..." % (r["decision_id"], field[:14], text[max(0, m.start() - 50):m.end() + 40]))

# ---------------- H. strategy facts
print("== H. STRATEGY")
with open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8") as f:
    sm = f.read().split("\n")
print("  L192:", sm[191][:330])
for m in re.finditer(r"20:12", sm[92]):
    print("  L93 ctx:", sm[92][max(0, m.start() - 260):m.end() + 200])
m = re.search(r"one-verse", sm[228])
print("  L229 ctx:", sm[228][max(0, m.start() - 420):m.end() + 260] if m else None)
for i in range(259, 268):
    print("  L%d: %s" % (i + 1, sm[i][:210]))

# ---------------- extract
words = {}; byid = {}; lem = {}
with open(SP + r"\Rev\review\extracts\W9_word_study.v1.jsonl", encoding="utf-8") as f:
    for n, line in enumerate(f, 1):
        if n == 1:
            continue
        o = json.loads(line)
        if "witness" in o:
            words.setdefault((o["witness"], o["ref"]), []).append(o); byid[o["id"]] = o
        else:
            lem[o["key"]] = o
for k in words:
    words[k].sort(key=lambda o: o["index"])
def refs(cv):
    return "Rev.%d.%d" % cv
PART = ORDER[POS[(19, 11)]:POS[(21, 8)] + 1]
def pc(o):
    return o["parse_code"]["value"] if o and o.get("parse_code") else None

# ---------------- I. seams
print("== I. SEAM TOKENS (RP token:parse; 19:10 and 21:9 lie outside the extract)")
for r in rows + [None]:
    on = span_of(r)[0] if r else (21, 9)
    prev = ORDER[POS[on] - 1]
    def side(cv, tail):
        wl = words.get(("rp", refs(cv)))
        if not wl:
            t = W["rp"][cv].split()
            return " ".join(t[-6:] if tail else t[:6]) + " [no layer rows]"
        sel = wl[-6:] if tail else wl[:6]
        return " ".join("%s:%s" % (o["token"], pc(o)) for o in sel)
    print("  %s/%s  END %s  ||  START %s" % (col(prev), col(on), side(prev, True), side(on, False)))

# ---------------- J. layer data
print("== J1. VERBS of the part (RP idx:token:code = SBL twin token:code)")
for cv in PART:
    out = []
    for o in words[("rp", refs(cv))]:
        code = pc(o) or ""
        if code.startswith("V-"):
            tw = byid.get((o.get("twin") or {}).get("value"))
            alt = o["parse_code"].get("alt") or o["parse_code"].get("alternatives") or ""
            out.append("%d:%s:%s%s=%s" % (o["index"], o["token"], code, ("/alt " + json.dumps(alt)) if alt else "",
                       ("%s:%s" % (tw["token"] if skel(tw["token"]) != skel(o["token"]) else "~", pc(tw).replace(" ", "_"))) if tw else "NO_TWIN"))
    sblonly = [("%d:%s:%s" % (o["index"], o["token"], pc(o).replace(" ", "_"))) for o in words[("sbl", refs(cv))]
               if (pc(o) or "").startswith("V") and not o.get("twin")]
    print("  %s %s%s" % (col(cv), " ".join(out), (" || SBL verbs without twin: " + " ".join(sblonly)) if sblonly else ""))

print("== J2. TARGET TOKENS")
TARGETS = [("Rev.20.13", "εκαστος"), ("Rev.20.13", "αυτων"), ("Rev.20.7", "οταν"), ("Rev.20.6", "μακαριος"), ("Rev.19.17", "αγγελον"),
           ("Rev.20.1", "αγγελον"), ("Rev.21.5", "καθημενος"), ("Rev.21.7", "νικων"), ("Rev.21.6", "εγω"), ("Rev.21.3", "θεου"),
           ("Rev.21.5", "μοι"), ("Rev.21.6", "μοι"), ("Rev.20.4", "τα"), ("Rev.21.2", "πολιν")]
for ref, s in TARGETS:
    for o in words[("rp", ref)]:
        if skel(o["token"]).strip() == s:
            tw = byid.get((o.get("twin") or {}).get("value"))
            print("  %s %s code %s (%s; tier %s src %s) lemma %s keys %s | twin %s %s %s" % (
                o["id"], o["token"], pc(o), o["parse_decoded"].get("summary"), o["parse_decoded"]["tier"], o["parse_decoded"]["src"],
                o["lemma"]["value"], o["lexeme_keys"], tw["id"] if tw else None, tw["token"] if tw else None, json.dumps(tw["parse_decoded"]["value"], ensure_ascii=False) if tw else None))

print("== J3. LEMMA KEYS and their verses inside the part (from word rows)")
LT = [("Rev.19.12", "ονομα"), ("Rev.19.11", "καλουμενος"), ("Rev.19.11", "καθημενος"), ("Rev.19.15", "στοματος"), ("Rev.19.17", "συναχθητε"),
      ("Rev.19.18", "σαρκας"), ("Rev.19.17", "ορνεοις"), ("Rev.19.20", "ψευδοπροφητης"), ("Rev.19.19", "θηριον"), ("Rev.20.2", "δρακοντα"),
      ("Rev.20.2", "διαβολος"), ("Rev.20.2", "σατανας"), ("Rev.20.2", "χιλια"), ("Rev.20.2", "ετη"), ("Rev.19.20", "λιμνην"),
      ("Rev.20.12", "εκριθησαν"), ("Rev.19.11", "κρινει"), ("Rev.21.1", "καινον"), ("Rev.21.1", "απηλθον"), ("Rev.19.11", "ειδον"),
      ("Rev.21.7", "κληρονομησει"), ("Rev.20.13", "εκαστος"), ("Rev.20.10", "αιωνας"), ("Rev.21.3", "λεγουσης"), ("Rev.20.4", "εκαθισαν"),
      ("Rev.19.17", "δευτε"), ("Rev.20.3", "χρονον")]
def dist(wit, key):
    out = []
    for cv in PART:
        n = sum(1 for o in words[(wit, refs(cv))] if key in o.get("lexeme_keys", []))
        if n:
            out.append(col(cv) + ("x%d" % n if n > 1 else ""))
    return " ".join(out)
done = set()
for ref, s in LT:
    for o in words[("rp", ref)]:
        if skel(o["token"]).strip() == s:
            for key in o["lexeme_keys"]:
                if key in done:
                    continue
                done.add(key)
                L = lem.get(key)
                tb = (L["lexicon"].get("tbesg") or [{}])[0] if L else {}
                asl = [e.get("key") for e in (L["lexicon"].get("abbott_smith") or [])] if L else []
                print("  %s (%s; lemma tier %s src %s; strongs tier %s src %s) gloss %r (tbesg tier %s key %s) AS keys %s occ tier %s | rp: %s | sbl: %s | see_also %s" % (
                    key, o["lemma"]["value"], o["lemma"]["tier"], o["lemma"]["src"], o["strongs"]["tier"], o["strongs"]["src"],
                    (tb.get("columns") or {}).get("gloss"), tb.get("tier"), tb.get("key"), asl,
                    L["book_occurrences"]["tier"] if L else None, dist("rp", key), dist("sbl", key), (L["see_also"].get("keys") if L else None)))
            break

print("== J4. PARSE DISAGREEMENTS between twins of identical form (case, gender, number, person)")
nd = 0
for cv in PART:
    for o in words[("rp", refs(cv))]:
        tw = byid.get((o.get("twin") or {}).get("value"))
        if not tw or skel(o["token"]) != skel(tw["token"]):
            continue
        a = o["parse_decoded"]["value"]; b = tw["parse_decoded"]["value"]
        if not isinstance(a, dict) or not isinstance(b, dict):
            continue
        dif = [k for k in ("case", "gender", "number", "person") if k in a and k in b and str(a[k]).lower()[:3] != str(b[k]).lower()[:3]]
        if dif:
            nd += 1
            print("  %s %s rp %s %s | %s sbl %s %s | differs: %s" % (o["id"], o["token"], pc(o), json.dumps(a, ensure_ascii=False), tw["id"], pc(tw), json.dumps(b, ensure_ascii=False), dif))
print("  pairs with a differing decoded case/gender/number/person: %d" % nd)
print("== J5. contested tokens and unnumbered Abbott-Smith")
for k, wl in words.items():
    for o in wl:
        if o.get("contested_keys"):
            print("  contested", o["id"], o["token"], "lexeme_keys", o["lexeme_keys"], "contested_keys", o["contested_keys"])
un = [k for k, L in lem.items() if any(e.get("key") == "K_AS_LEMMA_UNNUMBERED" for e in (L["lexicon"].get("abbott_smith") or []))]
print("  lemma rows with an Abbott-Smith entry under K_AS_LEMMA_UNNUMBERED: %d %s" % (len(un), un[:30]))
print("  RP tokens without twin in part: %d; SBL tokens without twin: %d" % (
    sum(1 for (w, _), wl in words.items() if w == "rp" for o in wl if not o.get("twin")),
    sum(1 for (w, _), wl in words.items() if w == "sbl" for o in wl if not o.get("twin"))))
