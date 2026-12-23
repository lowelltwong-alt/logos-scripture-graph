"""Build one reader's review.json (the lean closer's form) from its packet files, checking form and coverage, judging nothing.
Reads  PACKETS/packets.json and reviewed_rows.jsonl beside it; OUT/S01.json.. and OUT/R01.json.. .
Writes OUT/review.json only (replaced on a re-run; it is the reader's own file). Refuses, naming the file, on: a missing or
extra packet file; a row with no verdict, two verdicts, or of another packet; a change with no note or no kind; a boundary
change with no usable "proposed"; a fact change or a keep that carries one; an open sentence end without a ruling and a
reason; and unless the kept rows and the proposed spans together cover the book once, in order.
With --need-checked every row must also carry "checked": [{"claim", "ref": "C:V", "words"}], and the words must stand in that
verse in RP, SBLGNT or the WEB (letters compared, case and signs ignored); one ref must lie in the row or one verse beside it.
That shows a verse was opened. It does not show that the claim follows from it.
usage: assemble_review.py --out OUT --reviewer-model M [--packets DIR] [--need-checked]   |   --selftest"""
import argparse, hashlib, json, re, sys, unicodedata
from pathlib import Path
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
WRITER = "claude-opus-5-5"
SPAN = re.compile(r"Mark\.(\d+)\.(\d+)-Mark\.(\d+)\.(\d+)")
SEAM = re.compile(r"(\d+):(\d+)/(\d+):(\d+)")


def die(m): raise SystemExit("assemble_review: REFUSED: " + m)


def cover(span, web, where):
    m = SPAN.fullmatch(str(span))
    if not m: die("%s: span %r is not in the form Mark.C.V-Mark.C.V" % (where, span))
    a, b = (int(m[1]), int(m[2])), (int(m[3]), int(m[4]))
    if a not in web or b not in web or a > b: die("%s: span %s names a verse Mark lacks, or runs backward" % (where, span))
    return a, b


def letters(s):
    """Lower-case words, accents kept, every sign and mark of punctuation dropped."""
    t = "".join(c if unicodedata.category(c)[0] in "LM" else "" if c in "'\u2019\u02bc\u1fbd" or unicodedata.category(c) == "So" else " " for c in unicodedata.normalize("NFC", str(s or "")))
    return t.casefold().split()


def checked(x, where, texts, web, a, b):
    """The entries of one row's "checked", each tested against the verse it names."""
    got, near = x.get("checked"), False
    if not isinstance(got, list) or not got: die("%s: no 'checked' entry" % where)
    for c in got:
        m = re.fullmatch(r"(\d+):(\d+)", str((c or {}).get("ref") or "").strip()); w = letters((c or {}).get("words"))
        v = (int(m[1]), int(m[2])) if m else None
        if v not in web: die("%s: checked ref %r is not a verse of Mark in the form 13:3" % (where, (c or {}).get("ref")))
        if len(letters(c.get("claim"))) < 4: die("%s: checked entry at %s does not say what was tested" % (where, c["ref"]))
        if not w or (len(w) < 2 and w[0].isascii()): die("%s: checked entry at %s quotes no words" % (where, c["ref"]))
        if not any(w == t[i:i + len(w)] for t in (letters(T.get(v)) for T in texts.values()) for i in range(len(t) - len(w) + 1)): die("%s: %r does not stand in %s" % (where, c["words"], c["ref"]))
        i = web.index(v); near = near or web.index(a) - 1 <= i <= web.index(b) + 1
    if not near: die("%s: no checked ref lies in the row or one verse beside it" % where)
    return [{k: c[k] for k in ("claim", "ref", "words")} for c in got]


def assemble(raw, man, files, model, web, texts=None):
    """raw: reviewed rows; man: packets.json; files: {name: text}; web: sorted verse list."""
    if not model or model == WRITER: die("the reviewer model is missing or the writer's")
    rs = hashlib.sha256(raw).hexdigest()
    if man["rows_file_sha256"] != rs: die("the packets were built from other rows")
    rows = [json.loads(x) for x in raw.decode("utf-8").split("\n") if x.strip()]; sp = {r["decision_id"]: r["span"] for r in rows}
    W = set(web); verd, ends, cosm, own, unsure, i = {}, {}, [], set(), set(), 0
    for p in man["packets"]:
        n = p["n"]; mine = [r["decision_id"] for r in rows[i:i + p["rows"]]]; i += p["rows"]
        docs = []
        for k in "SR":
            f = "%s%02d.json" % (k, n)
            if f not in files: die("%s is missing" % f)
            try: d = json.loads(files[f])
            except ValueError as e: die("%s is not JSON: %s" % (f, e))
            if d.get("packet") != n: die("%s says packet %r" % (f, d.get("packet")))
            docs.append(d)
        s, r = docs
        for k, box in (("seams", own), ("unsure", unsure)):
            for x in s.get(k, []):
                m = SEAM.fullmatch(str(x).strip())
                if not m: die("S%02d.json: %r is not in the form 7:30/7:31" % (n, x))
                box.add((int(m[3]), int(m[4])))
        for x in r.get("rows", []):
            d, w = x.get("decision_id"), "R%02d.json %s" % (n, x.get("decision_id")); note = str(x.get("note") or "").strip()
            if d not in mine: die("%s: not a row of this packet" % w)
            if d in verd: die("%s: two verdicts" % w)
            v, kind, prop = x.get("verdict"), x.get("kind"), x.get("proposed") or None
            if v not in ("keep", "change"): die("%s: verdict %r" % (w, v))
            if v == "change" and (not note or kind not in ("boundary", "fact")): die("%s: a change needs a note and a kind, boundary or fact" % w)
            if (v == "change" and kind == "boundary") != bool(prop): die("%s: 'proposed' belongs to a boundary change, and only there" % w)
            o = {"decision_id": d, "verdict": v, "note": note}
            if v == "change": o["kind"] = kind
            if prop:
                if not isinstance(prop, list): die("%s: proposed must be a list of spans" % w)
                for q in prop: cover(q, W, w)
                o["proposed"] = prop
            if texts: o["checked"] = checked(x, w, texts, web, *cover(sp[d], W, w))
            verd[d] = o
        gone = [d for d in mine if d not in verd]
        if gone: die("R%02d.json gives no verdict on %s" % (n, ", ".join(gone)))
        for x in r.get("open_end_rulings", []):
            if x.get("span") in ends or x.get("ruling") not in ("accept", "fix") or not str(x.get("reason") or "").strip(): die("R%02d.json: bad, repeated or unreasoned ruling on %r" % (n, x.get("span")))
            ends[x["span"]] = {k: x[k] for k in ("span", "ruling", "reason")}
        cosm += r.get("cosmetic", [])
    if i != len(rows): die("the packets hold %d of %d rows" % (i, len(rows)))
    if set(ends) != set(man["open_ends"]): die("open sentence ends without a ruling: %s; rulings on others: %s" % (sorted(set(man["open_ends"]) - set(ends)), sorted(set(ends) - set(man["open_ends"]))))
    spans = {sp[d] for d, o in verd.items() if "proposed" not in o} | {q for o in verd.values() for q in o.get("proposed", [])}
    got = []
    for a, b in sorted(cover(s, W, "coverage") for s in spans): got += [v for v in web if a <= v <= b]
    if got != web:
        dup = sorted({v for v in got if got.count(v) > 1})[:5]; miss = [v for v in web if v not in set(got)][:5]
        die("your kept rows and proposed spans do not cover Mark once: covered twice %s; not covered %s" % (dup, miss))
    edge = {cover(sp[r["decision_id"]], W, "row")[0] for r in rows[1:]}
    chg = [o for o in verd.values() if o["verdict"] == "change"]
    return {"book": "Mark", "writer_model": WRITER, "reviewer_model": model, "rows_sha256": rs, "rows": [verd[r["decision_id"]] for r in rows],
            "open_end_rulings": [ends[k] for k in sorted(ends)], "cosmetic": cosm,
            "own_seams": {"row_seams": len(edge), "marked": len(own), "agree": len(own & edge), "row_seams_not_marked": ["%d:%d" % v for v in sorted(edge - own - unsure)], "marked_not_row_seams": ["%d:%d" % v for v in sorted(own - edge)], "unsure": ["%d:%d" % v for v in sorted(unsure)]},
            "counts": {"keep": len(rows) - len(chg), "change_boundary": sum(o["kind"] == "boundary" for o in chg), "change_fact": sum(o["kind"] == "fact" for o in chg), "open_ends": len(ends), "cosmetic": len(cosm)},
            "assembled_by": "assemble_review.py (form and coverage only; no judgement)"}


def selftest():
    web = [(1, v) for v in range(1, 13)]; R = [("A-1", "Mark.1.1-Mark.1.4"), ("A-2", "Mark.1.5-Mark.1.8"), ("B-1", "Mark.1.9-Mark.1.12")]
    raw = "".join(json.dumps({"decision_id": d, "span": s}) + "\n" for d, s in R).encode()
    man = {"rows_file_sha256": hashlib.sha256(raw).hexdigest(), "open_ends": ["Mark.1.5-Mark.1.8"], "packets": [{"n": 1, "rows": 2}, {"n": 2, "rows": 1}]}
    K = lambda d, **k: dict({"decision_id": d, "verdict": "keep", "note": ""}, **k)  # noqa: E731
    B = lambda d, p: K(d, verdict="change", kind="boundary", note="x", proposed=p)  # noqa: E731
    E = [{"span": "Mark.1.5-Mark.1.8", "ruling": "accept", "reason": "y"}]

    def go(r1, r2, e=E, m="claude-fable-5-2", s1=None, drop=None, raw_=raw, tx=None):
        f = {"S01.json": json.dumps(s1 or {"packet": 1, "seams": ["1:4/1:5"]}), "S02.json": json.dumps({"packet": 2, "seams": ["1:8/1:9"]}),
             "R01.json": json.dumps({"packet": 1, "rows": r1, "open_end_rulings": e}), "R02.json": json.dumps({"packet": 2, "rows": r2})}
        f.pop(drop, None)
        try: return assemble(raw_, man, f, m, web, tx)
        except SystemExit as x: return str(x)
    k3 = [K("B-1")]; both = ["Mark.1.1-Mark.1.3", "Mark.1.4-Mark.1.8"]
    T = [("all kept", go([K("A-1"), K("A-2")], k3), None), ("a seam moved, both rows", go([B("A-1", both), B("A-2", both)], k3), None),
         ("a row split", go([K("A-1"), B("A-2", ["Mark.1.5-Mark.1.6", "Mark.1.7-Mark.1.8"])], k3), None),
         ("a seam moved across packets", go([K("A-1"), B("A-2", ["Mark.1.5-Mark.1.9", "Mark.1.10-Mark.1.12"])], [B("B-1", ["Mark.1.5-Mark.1.9", "Mark.1.10-Mark.1.12"])]), None),
         ("a fact change", go([K("A-1", verdict="change", kind="fact", note="x"), K("A-2")], k3), None),
         ("a seam moved, one row only", go([B("A-1", both), K("A-2")], k3), "cover Mark once"), ("a gap", go([B("A-1", ["Mark.1.1-Mark.1.3"]), K("A-2")], k3), "cover Mark once"),
         ("a row without a verdict", go([K("A-1")], k3), "gives no verdict"), ("two verdicts", go([K("A-1"), K("A-1"), K("A-2")], k3), "two verdicts"),
         ("a row of another packet", go([K("A-1"), K("A-2"), K("B-1")], k3), "not a row of this packet"), ("a change with no note", go([K("A-1", verdict="change", kind="fact"), K("A-2")], k3), "needs a note"),
         ("a change with no kind", go([K("A-1", verdict="change", note="x"), K("A-2")], k3), "needs a note and a kind"), ("boundary, nothing proposed", go([K("A-1", verdict="change", kind="boundary", note="x"), K("A-2")], k3), "belongs to a boundary"),
         ("a keep that proposes", go([K("A-1", proposed=both), K("A-2")], k3), "belongs to a boundary"), ("a bad span", go([B("A-1", ["1:1-1:4"]), K("A-2")], k3), "not in the form"),
         ("a verse Mark lacks", go([B("A-1", ["Mark.1.1-Mark.1.40"]), K("A-2")], k3), "Mark lacks"), ("no open-end ruling", go([K("A-1"), K("A-2")], k3, e=[]), "without a ruling"),
         ("an unreasoned ruling", go([K("A-1"), K("A-2")], k3, e=[dict(E[0], reason=" ")]), "unreasoned"), ("the writer's model", go([K("A-1"), K("A-2")], k3, m=WRITER), "the writer's"),
         ("no seam file", go([K("A-1"), K("A-2")], k3, drop="S01.json"), "S01.json is missing"), ("a bad seam", go([K("A-1"), K("A-2")], k3, s1={"packet": 1, "seams": ["1:4"]}), "not in the form"),
         ("the wrong packet number", go([K("A-1"), K("A-2")], k3, s1={"packet": 2, "seams": []}), "says packet"), ("other rows", go([K("A-1"), K("A-2")], k3, raw_=raw + b"\n"), "built from other rows")]
    TX = {"rp": {v: "\u2E00Καὶ ἦλθεν, κατ\u2019 ἰδίαν%s·" % ("" if v[1] != 4 else " πάλιν") for v in web}, "web": {v: "He came, again; and they don\u2019t go%s." % ("" if v[1] != 9 else " home") for v in web}}
    C = lambda ref, words, claim="the crowd comes back here": {"checked": [{"claim": claim, "ref": ref, "words": words}]}  # noqa: E731
    g = C("1:2", "καὶ ἦλθεν κατ\u1fbd ἰδίαν"); G2, G3 = K("A-2", **C("1:5", "they don't go")), [K("B-1", **C("1:8", "He came again"))]; ck = lambda **k: go([K("A-1", **k), G2], G3, tx=TX)  # noqa: E731
    T += [("checked words, signs and case aside", ck(**g), None), ("one Greek word is enough", ck(**C("1:3", "ἦλθεν")), None), ("one verse beside the row", ck(**C("1:5", "ἦλθεν")), None), ("no checked entry", ck(), "no 'checked'"), ("an empty list", ck(checked=[]), "no 'checked'"),
          ("words of another verse", ck(**C("1:2", "ἰδίαν πάλιν")), "does not stand in"), ("a wrong accent", ck(**C("1:2", "ἤλθεν")), "does not stand in"), ("words cut inside a word", ck(**C("1:2", "λθεν κατ")), "does not stand in"), ("no words", ck(**C("1:2", " ... ")), "quotes no words"), ("one English word", ck(**C("1:2", "came")), "quotes no words"),
          ("no claim", ck(**C("1:2", "ἦλθεν", "yes")), "does not say what"), ("a verse Mark lacks in checked", ck(**C("1:40", "ἦλθεν")), "is not a verse"), ("a ref in another form", ck(**C("Mark.1.2", "ἦλθεν")), "is not a verse"), ("every ref far from the row", ck(**C("1:7", "ἦλθεν")), "one verse beside it"),
          ("not asked for, not required", go([K("A-1"), K("A-2")], k3), None)]
    bad = [n for n, g, w in T if (w is None) != isinstance(g, dict) or (w and w not in str(g))]
    a = T[0][1]["own_seams"]
    if (a["agree"], a["marked"], a["row_seams"]) != (2, 2, 2): bad.append("own seams")
    print(json.dumps({"selftest": "FAIL" if bad else "PASS", "cases": len(T) + 1, "fails": bad})); return 1 if bad else 0


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out"); ap.add_argument("--reviewer-model"); ap.add_argument("--packets", default=str(HERE / "r1" / "packets")); ap.add_argument("--selftest", action="store_true"); ap.add_argument("--need-checked", action="store_true")
    a = ap.parse_args(); sys.stdout.reconfigure(encoding="utf-8")
    if a.selftest: return selftest()
    if not (a.out and a.reviewer_model): die("--out and --reviewer-model are required")
    sys.path.insert(0, str(HERE.parent / "tools")); import mark_lib
    k, out = Path(a.packets), Path(a.out); man = json.loads((k / "packets.json").read_text(encoding="utf-8")); names = ["%s%02d.json" % (c, p["n"]) for p in man["packets"] for c in "SR"]
    files = {n: (out / n).read_text(encoding="utf-8") for n in names if (out / n).is_file()}
    j = assemble((k.parent / "reviewed_rows.jsonl").read_bytes(), man, files, a.reviewer_model, sorted(mark_lib.load_witnesses()["web"]), mark_lib.load_witnesses() if a.need_checked else None)
    b = (json.dumps(j, ensure_ascii=False, indent=1) + "\n").encode("utf-8"); (out / "review.json").write_bytes(b)
    print(json.dumps({"review_sha256": hashlib.sha256(b).hexdigest(), **j["counts"], "own_seams": {q: j["own_seams"][q] for q in ("row_seams", "marked", "agree")}})); return 0


if __name__ == "__main__":
    sys.exit(main())
