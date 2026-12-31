"""L1 W10 byte checks: Greek collation, edge words, device hits, measurements, lexicons, C6 contiguity.
Reads pinned files read-only by exact path; writes only work\\s3_report.txt and work\\s3_greek.json."""
import importlib.util, json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W10\work"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rl = importlib.util.module_from_spec(spec); spec.loader.exec_module(rl)
wit = rl.load_witnesses()
RP, SBL = wit["rp"], wit["sbl"]
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
dev = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
rows = [json.loads(l) for l in open(W + r"\W10_rows.jsonl", encoding="utf-8") if l.strip()]
out = []
P = out.append
sk = rl.skeleton
def skw(s): return sk(s).split()
def k(ref):  # "Rev.C.V" or "C:V" or [c,v]
    if isinstance(ref, (list, tuple)): return (int(ref[0]), int(ref[1]))
    ref = ref.replace("Rev.", "")
    a, b = re.split(r"[.:]", ref)[:2]
    return (int(a), int(b))
ORDER = sorted(RP.keys())
def rng(a, b): return [x for x in ORDER if a <= x <= b]
P("witness keys: rp %d sbl %d; LAST_VERSE[22]=%s GREEK=%s SBL=%s" % (len(RP), len(SBL), rl.LAST_VERSE[22], rl.GREEK_LAST_VERSE[22], rl.SBL_LAST_VERSE[22]))
P("WJ_SPACE_VERSES empty: %s" % (len(rl.WJ_SPACE_VERSES) == 0))
# ---- Greek runs
GR = re.compile(r"[\u0370-\u03FF\u1F00-\u1FFF\u2E00-\u2E05][\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F\u2019\u2E00-\u2E05 ,\u00B7.;]*[\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F\u2019\u2E00-\u2E05]")
REFX = re.compile(r"(rp|sbl|web):Rev\.(\d+)\.(\d+)")
diffs = set(k(x) for x in pm["rp_sbl_differences"])
greek_log = []; fails = []; c6 = []
def strings(r):
    for f, v in r.items():
        if isinstance(v, str): yield f, None, v
        elif isinstance(v, list):
            for i, s in enumerate(v):
                if isinstance(s, str): yield f, i, s
for r in rows:
    rid = r["decision_id"]
    sbl_disclosed = set(k((m.group(2), m.group(3))) for f, i, s in strings(r) for m in REFX.finditer(s) if m.group(1) == "sbl")
    for f, i, s in strings(r):
        lead = REFX.match(s)
        for m in GR.finditer(s):
            run = m.group(0).rstrip(" ,.;\u00B7")
            if not re.search(r"[\u0370-\u03FF\u1F00-\u1FFF]", run): continue
            nxt = REFX.search(s, m.end())
            cands = []
            if nxt: cands.append((nxt.group(1), (int(nxt.group(2)), int(nxt.group(3)))))
            if lead: cands.append((lead.group(1), (int(lead.group(2)), int(lead.group(3)))))
            ok = None
            for sp, v in cands:
                src = RP if sp == "rp" else SBL
                if v in src and run in src[v]:
                    ok = (sp, v); break
            anyw = [("rp", v) for v in ORDER if run in RP[v]][:3] + [("sbl", v) for v in SBL if run in SBL[v]][:3]
            greek_log.append({"row": rid, "field": f, "idx": i, "run": run, "bound": ok, "cands": cands})
            if not ok:
                fails.append((rid, f, i, run, cands, anyw))
            # C6: RP quote at a difference verse: contiguous in SBL skeleton? crosses a sign?
            if ok and ok[0] == "rp" and ok[1] in diffs:
                v = ok[1]; q = skw(run)
                toks = SBL[v].split()
                tsk = [sk(t).split() for t in toks]
                flat = []; owner = []
                for ti, ws in enumerate(tsk):
                    for w_ in ws: flat.append(w_); owner.append(ti)
                hit = None
                for j in range(len(flat) - len(q) + 1):
                    if flat[j:j + len(q)] == q: hit = j; break
                if hit is None:
                    c6.append((rid, f, i, run, v, "NOT contiguous in SBL", v in sbl_disclosed))
                else:
                    tis = set(owner[hit:hit + len(q)])
                    signed = any(any(ch in toks[ti] for ch in rl.SIGLA) for ti in tis)
                    if signed:
                        c6.append((rid, f, i, run, v, "crosses an SBL sign", v in sbl_disclosed))
P("== GREEK runs checked: %d; unbound/not found: %d" % (len(greek_log), len(fails)))
for x in fails: P("FAIL %s" % (x,))
P("== C6 (RP quote at difference verse: not contiguous in SBL, or over a sign) [row, field, idx, run, verse, problem, sbl token for that verse in row]")
for x in c6: P("C6 %s" % (x,))
json.dump(greek_log, open(W + r"\s3_greek.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=0)
# ---- edge checks
def strip_end(s): return s.rstrip(" .,;\u00B7")
EDGE = [("21.8", "end", "ὅ ἐστιν ὁ θάνατος ὁ δεύτερος"), ("21.9", "start", "Καὶ ἦλθεν εἷς ἐκ τῶν ἑπτὰ ἀγγέλων"),
        ("21.11", "start", "ἔχουσαν τὴν δόξαν τοῦ θεοῦ"), ("21.14", "end", "ὀνόματα τῶν δώδεκα ἀποστόλων τοῦ ἀρνίου"),
        ("21.15", "start", "Καὶ ὁ λαλῶν μετ’ ἐμοῦ εἶχεν μέτρον κάλαμον χρυσοῦν"), ("21.21", "end", "ἡ πλατεῖα τῆς πόλεως χρυσίον καθαρόν"),
        ("21.22", "start", "Καὶ ναὸν οὐκ εἶδον ἐν αὐτῇ"), ("21.27", "end", "εἰ μὴ οἱ γεγραμμένοι ἐν τῷ βιβλίῳ τῆς ζωῆς τοῦ ἀρνίου"),
        ("22.1", "start", "Καὶ ἔδειξέν μοι"), ("22.3", "start", "Καὶ πᾶν κατάθεμα οὐκ ἔσται ἔτι"),
        ("22.5", "end", "καὶ βασιλεύσουσιν εἰς τοὺς αἰῶνας τῶν αἰώνων"), ("22.6", "start", "Καὶ λέγει μοι"),
        ("22.7", "start", "Καὶ ἰδού, ἔρχομαι ταχύ"), ("22.7", "end", "Μακάριος ὁ τηρῶν τοὺς λόγους τῆς προφητείας τοῦ βιβλίου τούτου"),
        ("22.8", "start", "Κἀγὼ Ἰωάννης"), ("22.9", "start", "Καὶ λέγει μοι, Ὅρα μή"), ("22.9", "end", "τῷ θεῷ προσκύνησον"),
        ("22.10", "start", "Καὶ λέγει μοι"), ("22.12", "start", "Ἰδού, ἔρχομαι ταχύ"), ("22.15", "end", "καὶ πᾶς φιλῶν καὶ ποιῶν ψεῦδος"),
        ("22.16", "start", "Ἐγὼ Ἰησοῦς ἔπεμψα"), ("22.17", "end", "ὁ θέλων λαβέτω ὕδωρ ζωῆς δωρεάν"), ("22.18", "start", "Μαρτυρῶ ἐγὼ"),
        ("22.20", "start", "Λέγει ὁ μαρτυρῶν ταῦτα"), ("22.20", "end", "Ναί, ἔρχου, κύριε Ἰησοῦ"), ("22.21", "start", "Ἡ χάρις τοῦ κυρίου")]
P("== edge checks (RP)")
for ref, side, s in EDGE:
    t = RP[k(ref)]
    res = t.startswith(s) if side == "start" else strip_end(t).endswith(s)
    P("%s %s %s %s" % ("OK " if res else "NO ", ref, side, "" if res else ("| verse " + side + ": " + (t[:60] if side == "start" else t[-70:]))))
P("SBL 22.6 start: %s" % SBL[(22, 6)].startswith("Καὶ ⸀εἶπέν μοι"))
# ---- device hits
P("== device formula hits 21:8-22:21 (key [family]: rp | sbl)")
fam_of = {}
for name, e in dev["formulae"].items():
    fam_of[name] = e.get("family")
    rv = [x for x in (e.get("verses_rp") or []) if (21, 8) <= k(x) <= (22, 21)]
    sv = [x for x in (e.get("verses_sbl") or []) if (21, 8) <= k(x) <= (22, 21)]
    if rv or sv:
        P("%s [%s]: %s | %s" % (name, e.get("family"), " ".join(map(str, rv)), " ".join(map(str, sv))))
for kk in ("family_roles", "family_role", "roles"):
    for src in (dev, dev.get("citation_sweep_constants", {})):
        if kk in src: P("ROLE %s: %s" % (kk, json.dumps(src[kk], ensure_ascii=False)[:1500]))
csc = dev.get("citation_sweep_constants", {})
P("csc role-ish keys: " + " ".join(x for x in csc if "ROLE" in x.upper() or "CLOS" in x.upper() or "ONSET" in x.upper()))
for x in csc:
    if "ROLE" in x.upper() or "CLOS" in x.upper():
        P("%s = %s" % (x, json.dumps(csc[x], ensure_ascii=False)[:600]))
P("EPISTOLARY_FRAME_PAIRS=%s AMEN_SBL_ONLY=%s AMEN_PAIRS(all)=%s SEAL_ERCHOU_PAIRS=%s" % (csc.get("EPISTOLARY_FRAME_PAIRS"), csc.get("AMEN_SBL_ONLY_PAIRS"), csc.get("AMEN_PAIRS"), csc.get("SEAL_ERCHOU_PAIRS")))
# ---- measurements
def lcr(a, b):
    A, B = skw(RP[a]), skw(RP[b]); best = (0, "")
    for i in range(len(A)):
        for j in range(len(B)):
            n = 0
            while i + n < len(A) and j + n < len(B) and A[i + n] == B[j + n]: n += 1
            if n > best[0]: best = (n, " ".join(A[i:i + n]))
    return best
P("== measurements (RP skeleton words)")
for a, b in [((21, 9), (17, 1)), ((22, 9), (19, 10)), ((22, 6), (1, 1)), ((22, 5), (21, 25)), ((22, 6), (19, 9))]:
    n, s = lcr(a, b); P("LCR %s~%s = %d [%s]" % (a, b, n, s))
q = skw("Καὶ ἔδειξέν μοι")
def has_seq(v, q):
    A = skw(RP[v]); return any(A[i:i + len(q)] == q for i in range(len(A) - len(q) + 1))
P("skeleton 'και εδειξεν μοι' RP verses: %s" % [v for v in ORDER if has_seq(v, q)])
P("byte 'Καὶ ἔδειξέν μοι' RP verses: %s" % [v for v in ORDER if "Καὶ ἔδειξέν μοι" in RP[v]])
P("skeleton 'εδειξεν' RP verses: %s" % [v for v in ORDER if "εδειξεν" in skw(RP[v])])
P("skeleton stem 'δει[κξ]' RP verses: %s" % [v for v in ORDER if any(re.match(r"δει[κξ]", w_) for w_ in skw(RP[v]))])
P("skeleton 'ερχομαι ταχυ' RP verses: %s" % [v for v in ORDER if has_seq(v, ["ερχομαι", "ταχυ"])])
P("skeleton stem 'μαρτυρ' RP verses in 21:9-22:21: %s" % [v for v in rng((21, 9), (22, 21)) if any(w_.startswith("μαρτυρ") for w_ in skw(RP[v]))])
P("count 'ἔτι' tokens in RP 22:11: %d" % skw(RP[(22, 11)]).count("ετι"))
P("RP 'λέγει μοι' skeleton verses in 21:9-22:21: %s" % [v for v in rng((21, 9), (22, 21)) if has_seq(v, ["λεγει", "μοι"])])
# ---- lexicons over prose (Greek removed)
BAN = r"\b(before|after|during|again|sequel|flashback|recapitulat\w*|parallel|cycle|restart\w*|preterist|historicist|futurist|idealist|\w*millennial|Rome|Roman|Nero|church|Israel|Mary|Marian|pope|papacy)\b"
BOOKS = r"\b(Genesis|Exodus|Leviticus|Numbers|Deuteronomy|Joshua|Judges|Ruth|Samuel|Kings|Chronicles|Ezra|Nehemiah|Esther|Job|Psalms?|Proverbs|Ecclesiastes|Song of|Isaiah|Jeremiah|Lamentations|Ezekiel|Daniel|Hosea|Joel|Amos|Obadiah|Jonah|Micah|Nahum|Habakkuk|Zephaniah|Haggai|Zechariah|Malachi|Matthew|Mark|Luke|Acts|Romans|Corinthians|Galatians|Ephesians|Philippians|Colossians|Thessalonians|Timothy|Titus|Philemon|Hebrews|James|Peter|Jude)\b"
P("== lexicon hits (rule 4/5 and C11)")
for r in rows:
    for f, i, s in strings(r):
        t = GR.sub(" ", s)
        for m in re.finditer(BAN, t, re.I): P("LEX4/5 %s %s[%s]: ...%s..." % (r["decision_id"], f, i, t[max(0, m.start() - 70):m.end() + 40]))
        for m in re.finditer(BOOKS, t): P("C11 %s %s[%s]: ...%s..." % (r["decision_id"], f, i, t[max(0, m.start() - 50):m.end() + 30]))
        for m in re.finditer(r"\d+\.\d+", t):
            if not t[max(0, m.start() - 4):m.start()] == "Rev.": P("DECIMAL %s %s[%s]: %s" % (r["decision_id"], f, i, t[max(0, m.start() - 20):m.end() + 10]))
        for m in re.finditer(r"[\u201C\"]([^\u201D\"]{3,})[\u201D\"]", t): P("ENGQUOTE %s %s: %s" % (r["decision_id"], f, m.group(0)[:80]))
        for m in re.finditer(r"\b(majuscule|minuscule)\b", t, re.I): P("T3B %s %s" % (r["decision_id"], f))
att_g, att_e = dev["attribution"]["greek"], dev["attribution"]["english"]
P("attribution lines present in device_notes: %s" % [(r["decision_id"], att_g in r["device_notes"], att_e in r["device_notes"]) for r in rows])
# ---- RP and SBL text dump for reading
dump = []
for v in rng((21, 8), (22, 21)):
    dump.append("RP %d:%d %s" % (v[0], v[1], RP[v]))
for v in rng((22, 5), (22, 21)):
    if v in diffs: dump.append("SBL %d:%d %s" % (v[0], v[1], SBL[v]))
open(W + r"\text_dump.txt", "w", encoding="utf-8", newline="\n").write("\n".join(dump) + "\n")
open(W + r"\s3_report.txt", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("report lines", len(out), "greek runs", len(greek_log), "fails", len(fails), "c6", len(c6))
