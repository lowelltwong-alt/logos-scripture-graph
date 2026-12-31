"""Build one reader's record from its packet files, checking form and coverage, judging nothing. Ported from Mark/review/assemble_review.py.
Reads  PACKETS/packets.json and reviewed_rows.jsonl beside it; OUT/S01.json.. (the reader's own divisions, written before it opened
       the rows) and OUT/R01.json.. (its verdicts).
Acts is read in sittings: one model, several lanes, each on a run of packets.
  --packets-range 1-4   one sitting. Writes OUT/part_review.json.
  --join "S1=DIR:1-4,S2=DIR:5-8,..."  every sitting of ONE reader. Writes --to FILE, the lean closer's form, all rows.
Every row must carry: verdict; closeness (clear, close, very close); strongest_rival, naming a verse; and checked, one entry or more:
{"claim","ref","words"}, whose words must stand in that verse in RP, SBLGNT or the WEB (letters compared, case and signs ignored), one
ref in the row or one verse beside it. That shows a verse was opened. It does not show that the claim follows from it.
A change needs a note and a kind. kind "boundary" needs proposed spans; kind "fact" needs claims_wrong {"field","text","why","fix"}, whose
text must stand in that field of the row. Every R file carries end_review, a list that may be empty, each item naming a verse.
The kept rows and the proposed spans must cover the sitting's verses once, in order; a proposed span may run past the sitting's ends.
Joined, a conflict between two sittings is reported in "coverage", not refused: the fix pass settles it.
my_reading_first is worked out here from the S files, so it is what the reader marked before it saw the rows.
Version 2 (mk_v2.py): join packets, see --join-readings "J=DIR:91-92" with --join; alone they give OUT/join_review.json.
usage: assemble_review.v2.py --out OUT --reviewer-model M --packets-range A-B [--packets DIR]   |   --join SPEC --to FILE --reviewer-model M   |   --selftest"""
import argparse, hashlib, json, re, sys, unicodedata
from pathlib import Path
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
WRITER, BOOK = "claude-opus-5-5", "Acts"
SPAN = re.compile(BOOK + r"\.(\d+)\.(\d+)-" + BOOK + r"\.(\d+)\.(\d+)")
SEAM = re.compile(r"(\d+):(\d+)/(\d+):(\d+)")
REF = re.compile(r"\d+:\d+")
CLOSE = ("clear", "close", "very close")


def die(m): raise SystemExit("assemble_review: REFUSED: " + m)


def cover(span, web, where):
    m = SPAN.fullmatch(str(span))
    if not m: die("%s: span %r is not in the form %s.C.V-%s.C.V" % (where, span, BOOK, BOOK))
    a, b = (int(m[1]), int(m[2])), (int(m[3]), int(m[4]))
    if a not in web or b not in web or a > b: die("%s: span %s names a verse %s lacks, or runs backward" % (where, span, BOOK))
    return a, b


def letters(s):
    """Lower-case words, accents kept, every sign and mark of punctuation dropped."""
    t = "".join(c if unicodedata.category(c)[0] in "LM" else "" if c in "'’ʼ᾽" or unicodedata.category(c) == "So" else " " for c in unicodedata.normalize("NFC", str(s or "")))
    return t.casefold().split()


def checked(x, where, texts, web, a, b):
    """The entries of one row's "checked", each tested against the verse it names."""
    got, near = x.get("checked"), False
    if not isinstance(got, list) or not got: die("%s: no 'checked' entry" % where)
    for c in got:
        m = re.fullmatch(r"(\d+):(\d+)", str((c or {}).get("ref") or "").strip()); w = letters((c or {}).get("words"))
        v = (int(m[1]), int(m[2])) if m else None
        if v not in web and not (v and v in texts.get("rp", {})): die("%s: checked ref %r is not a verse of %s in the form 13:3" % (where, (c or {}).get("ref"), BOOK))
        if len(letters(c.get("claim"))) < 4: die("%s: checked entry at %s does not say what was tested" % (where, c["ref"]))
        if not w or (len(w) < 2 and w[0].isascii()): die("%s: checked entry at %s quotes no words" % (where, c["ref"]))
        if not any(w == t[i:i + len(w)] for t in (letters(T.get(v)) for T in texts.values()) for i in range(len(t) - len(w) + 1)): die("%s: %r does not stand in %s" % (where, c["words"], c["ref"]))
        i = web.index(v) if v in web else web.index(max(w_ for w_ in web if w_ < v))   # RP's 24:7 has no WEB verse: it counts as beside 24:6
        near = near or web.index(a) - 1 <= i <= web.index(b) + 1
    if not near: die("%s: no checked ref lies in the row or one verse beside it" % where)
    return [{k: c[k] for k in ("claim", "ref", "words")} for c in got]


def wrong(x, where, row):
    """The entries of "claims_wrong": the words at fault must stand in the field they are quoted from."""
    got = x.get("claims_wrong") or []
    if not isinstance(got, list): die("%s: claims_wrong must be a list" % where)
    for c in got:
        f, t = (c or {}).get("field"), " ".join(str((c or {}).get("text") or "").split())
        if f not in row: die("%s: claims_wrong names the field %r, which the row lacks" % (where, f))
        v = row[f]; vals = [" ".join(str(q).split()) for q in (v if isinstance(v, list) else [v])]
        if not t or not any(t in q for q in vals): die("%s: the words %r do not stand in %s" % (where, t[:80], f))
        if not str(c.get("why") or "").strip() or not str(c.get("fix") or "").strip(): die("%s: a claims_wrong entry needs why and fix" % where)
    return [{k: c[k] for k in ("field", "text", "why", "fix")} for c in got]


def units(starts, web):
    """The reader's own division: the book cut at every start it marked."""
    s = sorted({web[0]} | {v for v in starts if v in web}); ix = {v: i for i, v in enumerate(web)}
    return [(v, web[(ix[s[k + 1]] if k + 1 < len(s) else len(web)) - 1]) for k, v in enumerate(s)]


def assemble(raw, man, files, model, web, texts, rng=None, sittings=None):
    """raw: reviewed rows; man: packets.json; files: {name: text}; web: sorted verse list; rng: (first, last) packet of one sitting."""
    if not model or model == WRITER: die("the reviewer model is missing or the writer's")
    rs = hashlib.sha256(raw).hexdigest()
    if man["rows_file_sha256"] != rs: die("the packets were built from other rows")
    every = [json.loads(x) for x in raw.decode("utf-8").split("\n") if x.strip()]
    if sum(p["rows"] for p in man["packets"]) != len(every): die("the packets do not hold every row")
    rows, packs, i = [], [], 0
    for p in man["packets"]:
        mine = every[i:i + p["rows"]]; i += p["rows"]
        if rng is None or rng[0] <= p["n"] <= rng[1]: packs.append((p["n"], mine)); rows += mine
    if not rows: die("no packet lies in the range")
    sp = {r["decision_id"]: r["span"] for r in every}; by = {r["decision_id"]: r for r in every}; W = set(web)
    part = []
    for r in rows: x, y = cover(r["span"], W, "row"); part += [v for v in web if x <= v <= y]
    verd, ends, cosm, own, unsure, sent, marked = {}, {}, [], set(), set(), [], {}
    for n, mine in packs:
        ids, docs = [r["decision_id"] for r in mine], []
        for k in "SR":
            f = "%s%02d.json" % (k, n)
            if f not in files: die("%s is missing" % f)
            try: d = json.loads(files[f])
            except ValueError as e: die("%s is not JSON: %s" % (f, e))
            if d.get("packet") != n: die("%s says packet %r" % (f, d.get("packet")))
            docs.append(d)
        s, r = docs
        for k, box in (("seams", own), ("unsure", unsure)):
            if not isinstance(s.get(k), list): die("S%02d.json: no %s list (it may be empty)" % (n, k))
            for x in s[k]:
                m = SEAM.fullmatch(str(x).strip())
                if not m: die("S%02d.json: %r is not in the form 7:30/7:31" % (n, x))
                a, b = (int(m[1]), int(m[2])), (int(m[3]), int(m[4]))
                if a not in W or b not in W or web.index(b) != web.index(a) + 1: die("S%02d.json: %s are not two verses in a row" % (n, x))
                box.add(b)
                if k == "seams": marked.setdefault(b, set()).add(n)
        for x in r.get("rows", []):
            d, w = x.get("decision_id"), "R%02d.json %s" % (n, x.get("decision_id")); note = str(x.get("note") or "").strip()
            if d not in ids: die("%s: not a row of this packet" % w)
            if d in verd: die("%s: two verdicts" % w)
            v, kind, prop = x.get("verdict"), x.get("kind"), x.get("proposed") or None
            if v not in ("keep", "change"): die("%s: verdict %r" % (w, v))
            if v == "change" and (not note or kind not in ("boundary", "fact")): die("%s: a change needs a note and a kind, boundary or fact" % w)
            if (v == "change" and kind == "boundary") != bool(prop): die("%s: 'proposed' belongs to a boundary change, and only there" % w)
            if x.get("closeness") not in CLOSE: die("%s: closeness must be one of %s" % (w, ", ".join(CLOSE)))
            if not REF.search(str(x.get("strongest_rival") or "")): die("%s: strongest_rival names no verse" % w)
            bad = wrong(x, w, by[d])
            if v == "change" and kind == "fact" and not bad: die("%s: a fact change must quote the words at fault in claims_wrong" % w)
            if v == "keep" and bad: die("%s: a keep cannot carry claims_wrong" % w)
            o = {"decision_id": d, "span": sp[d], "verdict": v, "boundary": "wrong" if kind == "boundary" and v == "change" else "right",
                 "closeness": x["closeness"], "strongest_rival": x["strongest_rival"], "note": note}
            if v == "change": o["kind"] = kind
            if prop:
                if not isinstance(prop, list): die("%s: proposed must be a list of spans" % w)
                for q in prop: cover(q, W, w)
                o["proposed"] = prop
            o["claims_wrong"] = bad; o["checked"] = checked(x, w, texts, web, *cover(sp[d], W, w)); o["claims_checked"] = len(o["checked"])
            verd[d] = o
        gone = [d for d in ids if d not in verd]
        if gone: die("R%02d.json gives no verdict on %s" % (n, ", ".join(gone)))
        for x in r.get("open_end_rulings", []):
            if x.get("span") in ends or x.get("ruling") not in ("accept", "fix") or not str(x.get("reason") or "").strip(): die("R%02d.json: bad, repeated or unreasoned ruling on %r" % (n, x.get("span")))
            ends[x["span"]] = {k: x[k] for k in ("span", "ruling", "reason")}
        if not isinstance(r.get("end_review"), list): die("R%02d.json: no end_review list (it may be empty)" % n)
        for x in r["end_review"]:
            if not REF.search(str((x or {}).get("verse") or "")) or not str(x.get("what") or "").strip(): die("R%02d.json: an end_review item needs verse (such as 4:12) and what" % n)
            sent.append({"verse": x["verse"], "what": x["what"], "packet": n})
        cosm += r.get("cosmetic", [])
    want = {e for e in man["open_ends"] if e in {r["span"] for r in rows}}
    if set(ends) != want: die("open sentence ends without a ruling: %s; rulings on others: %s" % (sorted(want - set(ends)), sorted(set(ends) - want)))
    spans = {sp[d] for d, o in verd.items() if "proposed" not in o} | {q for o in verd.values() for q in o.get("proposed", [])}
    got = []
    for a, b in sorted(cover(s, W, "coverage") for s in spans): got += [v for v in part if a <= v <= b]
    dup, miss = sorted({v for v in got if got.count(v) > 1}), [v for v in part if v not in set(got)]
    if got != part and not sittings: die("your kept rows and proposed spans do not cover your verses once: covered twice %s; not covered %s" % (dup[:5], miss[:5]))
    c = lambda q: "%d:%d" % q  # noqa: E731
    if sittings:
        U = units(own, web)
        for o in verd.values():
            a, b = cover(o["span"], W, "row")
            o["my_reading_first"] = ", ".join("%s.%d.%d-%s.%d.%d" % (BOOK, *u, BOOK, *v) for u, v in U if u <= b and v >= a)
    edge = {cover(r["span"], W, "row")[0] for r in rows if cover(r["span"], W, "row")[0] != web[0]}
    inner = own & set(part)
    chg = [o for o in verd.values() if o["verdict"] == "change"]
    out = {"schema": "m8_acts_full_read.v1", "book": BOOK, "writer_model": WRITER, "reviewer_model": model, "rows_sha256": rs, "rows": [verd[r["decision_id"]] for r in rows],
           "open_end_rulings": [ends[k] for k in sorted(ends)], "end_review": sent, "cosmetic": cosm,
           "own_seams": {"row_seams": len(edge), "marked": len(inner), "agree": len(inner & edge), "row_seams_not_marked": [c(v) for v in sorted(edge - own - unsure)], "marked_not_row_seams": [c(v) for v in sorted(inner - edge)], "unsure": [c(v) for v in sorted(unsure)]},
           "counts": {"keep": len(rows) - len(chg), "change_boundary": sum(o["kind"] == "boundary" for o in chg), "change_fact": sum(o["kind"] == "fact" for o in chg), "open_ends": len(ends), "cosmetic": len(cosm), "end_review": len(sent),
                      **{q.replace(" ", "_"): sum(o["closeness"] == q for o in verd.values()) for q in CLOSE}},
           "assembled_by": "Acts/review/assemble_review.py (form and coverage only; no judgement)"}
    if sittings:
        first = {cover(mine[0]["span"], W, "row")[0]: n for n, mine in packs[1:]}
        out["sittings"] = sittings
        out["coverage"] = {"once": got == part, "covered_twice": [c(v) for v in dup], "not_covered": [c(v) for v in miss]}
        out["packet_edges_marked_on_one_side_only"] = [c(v) for v, n in sorted(first.items()) if len(marked.get(v, set()) & {n - 1, n}) == 1]
    return out


def merge_joins(files, jfiles, jman, jrows, rows, lanes):
    """Work one reader's join packets into its sitting files, in memory. Returns (files, what each reading said)."""
    F = {n: json.loads(t) for n, t in files.items()}; told, i = [], 0; pos = {r["decision_id"]: k for k, r in enumerate(rows)}
    where = {x["decision_id"]: (n, k) for n, d in F.items() if n[0] == "R" for k, x in enumerate(d["rows"])}
    for p in jman["packets"]:
        mine = jrows[i:i + p["rows"]]; i += p["rows"]; s, r = (json.loads(jfiles["%s%02d.json" % (k, p["n"])]) for k in "SR")
        files_of = [where[x["decision_id"]][0] for x in mine]; k = next(q for q in range(1, len(mine)) if files_of[q] != files_of[q - 1])
        a, b = mine[k - 1]["span"].split("-")[-1], mine[k]["span"].split("-")[0]; seam = "/".join("%s:%s" % tuple(v.split(".")[1:]) for v in (a, b)); said = {}
        for n in (files_of[k - 1], files_of[k]):
            d = F["S" + n[1:]]; said[n[1:3]] = "seam" if seam in d["seams"] else "unsure" if seam in d["unsure"] else "no seam"
            for q in ("seams", "unsure"): d[q] = [x for x in d[q] if x != seam] + ([seam] if seam in s[q] else [])
        one = {"packet": p["n"], "lane": lanes.get(p["n"]), "join": seam, "this_reading": "seam" if seam in s["seams"] else "unsure" if seam in s["unsure"] else "no seam", "sittings": said, "rows": []}
        for x in r["rows"]:
            n, q = where[x["decision_id"]]; old = F[n]["rows"][q]; one["rows"].append({"decision_id": x["decision_id"], "sitting": old, "this_reading": x})
            new = dict(x if x["verdict"] == "change" and old["verdict"] == "keep" else old); new["closeness"] = max((old["closeness"], x["closeness"]), key=CLOSE.index); F[n]["rows"][q] = new
        F[files_of[k]]["end_review"] = F[files_of[k]]["end_review"] + r["end_review"]; told.append(one)
    return {n: json.dumps(d, ensure_ascii=False) for n, d in F.items()}, told


def selftest():
    web = [(1, v) for v in range(1, 13)]; R = [("A-1", "Acts.1.1-Acts.1.4"), ("A-2", "Acts.1.5-Acts.1.8"), ("B-1", "Acts.1.9-Acts.1.12")]
    raw = "".join(json.dumps({"decision_id": d, "span": s, "confidence": "medium", "boundary_rationale": "The crowd comes\nback here.", "refs": ["one item", "two items"]}) + "\n" for d, s in R).encode()
    man = {"rows_file_sha256": hashlib.sha256(raw).hexdigest(), "open_ends": ["Acts.1.5-Acts.1.8"], "packets": [{"n": 1, "rows": 2}, {"n": 2, "rows": 1}]}
    TX = {"rp": {v: "⸀Καὶ ἦλθεν, κατ’ ἰδίαν%s·" % ("" if v[1] != 4 else " πάλιν") for v in web}, "web": {v: "He came, again; and they don’t go%s." % ("" if v[1] != 9 else " home") for v in web}}
    first = {"A-1": "1:2", "A-2": "1:5", "B-1": "1:9"}
    C = lambda ref, words, claim="the crowd comes back here": {"checked": [{"claim": claim, "ref": ref, "words": words}]}  # noqa: E731
    K = lambda d, **k: {q: v for q, v in {**{"decision_id": d, "verdict": "keep", "note": "", "closeness": "clear", "strongest_rival": "1:2 - fails"}, **C(first[d], "ἦλθεν"), **k}.items() if v != "DROP"}  # noqa: E731
    B = lambda d, p, **k: K(d, verdict="change", kind="boundary", note="x", proposed=p, **k)  # noqa: E731
    F = lambda d, f="boundary_rationale", t="crowd comes back", **k: K(d, verdict="change", kind="fact", note="x", claims_wrong=[{"field": f, "text": t, "why": "w", "fix": "z"}], **k)  # noqa: E731
    E = [{"span": "Acts.1.5-Acts.1.8", "ruling": "accept", "reason": "y"}]; S1 = {"packet": 1, "seams": ["1:4/1:5"], "unsure": []}; S2 = {"packet": 2, "seams": ["1:8/1:9"], "unsure": ["1:10/1:11"]}

    def go(r1=None, r2=None, e=E, m="claude-fable-5-2", s1=S1, s2=S2, drop=None, raw_=raw, er=(), er2=(), rng=None, sit=None):
        f = {"S01.json": json.dumps(s1), "S02.json": json.dumps(s2), "R01.json": json.dumps({"packet": 1, "rows": r1 or [K("A-1"), K("A-2")], "open_end_rulings": e, "end_review": er}),
             "R02.json": json.dumps({"packet": 2, "rows": r2 or [K("B-1")], "end_review": er2})}
        f.pop(drop, None)
        try: return assemble(raw_, man, f, m, web, TX, rng, sit)
        except SystemExit as x: return str(x)
    both = ["Acts.1.1-Acts.1.3", "Acts.1.4-Acts.1.8"]; far = ["Acts.1.5-Acts.1.9", "Acts.1.10-Acts.1.12"]; J = [{"lane": "S1", "packets": "1-1"}, {"lane": "S2", "packets": "2-2"}]
    T = [("all kept", go(), None), ("a seam moved, both rows", go([B("A-1", both), B("A-2", both)]), None), ("a row split", go([K("A-1"), B("A-2", ["Acts.1.5-Acts.1.6", "Acts.1.7-Acts.1.8"])]), None),
         ("a seam moved across packets", go([K("A-1"), B("A-2", far)], [B("B-1", far)]), None), ("a fact change", go([F("A-1"), K("A-2")]), None), ("a fact change in a list field", go([F("A-1", "refs", "two items"), K("A-2")]), None),
         ("one sitting", go(rng=(1, 1), drop="R02.json"), None), ("the second sitting", go(rng=(2, 2), drop="R01.json"), None), ("a sitting proposes past its end", go([K("A-1"), B("A-2", far)], rng=(1, 1), drop="R02.json"), None),
         ("joined", go(sit=J), None), ("joined, the sittings disagree on a seam", go([K("A-1"), B("A-2", far)], sit=J), None),
         ("the same, not joined", go([K("A-1"), B("A-2", far)]), "cover your verses once"), ("a gap in one sitting", go([B("A-1", ["Acts.1.1-Acts.1.3"]), K("A-2")], rng=(1, 1)), "cover your verses once"),
         ("a seam moved, one row only", go([B("A-1", both), K("A-2")]), "cover your verses once"), ("a row without a verdict", go([K("A-1")]), "gives no verdict"), ("two verdicts", go([K("A-1"), K("A-1"), K("A-2")]), "two verdicts"),
         ("a row of another packet", go([K("A-1"), K("A-2"), K("B-1")]), "not a row of this packet"), ("a change with no note", go([K("A-1", verdict="change", kind="fact"), K("A-2")]), "needs a note"),
         ("a change with no kind", go([K("A-1", verdict="change", note="x"), K("A-2")]), "needs a note and a kind"), ("boundary, nothing proposed", go([K("A-1", verdict="change", kind="boundary", note="x"), K("A-2")]), "belongs to a boundary"),
         ("a keep that proposes", go([K("A-1", proposed=both), K("A-2")]), "belongs to a boundary"), ("a bad span", go([B("A-1", ["1:1-1:4"]), K("A-2")]), "not in the form"), ("another book's span", go([B("A-1", ["Mark.1.1-Mark.1.4"]), K("A-2")]), "not in the form"),
         ("a verse Acts lacks", go([B("A-1", ["Acts.1.1-Acts.1.40"]), K("A-2")]), "Acts lacks"), ("no open-end ruling", go(e=[]), "without a ruling"), ("an unreasoned ruling", go(e=[dict(E[0], reason=" ")]), "unreasoned"),
         ("the writer's model", go(m=WRITER), "the writer's"), ("no seam file", go(drop="S01.json"), "S01.json is missing"), ("a bad seam", go(s1=dict(S1, seams=["1:4"])), "not in the form"), ("a seam that skips a verse", go(s1=dict(S1, seams=["1:4/1:6"])), "two verses in a row"),
         ("no unsure list", go(s1={"packet": 1, "seams": []}), "no unsure list"), ("the wrong packet number", go(s1=dict(S1, packet=2)), "says packet"), ("other rows", go(raw_=raw + b"\n"), "built from other rows"),
         ("no closeness", go([K("A-1", closeness="DROP"), K("A-2")]), "closeness must be"), ("another word for closeness", go([K("A-1", closeness="medium"), K("A-2")]), "closeness must be"), ("no rival", go([K("A-1", strongest_rival="none"), K("A-2")]), "names no verse"),
         ("no end_review list", go(er=None), "no end_review list"), ("an end_review item with no verse", go(er=[{"verse": "", "what": "x"}]), "needs verse"), ("an end_review item", go(er=[{"verse": "1:4/1:5", "what": "x"}]), None),
         ("a fact change that quotes nothing", go([K("A-1", verdict="change", kind="fact", note="x"), K("A-2")]), "must quote the words"), ("words that are not in the field", go([F("A-1", t="crowd goes away"), K("A-2")]), "do not stand in"),
         ("a field the row lacks", go([F("A-1", f="reason"), K("A-2")]), "which the row lacks"), ("a keep with a wrong claim", go([K("A-1", claims_wrong=[{"field": "confidence", "text": "medium", "why": "w", "fix": "z"}]), K("A-2")]), "a keep cannot"),
         ("checked words, signs and case aside", go([K("A-1", **C("1:2", "καὶ ἦλθεν κατ᾽ ἰδίαν")), K("A-2", **C("1:5", "they don't go"))]), None), ("one verse beside the row", go([K("A-1", **C("1:5", "ἦλθεν")), K("A-2")]), None),
         ("no checked entry", go([K("A-1", checked="DROP"), K("A-2")]), "no 'checked'"), ("an empty list", go([K("A-1", checked=[]), K("A-2")]), "no 'checked'"), ("words of another verse", go([K("A-1", **C("1:2", "ἰδίαν πάλιν")), K("A-2")]), "does not stand in"),
         ("a wrong accent", go([K("A-1", **C("1:2", "ἤλθεν")), K("A-2")]), "does not stand in"), ("words cut inside a word", go([K("A-1", **C("1:2", "λθεν κατ")), K("A-2")]), "does not stand in"), ("no words", go([K("A-1", **C("1:2", " ... ")), K("A-2")]), "quotes no words"),
         ("one English word", go([K("A-1", **C("1:2", "came")), K("A-2")]), "quotes no words"), ("no claim", go([K("A-1", **C("1:2", "ἦλθεν", "yes")), K("A-2")]), "does not say what"), ("every ref far from the row", go([K("A-1", **C("1:7", "ἦλθεν")), K("A-2")]), "one verse beside it")]
    bad = [n for n, g, w in T if (w is None) != isinstance(g, dict) or (w and w not in str(g))]
    g = {n: v for n, v, w in T}; j = g["joined"]
    if isinstance(j, dict):
        if [x["my_reading_first"] for x in j["rows"]] != [s for _, s in R] or not j["coverage"]["once"]: bad.append("my_reading_first when the reader marked every seam")
        if j["packet_edges_marked_on_one_side_only"] != ["1:9"]: bad.append("packet edge marked once")
    x = go(s1=dict(S1, seams=["1:2/1:3"]), s2=dict(S2, seams=[]), sit=J)
    if not isinstance(x, dict) or [y["my_reading_first"] for y in x["rows"]] != ["Acts.1.1-Acts.1.2, Acts.1.3-Acts.1.12", "Acts.1.3-Acts.1.12", "Acts.1.3-Acts.1.12"]: bad.append("my_reading_first when the reader cut elsewhere")
    y = g["joined, the sittings disagree on a seam"]
    if isinstance(y, dict) and (y["coverage"]["once"] or y["coverage"]["covered_twice"] != ["1:9", "1:10", "1:11", "1:12"]): bad.append("a conflict between sittings is reported")
    if isinstance(g["all kept"], dict) and (g["all kept"]["own_seams"]["agree"], g["all kept"]["own_seams"]["row_seams"]) != (2, 2): bad.append("own seams")
    X = lambda d, span: {"decision_id": d, "span": span}  # noqa: E731
    jm = {"packets": [{"n": 91, "rows": 2}]}; jr = [X(*R[1]), X(*R[2])]; rw = [X(*q) for q in R]
    def both_ways(s91, r91, s1=S1, s2=S2):
        f = {"S01.json": json.dumps(s1), "S02.json": json.dumps(s2), "R01.json": json.dumps({"packet": 1, "rows": [K("A-1"), K("A-2", closeness="close")], "open_end_rulings": E, "end_review": []}), "R02.json": json.dumps({"packet": 2, "rows": [K("B-1")], "end_review": []})}
        g, told = merge_joins(f, {"S91.json": json.dumps(s91), "R91.json": json.dumps(r91)}, jm, jr, rw, {91: "J"})
        return assemble(raw, man, g, "claude-fable-5-2", web, TX, None, J), told
    y, told = both_ways({"packet": 91, "seams": [], "unsure": []}, {"rows": [B("A-2", ["Acts.1.5-Acts.1.12"], closeness="very close"), B("B-1", ["Acts.1.5-Acts.1.12"])], "end_review": [{"verse": "1:9", "what": "x"}]})
    if [q["verdict"] for q in y["rows"]] != ["keep", "change", "change"] or [q["closeness"] for q in y["rows"]] != ["clear", "very close", "clear"]: bad.append("a join reading's change stands")
    if y["rows"][1]["my_reading_first"] != "Acts.1.5-Acts.1.12" or told[0]["sittings"] != {"01": "no seam", "02": "seam"} or told[0]["this_reading"] != "no seam" or len(y["end_review"]) != 1 or not y["coverage"]["once"]: bad.append("the join's seam comes from the join reading")
    y, told = both_ways({"packet": 91, "seams": ["1:8/1:9"], "unsure": []}, {"rows": [K("A-2"), K("B-1")], "end_review": []}, s2=dict(S2, seams=[]))
    if y["rows"][2]["my_reading_first"] != "Acts.1.9-Acts.1.12" or y["rows"][1]["closeness"] != "close" or y["packet_edges_marked_on_one_side_only"]: bad.append("a join marked by the join reading only")
    apart = [(1, v) for v in (1, 2, 3, 4, 9, 10, 11, 12)]; ar = raw.split(b"\n"); ar = ar[0] + b"\n" + ar[2] + b"\n"; am = {"rows_file_sha256": hashlib.sha256(ar).hexdigest(), "open_ends": [], "packets": [{"n": 91, "rows": 1}, {"n": 92, "rows": 1}]}
    f = {"S91.json": json.dumps({"packet": 91, "seams": [], "unsure": []}), "S92.json": json.dumps({"packet": 92, "seams": [], "unsure": []}), "R91.json": json.dumps({"packet": 91, "rows": [K("A-1")], "end_review": []}), "R92.json": json.dumps({"packet": 92, "rows": [K("B-1")], "end_review": []})}
    try: assemble(ar, am, f, "claude-fable-5-2", web, TX, (91, 92))
    except SystemExit as x: bad.append("two places apart: %s" % x)
    print(json.dumps({"selftest": "FAIL" if bad else "PASS", "cases": len(T) + 9, "fails": bad}, ensure_ascii=False)); return 1 if bad else 0


def main():
    ap = argparse.ArgumentParser()
    for n in ("--out", "--reviewer-model", "--packets-range", "--join", "--to", "--join-readings"): ap.add_argument(n)
    ap.add_argument("--packets", default=str(HERE / "r1" / "packets")); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(); sys.stdout.reconfigure(encoding="utf-8")
    if a.selftest: return selftest()
    sys.path.insert(0, str(HERE.parent / "tools")); import acts_lib
    k = Path(a.packets); man = json.loads((k / "packets.json").read_text(encoding="utf-8")); raw = (k.parent / "reviewed_rows.jsonl").read_bytes()
    T = acts_lib.load_witnesses(); web = sorted(T["web"]); files, sit, rng = {}, None, None
    two = lambda s: tuple(int(x) for x in re.fullmatch(r"(\d+)-(\d+)", s).groups())  # noqa: E731
    take = lambda d, lo, hi: {n: (Path(d) / n).read_text(encoding="utf-8") for p in range(lo, hi + 1) for n in ("S%02d.json" % p, "R%02d.json" % p) if (Path(d) / n).is_file()}  # noqa: E731
    if a.join:
        if not (a.to and a.reviewer_model): die("--to and --reviewer-model are required with --join")
        sit, seen = [], []
        for x in a.join.split(","):
            lane, rest = x.split("=", 1); d, r = rest.rsplit(":", 1); lo, hi = two(r); seen += range(lo, hi + 1); files.update(take(d, lo, hi))
            sit.append({"lane": lane, "packets": r, "files": {n: hashlib.sha256(t.encode("utf-8")).hexdigest() for n, t in sorted(take(d, lo, hi).items())}})
        if seen != [p["n"] for p in man["packets"]]: die("the sittings cover packets %s" % seen)
        target = Path(a.to); told = []
        if a.join_readings:
            jk = HERE / "r1/joins/packets"; jm = json.loads((jk / "packets.json").read_text(encoding="utf-8")); jraw = (jk.parent / "reviewed_rows.jsonl").read_bytes(); jf, lanes = {}, {}
            for x in a.join_readings.split(","):
                lane, rest = x.split("=", 1); d, r = rest.rsplit(":", 1); lo, hi = two(r); got = take(d, lo, hi); jf.update(got); lanes.update({n: lane for n in range(lo, hi + 1)})
                sit.append({"lane": lane, "packets": r, "files": {n: hashlib.sha256(t.encode("utf-8")).hexdigest() for n, t in sorted(got.items())}})
            assemble(jraw, jm, jf, a.reviewer_model, web, T, (91, 92))
            files, told = merge_joins(files, jf, jm, [json.loads(q) for q in jraw.decode("utf-8").split("\n") if q], [json.loads(q) for q in raw.decode("utf-8").split("\n") if q], lanes)
    else:
        if not (a.out and a.reviewer_model and a.packets_range): die("--out, --reviewer-model and --packets-range are required")
        rng = two(a.packets_range); files = take(a.out, *rng); target = Path(a.out) / ("join_review.json" if rng[0] > 90 else "part_review.json")
    j = assemble(raw, man, files, a.reviewer_model, web, T, rng, sit)
    if a.join and told: j["join_readings"] = told
    b = (json.dumps(j, ensure_ascii=False, indent=1) + "\n").encode("utf-8"); target.write_bytes(b)
    print(json.dumps({"written": str(target), "sha256": hashlib.sha256(b).hexdigest(), **j["counts"], "own_seams": {q: j["own_seams"][q] for q in ("row_seams", "marked", "agree")}, **({"coverage": j["coverage"]} if sit else {})})); return 0


if __name__ == "__main__":
    sys.exit(main())
