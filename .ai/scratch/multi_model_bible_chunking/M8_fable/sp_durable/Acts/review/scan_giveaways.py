"""What could a blind reader learn about our breaks before its own division is closed? Checks every text it is given or told to open up to then:
the filled brief, the launch message, the sitting's text files, the named lines of the method, the continuation contract, the ledger lines the
brief names, and what the word lookup prints as its rules. Refuses (exit 1) on:
  A "(context)" or a word for it; B a count of rows, units or packets' ranges; C a real place in Acts other than the bare range of a text file;
  D a text file that begins or ends within NEAR verses of an edge of our rows (the book's own first and last verse excepted);
  F a capital letter in either Greek text, in a text file; and, inside a running speech, an opening quotation mark repeated at the head of a verse;
  E a verse number, heading or mark inside a text file that is not one of its verse heads or an edition's own words.
Also proves the lists the reader is told never to open are named so in the brief.
usage: scan_giveaways.py ROWS.jsonl [--save DIR] LANE [LANE ...]      (--save keeps each filled brief there, for shown_breaks_any_book.py)
       scan_giveaways.py --selftest"""
import json, os, re, subprocess, sys, unicodedata
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); H = Path(__file__).resolve().parent; BK = H.parent; SP = BK.parent; NEAR = 3
REF = re.compile(r"(?<![\d:.])(\d{1,3})[:.](\d{1,3})(?:[-–/](?:(\d{1,3})[:.])?(\d{1,3}))?(?![\d:])")
COUNT = re.compile(r"(?i)\b(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|dozens?|hundreds?)\s+(?:candidate\s+)?(?:rows|units|passages|chunks|seams|breaks)\b")
# Hits read by eye on 2026-12-21 and found to say nothing about Acts' rows. Each is matched by its own words, so any other hit still refuses.
KNOWN = {"When a seam moves between two rows": "the brief's rule for a change that touches two rows; no number of ours", "or two rows should": "the same sentence",
         "eight translation breaks, six seams": "the method's own example from another book", "no OW-48 rows": "a ledger number followed by a word",
         "93 rows of this book show it": "rows of the word list, not of ours", "45 rows have them": "rows of the word list, not of ours", "shortly after 18:23Z": "a clock time", "at about 14:16Z": "a clock time"}
MARK = re.compile(r"(?i)\(context\)|marked context|outside this packet|verses of context")


def places(t, chapters=28): return [(m[0], t[max(0, m.start() - 45):m.end() + 35].replace("\n", " ")) for m in REF.finditer(t) if 1 <= int(m[1]) <= chapters and 1 <= int(m[2]) <= 60]


def prose(t, allowed):
    """Faults in a text that is no text file. allowed: the bare ranges it may name."""
    bare = t
    for r in sorted(allowed, key=len, reverse=True): bare = re.sub(r"(?<![\d:])" + re.escape(r) + r"(?![\d:])", "#", bare)
    return {"context_marks": MARK.findall(t), "counts": [t[max(0, m.start() - 40):m.end() + 40].replace("\n", " ") for m in COUNT.finditer(t)], "places": places(bare)}


def capital(s): return any(c != c.lower() and unicodedata.name(c, "").startswith("GREEK") for c in s)


def textfile(t, want, edges, first, last):
    """Faults in a text file: its verse heads, its two ends, and everything that is not an edition's line."""
    heads = [tuple(map(int, m)) for m in re.findall(r"(?m)^## (\d+):(\d+)$", t)]; bad = []; a, b = heads[0], heads[-1]
    if "%d:%d-%d:%d" % (*a, *b) != want: bad.append("the file's range is not its name's: %s" % want)
    for v, side in ((a, "begins"), (b, "ends")):
        near = [e for e in edges if e[side == "ends"] == v]
        if near and v not in (first, last): bad.append("it %s at an edge of our rows, %d:%d" % (side, *v))
    other = [l for l in t.split("\n") if l and not re.match(r"## \d+:\d+$|(?:RP|SBL|WEB): ", l)]
    if len(other) != 2 or not re.fullmatch(r"# Text \d\d: Acts " + re.escape(want), other[0]): bad.append("lines that are no verse: %r" % other[:4])
    for l in t.split("\n"):
        if re.match(r"(?:RP|SBL|WEB): ", l) and (re.search(r"\d", l) or MARK.search(l) or "¶" in l): bad.append("a number or mark inside a verse: %s" % l[:80])
    if MARK.search(t): bad.append("a context mark")
    op = False
    for l in t.split("\n"):
        if not l.startswith("WEB: "): continue
        if op and l.startswith("WEB: “"): bad.append("an opening mark repeated inside a speech: %s" % l[:50])
        for c in l: op = True if c == "“" else False if c == "”" else op
    big = [l[:60] for l in t.split("\n") if re.match(r"(?:RP|SBL): ", l) and capital(l)]
    if big: bad.append("%d Greek lines with a capital letter, first: %s" % (len(big), big[0]))
    return bad, heads


def far(v, V, edges, first, last, which):
    i = V.index(v); return min(abs(i - V.index(e[which])) for e in edges if e[which] in V and e[which] not in (first, last)) if v not in (first, last) else None


def selftest():
    n = 0; E = [((1, 1), (1, 5)), ((1, 6), (1, 9)), ((1, 10), (1, 20))]; T = lambda a, b, extra="": "# Text 01: Acts 1:%d-1:%d\n\nRP = x; no more.\n\n" % (a, b) + "\n".join("## 1:%d\nRP: λόγος\nWEB: word%s\n" % (i, extra) for i in range(a, b + 1))  # noqa: E731
    for what, ok in (("a clean file", textfile(T(1, 7), "1:1-1:7", E, (1, 1), (1, 20))[0] == []), ("a file that ends at an edge", "ends at an edge" in str(textfile(T(1, 9), "1:1-1:9", E, (1, 1), (1, 20))[0])),
                     ("a file that begins at an edge", "begins at an edge" in str(textfile(T(6, 12), "1:6-1:12", E, (1, 1), (1, 20))[0])), ("a context mark", "context" in str(textfile(T(1, 7).replace("## 1:7", "## 1:7 (context)"), "1:1-1:7", E, (1, 1), (1, 20))[0])),
                     ("a Greek capital", "capital letter" in str(textfile(T(1, 7).replace("RP: λόγος", "RP: Ὁ λόγος", 1), "1:1-1:7", E, (1, 1), (1, 20))[0])), ("a Greek capital with a sign before it", capital("⸀Τότε")), ("a repeated mark", "repeated inside" in str(textfile(T(1, 7).replace("WEB: word", "WEB: “word"), "1:1-1:7", E, (1, 1), (1, 20))[0])), ("a Greek capital with iota", capital("εἰς ᾍδου")), ("small letters", not capital("ὁ λόγος Peter")),
                     ("a number in a verse", "number or mark" in str(textfile(T(1, 7, " 12"), "1:1-1:7", E, (1, 1), (1, 20))[0])), ("a bare range is allowed", prose("Acts 1:1-1:7.", ["1:1-1:7"])["places"] == []), ("any other place is not", len(prose("see 7:34/7:35", ["1:1-1:7"])["places"]) == 1),
                     ("chapter 99 is allowed", prose("99:4/99:5", [])["places"] == []), ("a count", len(prose("there are 53 rows", [])["counts"]) == 1), ("a count in words", len(prose("Two of its rows; four rows", [])["counts"]) == 1), ("no count", prose("the rows of one packet", [])["counts"] == [])):
        print("PASS" if ok else "FAIL", what); n += not ok
    return n


def main():
    rows = [json.loads(l) for l in Path(sys.argv[1]).read_text(encoding="utf-8").split("\n") if l]; cv = lambda s: tuple(int(x) for x in s.split(".")[1:]); edges = [tuple(cv(x) for x in r["span"].split("-")) for r in rows]; first, last = edges[0][0], edges[-1][1]  # noqa: E731
    sys.path.insert(0, str(H)); TX = json.loads((H / "r1/texts/texts.json").read_text(encoding="utf-8"))["texts"]; rep = {}; bad = 0; allv = set()
    for t in TX: allv |= set(textfile((H / "r1/texts" / t["file"]).read_text(encoding="utf-8"), t["range"], edges, first, last)[1])
    V = sorted(allv)
    lanes = sys.argv[2:]; save = Path(lanes[1]) if lanes[0] == "--save" else None; lanes = lanes[2:] if save else lanes
    for lane in lanes:
        mine = [t for t in TX if t["sitting"] == int(lane[1])]; o = rep[lane] = {"text_files": {}}; import build_reader_launch as b
        # The builder's own main(), stopped where the brief is filled in: the same code that a launch runs, and nothing is written.
        src = Path(b.__file__).read_text(encoding="utf-8"); ns = dict(b.__dict__); body = []; ns.update(BODY=body, MSG=[]); cut = "    if a.dry_run: print("
        code = src[src.index("def main():"):src.index('if __name__ == "__main__":')]
        if code.count(cut) != 1: sys.exit("REFUSED: the builder has changed; mend this scan first")
        code = code.replace(cut, "    BODY.append(body); MSG.append(w.MESSAGE.format(authority=lmc.authority_paragraph(\"Acts\", w.M8, role=\"reader\", model=model), brief=\"BRIEF\", sha=\"0\" * 64, work=WORK, efficiency=eff, out=str(out))); return 0\n" + cut)
        argv, sys.argv = sys.argv, ["x", "--lane", lane]; exec(compile(code, "builder", "exec"), ns); ns["main"](); sys.argv = argv
        brief, msg = body[0], ns["MSG"][0]; allow = [t["range"] for t in mine] + ["%s-%s" % (mine[0]["range"].split("-")[0], mine[-1]["range"].split("-")[1])]
        if save: save.mkdir(parents=True, exist_ok=True); (save / ("brief_%s.md" % lane)).write_text(brief + "\n\n" + msg, encoding="utf-8", newline="\n")
        for t in mine:
            f = (H / "r1/texts" / t["file"]).read_text(encoding="utf-8"); x, heads = textfile(f, t["range"], edges, first, last); d = [far(heads[0], V, edges, first, last, 0), far(heads[-1], V, edges, first, last, 1)]
            if any(q is not None and q < NEAR for q in d): x.append("an end within %d verses of our edge" % NEAR)
            o["text_files"][t["file"]] = {"range": t["range"], "verses_from_our_nearest_edge": ["the book's own" if q is None else q for q in d], "faults": x}; bad += len(x)
        ml = re.search(r"CHUNKING_METHOD\.v9\.md`, lines (\d+)-(\d+)", brief); m = "\n".join((SP.parent / "BIBLE_CHUNKING_METHOD.v9.md").read_text(encoding="utf-8").split("\n")[int(ml[1]) - 1:int(ml[2])])
        ll = re.search(r"LEDGER\.v1\.md`: READ lines (\d+)-(\d+) and (\d+)-(\d+)", brief); L = (SP.parent / "ERROR_PATTERN_LEDGER.v1.md").read_text(encoding="utf-8").split("\n"); led = "\n".join(L[int(ll[1]) - 1:int(ll[2])] + L[int(ll[3]) - 1:int(ll[4])])
        rules = subprocess.run([sys.executable, "-B", str(H / "word_lookup.py"), str(b.WORDS), "rules"], capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, PYTHONUTF8="1"))
        if rules.returncode: sys.exit("REFUSED: the lookup's rules do not print: " + rules.stderr[-200:])
        for what, t in (("brief", brief), ("launch message", msg), ("method lines", m), ("ledger lines", led), ("continuation contract", (SP / "campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md").read_text(encoding="utf-8")), ("lookup rules", rules.stdout)):
            f = prose(t, allow if what == "brief" else []); ok = lambda s: next((k for k in KNOWN if k in " ".join(s.split())), None); kn = sorted({ok(x if isinstance(x, str) else x[1]) for v in f.values() for x in v} - {None})  # noqa: E731
            f = {k: [x for x in v if not ok(x if isinstance(x, str) else x[1])] for k, v in f.items()}; o[what] = {"characters": len(t), **{k: v for k, v in f.items() if v}, **({"hits_read_and_harmless": {k: KNOWN[k] for k in kn}} if kn else {})}; bad += sum(map(len, f.values()))
        for key, say in (("small_letters_and_marks_said", "Both Greek texts are set in small letters throughout, and the WEB has an opening quotation mark only where a speech opens; neither says anything about the units."), ("lookup_closed_until_then", "Until then look no word up and open no edition of Acts but your text files.")): o[key] = say in " ".join(brief.split()); bad += not o[key]
        never = [l for l in brief.split("\n") if re.search(r"(?:packets|texts)\.json`:|reviewed_rows\.jsonl`:", l)]; o["lists_named_as_never_open"] = "%d of %d" % (sum("never open it" in l for l in never), len(never)); bad += sum("never open it" not in l for l in never)
    print(json.dumps({"schema": "acts_giveaway_scan.v1", "verdict": "GREEN" if not bad else "RED", "faults": bad, "lanes": rep}, ensure_ascii=False, indent=1)); return 1 if bad else 0


if __name__ == "__main__": sys.exit(selftest() if "--selftest" in sys.argv else main())
