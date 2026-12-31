"""Close a reader's own division (step 2) before it opens any row. The reader runs it once, after its last D file.
Reads OUT/Dnn.json for the sitting's text files (review/r1/texts), checks their form, and writes one S file for each packet of the sitting,
the form that assemble_review.v2.py reads. Prints no place and nothing about the rows.
Where two text files overlap, a place counts from the file in which it stands farther from that file's own start and end; every place where two
files differ is kept in division_notes.json. A seam at a verse that the World English Bible does not print is moved to its neighbours there.
usage: close_division.py --sitting 1|2|3 --out OUT      --check DIR: write into DIR instead and touch nothing in OUT (for the landing)"""
import argparse, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
H = Path(__file__).resolve().parent; PACKS = {1: (1, 4, 91), 2: (5, 8, 92), 3: (9, 12, None)}
SEAM = re.compile(r"(\d{1,2}):(\d{1,3})/(\d{1,2}):(\d{1,3})")


def die(m): sys.exit("close_division: REFUSED: " + m)
num = lambda s: tuple(int(x) for x in s.split(":"))  # noqa: E731
name = lambda a, b: "%d:%d/%d:%d" % (*a, *b)  # noqa: E731


def close(sitting, docs, texts, verses, web, packs):
    """docs: {n: parsed D file}; verses: {n: the file's verses, in order}; packs: [(packet, first, last)]. Returns ({packet: S}, notes)."""
    W = set(web); said = {}; notes = []; book = (web[0], web[-1])
    for n in texts:
        d = docs[n]; f = "D%02d.json" % n; V = verses[n]; ix = {v: i for i, v in enumerate(V)}
        if not isinstance(d, dict) or d.get("file") != "T%02d" % n: die("%s must open with \"file\": \"T%02d\"" % (f, n))
        for k in ("seams", "unsure"):
            if not isinstance(d.get(k), list): die("%s: no %s list (it may be empty)" % (f, k))
            for x in d[k]:
                m = SEAM.fullmatch(str(x).strip())
                if not m: die("%s: %r is not in the form 99:4/99:5" % (f, x))
                a, b = (int(m[1]), int(m[2])), (int(m[3]), int(m[4]))
                if a not in ix or b not in ix or ix[b] != ix[a] + 1: die("%s: %s are not two verses in a row in that file" % (f, x))
        for k in ("unsure", "seams"):                                              # a place in both lists counts as a seam
            for x in d[k]:
                m = SEAM.fullmatch(str(x).strip()); a, b = (int(m[1]), int(m[2])), (int(m[3]), int(m[4])); p = (a, b)
                if a not in W: a = max(v for v in web if v < a)
                if b not in W: b = min(v for v in web if v > b)
                if (a, b) != p: notes.append({"file": "T%02d" % n, "marked": name(*p), "counted_as": name(a, b), "why": "the World English Bible prints no such verse"})
                if said.setdefault((n, b), k) != "seams": said[n, b] = k
    S, own = {}, {}; wx = {v: i for i, v in enumerate(web)}
    for b in web[1:]:
        a = web[wx[b] - 1]; best = []
        for n in texts:
            V = verses[n]
            if a in V and b in V:
                left = 10 ** 6 if V[0] == book[0] else V.index(b); right = 10 ** 6 if V[-1] == book[1] else len(V) - 1 - V.index(a); best.append((min(left, right), -n, said.get((n, b), "")))
        if not best: continue
        best.sort(reverse=True); own[b] = best[0][2]
        if len({x[2] for x in best}) > 1: notes.append({"place": name(a, b), "said": {"T%02d" % -x[1]: x[2] or "nothing" for x in best}, "counted_from": "T%02d" % -best[0][1]})
    for p, lo, hi in packs:
        end = web[wx[hi] + 1] if hi != web[-1] else None; box = [b for b in web if lo <= b <= hi and b != web[0]] + ([end] if end else [])
        miss = [b for b in box if b not in own]
        if miss: die("the text files do not hold every place of packet %02d" % p)
        S[p] = {"packet": p, "from": ["T%02d" % n for n in texts], **{k: [name(web[wx[b] - 1], b) for b in box if own[b] == k] for k in ("seams", "unsure")}}
    return S, notes


def load(sitting):
    T = [t for t in json.loads((H / "r1/texts/texts.json").read_text(encoding="utf-8"))["texts"] if t["sitting"] == sitting]; verses = {}
    for t in T: verses[t["n"]] = [num(m) for m in re.findall(r"(?m)^## (\d+:\d+)$", (H / "r1/texts" / t["file"]).read_text(encoding="utf-8"))]
    sys.path.insert(0, str(H.parent / "tools")); import acts_lib; web = sorted(acts_lib.load_witnesses()["web"]); lo, hi, jn = PACKS[sitting]; P = []
    for d, want in (("packets", range(lo, hi + 1)), ("joins/packets", [jn])):
        for p in json.loads((H / "r1" / d / "packets.json").read_text(encoding="utf-8"))["packets"]:
            if p["n"] in want: P.append((p["n"], *(num(x.replace(".", ":")) for x in p["range"].split("-"))))
    return [t["n"] for t in T], verses, web, P


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--sitting", type=int, choices=(1, 2, 3), required=True); ap.add_argument("--out", required=True); ap.add_argument("--check")
    a = ap.parse_args(); out = Path(a.out); to = Path(a.check) if a.check else out; texts, verses, web, P = load(a.sitting); docs = {}
    if not a.check and any((out / ("R%02d.json" % p[0])).exists() for p in P): die("an R file is already written; the division was to be closed before the rows were opened")
    for n in texts:
        f = out / ("D%02d.json" % n)
        try: docs[n] = json.loads(f.read_text(encoding="utf-8"))
        except FileNotFoundError: die("%s is missing" % f.name)
        except ValueError as e: die("%s is not JSON: %s" % (f.name, e))
    S, notes = close(a.sitting, docs, texts, verses, web, P)
    for p, d in S.items(): (to / ("S%02d.json" % p)).write_bytes((json.dumps(d, indent=1) + "\n").encode("utf-8"))
    (to / "division_notes.json").write_bytes((json.dumps({"schema": "acts_division_notes.v1", "sitting": a.sitting, "notes": notes}, indent=1) + "\n").encode("utf-8"))
    print("READY. Your division is closed: %d text files read, %d places settled between overlapping files. Do not change a D or S file from here on. You may now go on to step 3." % (len(texts), sum("place" in x for x in notes)))


def selftest():
    web = [(1, i) for i in range(1, 21)]; V = {1: web[:12], 2: web[4:]}; packs = [(1, (1, 1), (1, 8)), (2, (1, 9), (1, 20))]; bad = 0
    def go(d1, d2, vv=V, w=web, pk=packs):
        try: return close(1, {1: d1, 2: d2}, [1, 2], vv, w, pk)
        except SystemExit as e: return str(e)
    D = lambda n, s=(), u=(): {"file": "T%02d" % n, "seams": list(s), "unsure": list(u)}  # noqa: E731
    S, N = go(D(1, ["1:3/1:4", "1:8/1:9", "1:11/1:12"], ["1:6/1:7"]), D(2, ["1:8/1:9", "1:6/1:7", "1:15/1:16"], ["1:8/1:9"]))
    hole = [v for v in web if v != (1, 14)]; S2, N2 = go(D(1), D(2, ["1:13/1:14"], ["1:14/1:15"]), w=hole)
    for what, ok in (("a place in one file only", S[1]["seams"][0] == "1:3/1:4" and "1:15/1:16" in S[2]["seams"]), ("a packet's end goes to both packets", "1:8/1:9" in S[1]["seams"] and "1:8/1:9" in S[2]["seams"]),
                     ("the file farther from its end decides", S[1]["unsure"] == ["1:6/1:7"] and "1:11/1:12" not in S[2]["seams"]), ("differences are kept", len(N) == 2), ("a seam beats unsure in one file", "1:8/1:9" not in S[1]["unsure"]),
                     ("a verse the WEB lacks", S2[2]["seams"] == ["1:13/1:15"] and S2[2]["unsure"] == [] and len(N2) == 2), ("a wrong form", "not in the form" in go(D(1, ["1:3-1:4"]), D(2))), ("not in a row", "in a row" in go(D(1, ["1:3/1:5"]), D(2))),
                     ("not in that file", "in a row" in go(D(1, ["1:14/1:15"]), D(2))), ("no list", "no unsure list" in go({"file": "T01", "seams": []}, D(2))), ("the wrong file name", "must open" in go(D(2), D(2)))):
        print("PASS" if ok else "FAIL", what); bad += not ok
    return bad


if __name__ == "__main__": sys.exit(selftest() if "--selftest" in sys.argv else main())
