# L1F W7 diagnostics: byte facts behind candidate findings. Read-only on SP; prints a summary.
import collections, importlib.util, json, os, re, sys, unicodedata

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W7\work"


def load_rev_lib():
    p = os.path.join(SP, r"Rev\tools\rev_lib.py")
    spec = importlib.util.spec_from_file_location("rev_lib", p)
    m = importlib.util.module_from_spec(spec)
    sys.modules["rev_lib"] = m
    spec.loader.exec_module(m)
    return m


def skel(s):
    d = unicodedata.normalize("NFD", s)
    d = "".join(ch for ch in d if not unicodedata.combining(ch)).casefold().replace("ς", "σ")
    return re.sub(r"[^\w]+", " ", d).strip()


def sentences(text):
    # split after a tier parenthesis or a full stop followed by a space and a capital / Greek capital
    parts = re.split(r"(?<=[.)])\s+(?=[A-Z0-9Ͱ-Ͽἀ-῿“])", text)
    return [p for p in parts if p]


TIERS = ("MEASURED", "EXTRACTED", "TRANSCRIBED", "REPORTED", "INFERRED", "ASSUMED", "UNAVAILABLE")
PROSE = ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "literature_type_guess")


def main():
    rl = load_rev_lib()
    W = rl.load_witnesses()
    rp, web = W["rp"], W["web"]
    rows = [json.loads(l) for l in open(os.path.join(WORK, "W7_rows.jsonl"), encoding="utf-8").read().split("\n") if l.strip()]
    P = print

    P("## A. pilcrow bytes")
    rp_raw = open(os.path.join(SP, r"Rev\Rev_rp.txt"), encoding="utf-8").read()
    sbl_raw = open(os.path.join(SP, r"Rev\Rev_sbl.txt"), encoding="utf-8").read()
    P("U+00B6 in Rev_rp.txt:", rp_raw.count("¶"), "| in Rev_sbl.txt:", sbl_raw.count("¶"))
    pm = rl.load_pmarks()
    starts = pm["rp_paragraph_starts"]
    P("rp_paragraph_starts:", len(starts), "| at a chapter's first verse:", sum(1 for s in starts if str(s).endswith(".1") and re.fullmatch(r"Rev\.\d+\.1", str(s))), "| sample", starts[:3])

    P("## B. sentences naming Rev_rp.txt beside a pilcrow claim; chapter-gap sentences")
    for r in rows:
        for f in PROSE:
            for s in sentences(r[f]):
                if "pilcrow" in s and "Rev_rp.txt" in s:
                    P("  RPFILE", r["decision_id"], f, "| n=%d |" % r[f].count(s), s)
                if "gap" in s:
                    P("  GAP", r["decision_id"], f, "| n=%d |" % r[f].count(s), s)

    P("## C. untiered sentences in prose fields (attribution lines excluded)")
    attr = ("Greek witnesses: Robinson-Pierpont", "World English Bible (WEB); its attribution")
    for r in rows:
        for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
            for s in sentences(r[f]):
                if any(s.startswith(a) for a in attr):
                    continue
                if not any(t in s for t in TIERS):
                    P("  NOTIER", r["decision_id"], f, "|", s[:230])
    P("## D. tier words per row (prose + refs)")
    for r in rows:
        blob = " ".join(r[f] for f in PROSE) + " " + " ".join(r["boundary_evidence_refs"])
        c = collections.Counter(t for t in TIERS for _ in range(blob.count("(" + t + ")")))
        P("  ", r["decision_id"], dict(c))
    P("## E. WARRANT entries tiered EXTRACTED with a meaning verb")
    verbs = r"\b(ends|end|completes|heads a new|heads a further|brings|begins|is the charge that ends|is the refusal|is the effect)\b"
    n = 0
    per = collections.Counter()
    for r in rows:
        for e in r["boundary_evidence_refs"]:
            if "[WARRANT-" in e and e.rstrip().endswith("(EXTRACTED)") and re.search(verbs, e):
                n += 1
                per[r["decision_id"]] += 1
    P("  total", n, dict(per))
    P("  WARRANT entries total", sum(1 for r in rows for e in r["boundary_evidence_refs"] if "[WARRANT-" in e),
      "| tiered INFERRED", sum(1 for r in rows for e in r["boundary_evidence_refs"] if "[WARRANT-" in e and "(INFERRED)" in e))

    P("## F. recurring clauses in RP chapter 14 (skeleton match)")
    k1 = skel(" ".join(rp[(14, 17)].split()[:4]))
    k2 = skel(" ".join(rp[(14, 17)].split()[:7]))
    P("  key4:", " ".join(rp[(14, 17)].split()[:4]), "| verses:", [v for v in range(1, 21) if skel(rp[(14, v)]).startswith(k1)])
    P("  key7:", " ".join(rp[(14, 17)].split()[:7]), "| verses:", [v for v in range(1, 21) if skel(rp[(14, v)]).startswith(k2)])
    kp = skel(rp[(14, 15)].split("Π", 1)[1].split()[0]) if "Π" in rp[(14, 15)] else None
    P("  imperative token of 14:15 skeleton:", "π" + kp if kp else None, "| verses of ch14 holding it:", [v for v in range(1, 21) if kp and ("π" + kp) in skel(rp[(14, v)]).split()])
    P("  byte-identical head through token 7 at 14:15 vs 14:17:", rp[(14, 15)].split()[:7] == [t.rstrip(",") for t in rp[(14, 17)].split()[:7]] or [t.rstrip(",") for t in rp[(14, 15)].split()[:7]] == rp[(14, 17)].split()[:7])

    P("## G. 15:5-15:8 and 16:1: closing verb? ")
    for c, v in [(15, 5), (15, 6), (15, 7), (15, 8), (16, 1)]:
        toks = [t for t in skel(rp[(c, v)]).split() if "κλει" in t]
        P("  rp %d:%d tokens with κλει:" % (c, v), toks, "| WEB has closed/shut:", bool(re.search(r"\b(closed|shut)\b", web[(c, v)])))
    P("  WEB 15:5 opened:", "opened" in web[(15, 5)], "| WEB 15:8 enter:", "No one was able to enter" in web[(15, 8)])

    P("## H. legein forms in the part (RP skeleton tokens λεγων / λεγοντ* / λεγουσ*)")
    hits = []
    for (c, v), t in rp.items():
        if c in (14, 15, 16):
            for tok in skel(t).split():
                if tok == "λεγων" or tok.startswith("λεγοντ") or tok.startswith("λεγουσ") or tok == "λεγει":
                    hits.append("%d:%d %s" % (c, v, tok))
    P("  ", hits)
    P("  hode at verse head:", ["%d:%d" % k for k, t in rp.items() if k[0] in (13, 14, 15, 16) and skel(t).split()[0] == "ωδε"])

    P("## I. lexicon scans over prose fields and refs")
    lex4 = r"\b(sequel|flashback|recapitulat\w*|parallel account|cycle restart|restart|meanwhile|chronolog\w*|earlier|later|before|after|during|again|then|previous\w*|prior|outcome|fulfil\w*|future|past)\b"
    lex5 = r"\b(preterist|historicist|futurist|idealist|premillennial|amillennial|postmillennial|millenni\w*|Rome|Roman|Nero|Domitian|papa\w*|pope|Antichrist|church|Christ|Messiah|Satan|Israel|Jerusalem|rapture|tribulation|Armageddon|emperor|empire)\b"
    lex11 = r"\b(Genesis|Exodus|Leviticus|Numbers|Deuteronomy|Joshua|Psalms?|Isaiah|Jeremiah|Ezekiel|Daniel|Joel|Amos|Zechariah|Malachi|Matthew|Mark|Luke|John|Thessalonians|Peter|Old Testament|Septuagint|LXX|Moses|allusion\w*|allud\w*|echo\w*)\b"
    for name, lx in (("rule4", lex4), ("rule5", lex5), ("rule8", lex11)):
        for r in rows:
            blob = " || ".join([r[f] for f in PROSE] + r["boundary_evidence_refs"] + r["observed_substrate_signals"] + [r["parent_collection"]])
            for m in re.finditer(lx, blob):
                a, b = max(0, m.start() - 45), min(len(blob), m.end() + 45)
                P("  ", name, r["decision_id"], "|", blob[a:b].replace("\n", " "))

    P("## J. WEB word runs (5 or more words) standing outside curly quotes in prose")
    def toks(s):
        return re.findall(r"[a-z’']+", rl.norm_english(s).lower())
    for r in rows:
        m = re.match(r"Rev\.(\d+)\.(\d+)-Rev\.(\d+)\.(\d+)", r["span"])
        c1, v1, c2, v2 = map(int, m.groups())
        vs = [k for k in web if (c1, v1) <= k <= (c2, v2)]
        grams = set()
        for k in vs:
            t = toks(web[k])
            grams |= {tuple(t[i:i + 5]) for i in range(len(t) - 4)}
        for f in PROSE:
            txt = re.sub(r"“[^”]*”", " ", r[f])
            t = toks(txt)
            for i in range(len(t) - 4):
                if tuple(t[i:i + 5]) in grams:
                    P("  RUN", r["decision_id"], f, " ".join(t[i:i + 5]))
    P("## K. quotations in curly or straight single quotes, with WEB membership")
    for r in rows:
        for f in PROSE:
            for q in re.findall(r"“([^”]*)”", r[f]) + re.findall(r"(?<![A-Za-z])'([^']{3,60})'(?![A-Za-z])", r[f]):
                m = re.match(r"Rev\.(\d+)\.(\d+)-Rev\.(\d+)\.(\d+)", r["span"])
                c1, v1, c2, v2 = map(int, m.groups())
                vs = [web[k] for k in web if (c1, v1) <= k <= (c2, v2)]
                P("  ", r["decision_id"], f, repr(q), "in WEB span:", rl.web_quote_found(q, vs))

    P("## L. suite report: flag members")
    rep = json.load(open(os.path.join(WORK, "W7_rows.jsonl.validator_report.json"), encoding="utf-8"))
    P("  top keys", list(rep.keys()))
    def find(o, key, path=""):
        if isinstance(o, dict):
            for k, v in o.items():
                if k == key:
                    yield path + "/" + k, v
                yield from find(v, key, path + "/" + k)
        elif isinstance(o, list):
            for i, v in enumerate(o[:50]):
                yield from find(v, key, path + "[%d]" % i)
    for member in ("universals", "register"):
        for pth, v in find(rep, member):
            s = json.dumps(v, ensure_ascii=False)
            P("  ", member, pth, "len", len(s))
            if isinstance(v, dict):
                P("     keys", list(v.keys())[:20])
                for kk, vv in v.items():
                    if isinstance(vv, list) and vv:
                        codes = collections.Counter()
                        for it in vv:
                            if isinstance(it, dict):
                                codes[str(it.get("rule") or it.get("code") or it.get("check") or it.get("kind") or it.get("type") or sorted(it.keys()))] += 1
                            else:
                                codes[str(it)[:60]] += 1
                        P("     list", kk, len(vv), dict(codes.most_common(12)))
                        P("       sample", json.dumps(vv[0], ensure_ascii=False)[:420])
                    elif not isinstance(vv, (list, dict)):
                        P("     ", kk, "=", str(vv)[:200])
                    elif isinstance(vv, dict):
                        P("     dict", kk, json.dumps(vv, ensure_ascii=False)[:500])

    P("## M. word-study extract: shape")
    ex = os.path.join(SP, r"Rev\review\extracts\W7_word_study.v1.jsonl")
    sig = collections.Counter()
    first = {}
    n = 0
    with open(ex, encoding="utf-8") as f:
        for line in f:
            n += 1
            try:
                o = json.loads(line)
            except Exception:
                sig["<unparsed>"] += 1
                continue
            k = tuple(sorted(o.keys()))[:14]
            sig[k] += 1
            if k not in first:
                first[k] = line[:700]
    P("  lines", n, "signatures", len(sig))
    for k, c in sig.most_common(8):
        P("  SIG", c, list(k))
        P("     first:", first[k].rstrip("\n"))


main()
