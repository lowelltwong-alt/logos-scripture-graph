"""Text files for the readers' own division, cut so that no end of a file shows a break of ours (the parent's order of 2026-12-21).
Three sittings, four files each, cut by equal size. Every start and end lies NEAR verses or more from any break in the rows; 1:1 and 28:31 are the
book's own ends. Neighbouring files overlap by OVER verses or more. A sitting's text runs past the rows it judges on both sides.
Both Greek texts stand in small letters throughout; the WEB's opening mark is left
out where it only repeats, at a new paragraph, the mark of a speech still running; check_small_letters.py proves that nothing else changed. The files and texts.json say nothing about rows. Create-only. usage: mk_blind_texts.py SP ROWS.jsonl OUTDIR"""
import hashlib, json, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
sp, rowsf, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]); sys.path.insert(0, str(sp / "Acts/tools")); import acts_lib  # noqa: E402
NEAR, OVER, FILES = 3, 10, 4
NEED = {1: ((1, 1), (10, 16)), 2: ((10, 1), (20, 12)), 3: ((20, 1), (28, 31))}   # what each sitting judges, its join packet included
W = acts_lib.load_witnesses(); V = sorted(set(W["web"]) | set(W["rp"]) | set(W["sbl"])); ix = {v: i for i, v in enumerate(V)}; END = len(V) - 1
NOTE = {((19, 41), "sbl"): "(this edition prints these words at the end of the verse before)"}
cv = lambda s: tuple(int(x) for x in s.split(".")[1:]); rows = [json.loads(l) for l in rowsf.read_text(encoding="utf-8").split("\n") if l]  # noqa: E731
B = sorted({ix[cv(r["span"].split("-")[0])] for r in rows} | {END + 1})      # a break stands before index b
def far(i): return min(abs(i - b) for b in B)                                 # how far the edge before index i lies from our nearest break, in verses
UNCLOSED = {(10, 6)}                                                            # here the WEB leaves out the mark that closes the angel's words; without this 10:13 would look like a repeat


def once(web):
    """The WEB with each opening mark that only repeats, at a new paragraph, the mark of a speech still running left out. A quote inside a quote keeps its own marks."""
    out, stack, gone = {}, [], []
    for v in sorted(web):
        t, r = " ".join(web[v].split()), []
        for i, c in enumerate(t):
            if c == "“" and stack and stack[-1] == "“": gone.append("%d:%d" % v); continue
            if c in "“‘": stack.append(c)
            elif c == "”" and "“" in stack:
                while stack.pop() != "“": pass
            elif c == "’" and stack and stack[-1] == "‘" and i and not t[i - 1].isalpha(): stack.pop()
            r.append(c)
        out[v] = "".join(r)
        if v in UNCLOSED: stack.clear()
    return out, gone


W["web"], GONE = once(W["web"]); print("repeated opening marks left out:", len(GONE), " ".join(GONE))
small = lambda k, s: s if k == "web" else s.lower()   # noqa: E731   SBLGNT's capitals follow a printed division (most open its paragraphs), so both Greek texts stand in small letters
def verse(i):
    t = ["## %d:%d" % V[i]]
    for k, n in (("rp", "RP"), ("sbl", "SBL"), ("web", "WEB")): t.append("%s: %s" % (n, small(k, " ".join(W[k][V[i]].split())) if V[i] in W[k] else NOTE.get((V[i], k), "(this edition does not print the verse)")))
    return "\n".join(t) + "\n"
size = [len(verse(i).encode("utf-8")) for i in range(len(V))]
def pick(cands, want):                                                        # a legal edge nearest to the wanted index, the farthest from our breaks among the near ones
    ok = [i for i in cands if far(i) >= NEAR]
    if not ok: raise SystemExit("REFUSED: no legal edge near %d:%d" % V[min(want, END)])
    return min(ok, key=lambda i: (abs(i - want) - 2 * min(far(i), 5), i))
out.mkdir(parents=True, exist_ok=True); L = []; n = 0
for s, (a, b) in NEED.items():
    lo = 0 if s == 1 else pick(range(ix[a] - 30, ix[a] - 9), ix[a] - 14); hi = END + 1 if s == 3 else pick(range(ix[b] + 10, ix[b] + 31), ix[b] + 14)
    total, starts, stops, acc, k = sum(size[lo:hi]), [lo], [], 0, 1
    for i in range(lo, hi):
        acc += size[i]
        if k < FILES and acc >= total * k / FILES:
            e = pick(range(i - 12, i + 13), i); stops.append(e); starts.append(pick(range(e - 26, e - OVER + 1), e - OVER - 2)); k += 1
    stops.append(hi)
    for x, y in zip(starts, stops):
        n += 1; name = "T%02d.md" % n; rng = "%d:%d-%d:%d" % (*V[x], *V[y - 1])
        t = "# Text %02d: Acts %s\n\nRP = Robinson-Pierpont; SBL = SBLGNT; WEB = World English Bible. This file was cut by size: it may begin or end in the middle of a unit. Both Greek texts are set in small letters throughout, and the WEB has an opening quotation mark only where a speech opens; neither says anything about the units.\n\n" % (n, rng) + "\n".join(verse(i) for i in range(x, y))
        d = t.encode("utf-8"); assert b"\r" not in d
        with open(out / name, "xb") as f: f.write(d)
        L.append({"n": n, "sitting": s, "file": name, "range": rng, "bytes": len(d), "sha256": hashlib.sha256(d).hexdigest()}); print(s, name, rng, "%d KB" % (len(d) / 1024), "| start is", "the book's" if x == 0 else "%d from a break" % far(x), "| end is", "the book's" if y > END else "%d from a break" % far(y))
with open(out / "texts.json", "xb") as f: f.write((json.dumps({"schema": "acts_blind_texts.v1", "texts": L}, indent=1) + "\n").encode("utf-8"))
