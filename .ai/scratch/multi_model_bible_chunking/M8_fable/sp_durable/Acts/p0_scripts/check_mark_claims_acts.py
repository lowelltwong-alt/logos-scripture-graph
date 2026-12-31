"""Every paragraph-mark claim in landed rows, checked against pmarks_Acts.json (asked for by the M8 orchestrator on
2026-12-14, because four writer briefs carried a false model phrase, "RP pilcrow 5:1").
A claim is a verse number in a clause that holds "pilcrow" or "paragraph". Its witness is the last of RP / WEB named before
it in the clause (pilcrow alone means RP, paragraph alone means WEB); it is negative when the clause says no, none, nothing,
not, neither, nor, without, lacks or absent before it, until a word that turns it back (but, one at, the next, pilcrows at).
For a negative range (A-B, A to B, A through B) every verse inside is checked. MISMATCH = the file says otherwise; each is read by a person, because a
clause can name a verse for another reason. A verse inside "from A to B" or "none ... to B" is listed the same way.
usage: check_mark_claims.py ROWS.jsonl [...]  |  --selftest  |  --marks C:V C:V (the true marks of a range)"""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
B = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Acts")
P = json.loads((B / "pmarks_Acts.json").read_text(encoding="utf-8"))
n_ = lambda x: str(x).replace("Acts.", "").replace(".", ":")  # noqa: E731
SET = {"RP": {n_(x) for x in P["rp_paragraph_starts"]} | {n_(x) for x in P["rp_paragraph_midverse"]},
       "WEB": {n_(x) for x in P["web_paragraph_starts"]} | {n_(x) for x in P["web_paragraph_midverse"]}}
TOK = re.compile(r"(?P<nb>[Nn]either RP nor WEB|[Nn]either WEB nor RP|[Nn]either edition|[Nn]either witness)|(?P<un>unmarked|\bbare\b)|(?P<rp>\bRP\b|[Pp]ilcrows?)|(?P<web>\bWEB\b)|(?P<both>\b[Bb]oth\b)|(?P<neg>\b(?:[Nn]o|[Nn]one|[Nn]ot|[Nn]either|[Nn]or|[Ww]ithout|lacks?|absent|silent|nothing)\b)"
                 r"|(?P<colon>:\s)|(?P<but>\b(?:but|while|whereas|and (?:a |an |the )?(?=WEB|RP)|though|(?:has |and |, )?one (?=at|on|\w+ \d|\w+ \w+ \d|\w+ \w+ \w+ \d)|(?:the|its) next|and (?:pilcrows|paragraphs))\b|\bone (?=at|on))|(?P<v>(?<![\d.:])\d{1,2}:\d{1,3}(?!\d))")


def claims(t):
    for cl in re.split(r"(?<=[.;])\s+|\n", t):
        if not re.search(r"[Pp]ilcrow|[Pp]aragraph|\bmarks?\b|\bMarks\b|[Uu]nmarked", cl):
            continue
        wit = None if re.search(r"\bRP\b|\bWEB\b", cl) else ("RP" if re.search("pilcrow", cl, re.I) else "WEB")
        neg = seen = skip = False
        for m in TOK.finditer(cl):
            k = m.lastgroup
            if k in ("rp", "web"):
                neg = neg and not seen
                wit = k.upper()
            elif k == "nb":
                wit, neg, seen = "BOTH", True, False
            elif k == "un":
                pass
            elif k == "both":
                wit = "BOTH"
            elif k == "neg":
                neg, seen = True, False
            elif k in ("but", "colon"):
                neg = False
            else:
                seen = True
                a = tuple(map(int, m["v"].split(":")))
                tw = cl[:m.start()].rstrip().endswith("between")
                z = re.match(r"\s*(?:-|\u2013|to|through%s)\s*(?:(\d{1,2}):)?(\d{1,3})(?![\d:])" % ("|and" if tw else ""), cl[m.end():])
                if z and neg and wit:
                    b = (int(z[1] or a[0]), int(z[2]))
                    for w in ("RP", "WEB") if wit == "BOTH" else (wit,):
                        for x in SET[w]:
                            if a < tuple(map(int, x.split(":"))) < b or (not z[1] and tuple(map(int, x.split(":"))) == b):
                                yield w, x, True, False, "INSIDE A RANGE: " + cl.strip()
                if tw:
                    skip = True
                    continue
                if skip:
                    skip = False
                    continue
                for w in (("RP", "WEB") if wit == "BOTH" else (wit,)) if wit else ():
                    yield w, m["v"], neg, (m["v"] in SET[w]) != neg, cl.strip()


def walk(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, (list, dict)):
        for y in (x.values() if isinstance(x, dict) else x):
            yield from walk(y)


def main():
    if "--selftest" in sys.argv:
        g = lambda t: [(w, v, neg, ok) for w, v, neg, ok, _ in claims(t)]  # noqa: E731
        k = lambda x: tuple(map(int, x.split(":")))  # noqa: E731
        lone = sorted(SET["WEB"] - SET["RP"], key=k); A, A2 = lone[0], lone[1]          # WEB marks them, RP does not
        both = sorted(SET["WEB"] & SET["RP"], key=k); C = next(x for x in both if k(x)[1] > 2)
        c = k(C); lo, hi = "%d:%d" % (c[0], c[1] - 1), "%d:%d" % (c[0], c[1] + 1)
        assert "6:8" in SET["RP"]
        want = [("RP pilcrow %s, where he goes up." % A, [("RP", A, False, False)]), ("RP pilcrow 6:8, on Stephen.", [("RP", "6:8", False, True)]),
                ("WEB paragraph at %s but no RP pilcrow at %s." % (A, A), [("WEB", A, False, True), ("RP", A, True, True)]),
                ("No RP pilcrow stands at 6:8.", [("RP", "6:8", True, False)]),
                ("no RP pilcrow at the count %s or the prayer %s" % (A, A2), [("RP", A, True, True), ("RP", A2, True, True)]),
                ("RP pilcrow: none on the lot %s, one on Stephen 6:8" % A, [("RP", A, True, True), ("RP", "6:8", False, True)]),
                ("Marks, which do not decide: the RP pilcrow stands at 6:8", [("RP", "6:8", False, True)]),
                ("neither RP nor WEB has a mark between %s and %s" % (lo, hi), [("RP", C, True, False), ("WEB", C, True, False)])]
        bad = [(t, g(t)) for t, e in want if e is not None and sorted(g(t)) != sorted((w, v, q, (v in SET[w]) != q if ok is None else ok) for w, v, q, ok in e)]
        print("selftest", "FAIL" if bad else "PASS", bad); return bool(bad)
    if "--marks" in sys.argv:
        k = lambda x: tuple(map(int, x.split(":")))  # noqa: E731
        a, b = sys.argv[-2:]
        for w in SET:
            print(w, " ".join(sorted((x for x in SET[w] if k(a) <= k(x) <= k(b)), key=k)))
        return 0
    n, miss = 0, []
    for f in sys.argv[1:]:
        for r in map(json.loads, Path(f).read_text(encoding="utf-8").splitlines()):
            for s in walk(r):
                for w, v, neg, ok, cl in claims(s):
                    n += 1
                    if not ok:
                        miss.append("%s %s %s %s: %s" % (r["decision_id"], w, v, "said absent" if neg else "said present", cl[:230]))
    print(json.dumps({"claims": n, "agree": n - len(miss), "to_read": len(miss)}))
    for x in miss:
        print("-", x)
    return 0


if __name__ == "__main__":
    sys.exit(main())
