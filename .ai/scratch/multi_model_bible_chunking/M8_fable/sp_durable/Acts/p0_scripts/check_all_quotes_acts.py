"""Every quotation in EVERY field of landed rows, against the witness files. verify_landed_part_acts.py checks the two
reason fields only, so this covers the rest (device_notes, criteria lists and so on).
  greek    a «...» (or "...") string with Greek letters must stand, as written, in a verse of RP or SBLGNT; when a reference such as
           rp:Acts.6.8, or RP 6:8, stands directly before it, or directly after it in brackets, it must stand in that verse of that witness
  english  a curly-quoted string must stand in the WEB text (words compared, so apostrophes and stops do not matter); a
           web: reference next to it binds it in the same way
  bare     Greek letters outside quotation marks are counted
usage: check_all_quotes.py ROWS.jsonl [...]  |  --selftest"""
import json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
B = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Acts")
sys.path[:0] = [str(B / "tools")]
import acts_lib as R  # noqa: E402
_w = R.load_witnesses()
T = {k: {v: x for v, x in _w[k].items() if x.strip()} for k in ("web", "rp", "sbl")}
GK = re.compile("[\u0370-\u03ff\u1f00-\u1fff]")
en = lambda s: " " + " ".join(re.findall(r"[a-z0-9]+", R.norm_english(s).lower())) + " "  # noqa: E731
WE = {v: en(x) for v, x in T["web"].items()}
WALL = en(" ".join(T["web"][v] for v in sorted(T["web"])))
Q = re.compile('«([^«»]*)»|"([^"«»]*)"|\u201c([^\u201c\u201d]*)\u201d')
REF = r"(rp:Acts\.|sbl:Acts\.|web:Acts\.|\bRP |\bSBLGNT |\bWEB )(\d+)[.:](\d+)(?:-(?:Acts\.)?(?:(\d+)[.:])?(\d+))?"
ORDER = sorted(set(T["web"]) | set(T["rp"]))   # RP alone prints 24:7
PRE, POST = re.compile(REF + r"\)?\s*$"), re.compile(r"^\s*\(" + REF)


def verses(m):
    a = (int(m[2]), int(m[3]))
    b = (int(m[4] or m[2]), int(m[5])) if m[5] else a
    return {"r": "rp", "s": "sbl", "w": "web"}[m[1][0].lower()], [v for v in ORDER if a <= v <= b]


def check(t):
    """yields (kind, quote, verdict); verdict is ok, ABSENT or WRONG VERSE"""
    for m in Q.finditer(t):
        q = next(x for x in m.groups() if x is not None)
        greek, ref = bool(GK.search(q)), PRE.search(t[:m.start()]) or POST.search(t[m.end():])
        if not greek and (m[1] is not None or m[2] is not None):   # a «gloss» or a plain-quoted label is not a quotation
            continue
        if greek:
            at = {(w, v) for w in ("rp", "sbl") for v, x in T[w].items() if q in x}
        else:
            e = en(q)
            at = {("web", v) for v, x in WE.items() if e in x}
            if not at and e in WALL:
                at = {("web", None)}
        bound = verses(ref) if ref else None
        joined = bound and len(bound[1]) > 1 and (q in " ".join(T[bound[0]].get(v, "") for v in bound[1]) if greek else True)
        ok = bool(at) and (not bound or any((bound[0], v) in at for v in bound[1]) or ("web", None) in at or joined)
        yield ("greek" if greek else "english"), q, "ok" if ok or joined else ("WRONG VERSE %s" % (ref[0].strip(),) if at else "ABSENT"), bool(bound)


def walk(x, k=""):
    if isinstance(x, str):
        yield k, x
    elif isinstance(x, (list, dict)):
        for a, y in (x.items() if isinstance(x, dict) else ((k, z) for z in x)):
            yield from walk(y, a if not k else k)


def main():
    if "--selftest" in sys.argv:
        g, h = (" ".join(T["rp"][v].split()[:4]) for v in ((6, 8), (24, 7)))
        e = " ".join(T["web"][(6, 8)].split()[:4])
        cases = [("rp:Acts.6.8 «%s»" % g, "ok"), ("«%s» (rp:Acts.6.8)" % g, "ok"), ("RP 6:8 «%s»" % g, "ok"), ("rp:Acts.6.9 «%s»" % g, "WRONG"),
                 ("rp:Acts.6.8 «%sξξ»" % g, "ABSENT"), ("rp:Acts.24.7 «%s»" % h, "ok"), ("web:Acts.6.8 \u201c%s\u201d" % e, "ok"),
                 ("\u201c%s\u201d (web:Acts.5.1)" % e, "WRONG"), ("\u201c%s purple\u201d" % e, "ABSENT"), ("the RP «%s» reads so" % g, "ok"),
                 ('He says "the words «%s» (rp:Acts.6.8) open it" there' % g, "ok"), ('He says "the words «%sξξ» open it" there' % g, "ABSENT")]
        bad = [(c, list(check(c))) for c, e in cases if [x[2].split()[0] for x in check(c)] != [e]]
        print("selftest", "FAIL" if bad else "PASS", bad); return bool(bad)
    tot, bad = {}, []
    for f in sys.argv[1:]:
        c = tot.setdefault(Path(f).stem[-3:], {"greek": 0, "english": 0, "bound_to_a_verse": 0, "greek_outside_quotes": 0, "bad": 0})
        for r in map(json.loads, Path(f).read_text(encoding="utf-8").splitlines()):
            for k, t in walk(r):
                c["greek_outside_quotes"] += len(GK.findall(Q.sub("", t)))
                for kind, q, v, b in check(t):
                    c[kind] += 1; c["bound_to_a_verse"] += b
                    if v != "ok":
                        c["bad"] += 1; bad.append("%s %s %s: %s" % (r["decision_id"], k, v, q[:70]))
    print(json.dumps(tot, indent=0)); print("\n".join(bad[:40]) or "every quotation found")
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
