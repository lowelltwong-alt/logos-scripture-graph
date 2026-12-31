"""Proof that the readers' text files differ from the editions in nothing but the case of Greek letters, and the counts of capitals for the later comparison.
Every Greek verse of every text file is compared letter by letter with Acts_rp.txt and Acts_sbl.txt, which this script reads itself. The English is compared with what
tools/acts_lib.py loads, the loader that mk_blind_texts.py uses too. The one change allowed there is an opening quotation mark left out at the places in REPEATS, which were
read one by one, not computed: inside a running speech the WEB repeats the mark at each new paragraph. A letter may differ only where the edition has a capital and the file has the same letter, with the same accents and breathings, small.
usage: check_small_letters.py REVIEW_DIR ACTS_DIR [--capitals OUT.json]      --selftest"""
import collections, json, re, sys, unicodedata
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); nfd = lambda c: unicodedata.normalize("NFD", c)  # noqa: E731
REPEATS = """1:21 2:22 2:29 2:36 3:17 3:19 4:27 7:9 7:17 7:26 7:30 7:35 7:44 7:51 13:26 13:34 15:18 20:25 22:6 22:9 22:12 22:17 22:21 23:27 26:4 26:9 26:12 26:15 26:15 26:19 28:28""".split()
sq = lambda s: " ".join(s.split())  # noqa: E731


big = lambda c: c != c.lower()  # noqa: E731   not isupper(): that is false for a capital with iota beside it, such as ᾍ


def same_but_case(ed, got):
    """(None, letters made small) or (what differs, 0)"""
    if len(ed) != len(got): return "length %d against %d" % (len(ed), len(got)), 0
    n = 0
    for i, (a, b) in enumerate(zip(ed, got)):
        if a == b:
            if big(a) and unicodedata.name(a, "").startswith("GREEK"): return "a capital left: %s" % ed[max(0, i - 8):i + 8], 0
            continue
        x, y = nfd(a), nfd(b)
        if not (big(a) and not big(b) and x[1:] == y[1:] and x[0].lower() == y[0]): return "%r became %r" % (a, b), 0
        n += 1
    return None, n


def selftest():
    T = [("small", same_but_case("Ὁ δὲ Παῦλος, ⸀Τότε", "ὁ δὲ παῦλος, ⸀τότε") == (None, 3)), ("a lost accent", same_but_case("Ὁ δὲ", "ο δὲ")[0]), ("another word", same_but_case("Τότε", "τότι")[0]), ("a capital left", same_but_case("Ὁ Παῦλος", "ὁ Παῦλος")[0]), ("a lost comma", same_but_case("δέ,", "δέ")[0]), ("a small letter changed", same_but_case("δὲ", "δέ")[0]), ("a capital with iota", same_but_case("ᾍδην", "ᾅδην") == (None, 1)), ("a capital with iota left", same_but_case("ᾍδην Ὁ", "ᾍδην ὁ")[0]), ("a mark at the head", english((1, 21), "“Of the") == "Of the"), ("both marks of 26:15", english((26, 15), "“I said, ‘Who?’ “He said") == "I said, ‘Who?’ He said"), ("no other mark", english((2, 34), "“Sit") == "“Sit"), ("final sigma kept", same_but_case("Σὺς", "σὺς") == (None, 1))]
    for k, v in T: print("PASS" if v else "FAIL", k)
    return sum(not v for _, v in T)


def english(v, ed):
    """The WEB verse as the files should have it: the mark at its head goes, once for each time REPEATS names it; at 26:15 the mark inside the verse goes too."""
    for i in range(REPEATS.count("%d:%d" % v)):
        if i == 0:
            if not ed.startswith("“"): return "?"
            ed = ed[1:]
        else: ed = ed.replace(" “", " ", 1)
    return ed


def opens_with_capital(s):
    c = next((c for c in s if unicodedata.category(c)[0] == "L"), ""); return bool(c) and big(c)


def main():
    R, A = Path(sys.argv[1]), Path(sys.argv[2]); E = {}
    for k, f in (("RP", "Acts_rp.txt"), ("SBL", "Acts_sbl.txt")):
        E[k] = {tuple(map(int, l.split("\t", 1)[0].split(".")[1:])): sq(l.split("\t", 1)[1]) for l in (A / f).read_text(encoding="utf-8").splitlines() if "\t" in l}
    sys.path.insert(0, str(A / "tools")); import acts_lib; E["WEB"] = {v: sq(s) for v, s in acts_lib.load_witnesses()["web"].items()}
    cutm = 0; bad, made, lines, seen = [], collections.Counter(), collections.Counter(), collections.defaultdict(set)
    for t in json.loads((R / "r1/texts/texts.json").read_text(encoding="utf-8"))["texts"]:
        v = None
        for l in (R / "r1/texts" / t["file"]).read_text(encoding="utf-8").split("\n"):
            m = re.fullmatch(r"## (\d+):(\d+)", l)
            if m: v = (int(m[1]), int(m[2])); continue
            m = re.match(r"(RP|SBL|WEB): (.*)", l)
            if not m or v is None: continue
            k, got = m[1], m[2]; lines[k] += 1; seen[k].add(v)
            if v not in E[k]:
                if not (got.startswith("(") and got.endswith(")")): bad.append((t["file"], k, v, "a verse the edition lacks"))
                continue
            if k == "WEB": why, n = (None if got == english(v, E[k][v]) else "the English differs"), 0; cutm += len(E[k][v]) - len(got)
            else: why, n = same_but_case(E[k][v], got)
            made[k] += n
            if why: bad.append((t["file"], k, "%d:%d" % v, why))
    miss = {k: ["%d:%d" % v for v in sorted(set(E[k]) - seen[k])] for k in E}
    print(json.dumps({"verdict": "GREEN" if not bad and not any(miss.values()) else "RED", "lines": lines, "capitals_made_small": made, "repeated_marks": len(REPEATS), "marks_left_out_overlaps_counted_twice": cutm, "verses_in_no_text_file": miss, "faults": bad[:10]}, ensure_ascii=False))
    if "--capitals" in sys.argv:
        S = [json.loads(l)["span"].split("-")[0] for l in (R / "r1/reviewed_rows.jsonl").read_text(encoding="utf-8").split("\n") if l]; ours = {tuple(map(int, s.split(".")[1:])) for s in S}; f = lambda z: ["%d:%d" % v for v in sorted(z)]; o = {"schema": "acts_capitals_at_verse_starts.v1", "why": "SBLGNT and RP open some verses with a capital letter, partly by their own printed division. Acts' readers divide the text in small letters; other books' readers saw the capitals. These lists let the two be compared.", "rows": len(S), "note": "1:1 opens the book and is no break; the lists without it are named breaks"}  # noqa: E731
        for k in ("SBL", "RP"):
            cap = {v for v, s in E[k].items() if opens_with_capital(s)}; br = ours - {(1, 1)}
            o["web_marks_repeated_inside_a_speech"] = {"places": REPEATS, "at_the_head_of_a_verse": len(set(REPEATS)), "passages_of_ours_that_begin_at_one": f({tuple(map(int, x.split(":"))) for x in REPEATS} & ours)}
            o[k] = {"verses": len(E[k]), "verses_opening_with_a_capital": len(cap), "passages_that_begin_at_one": len(ours & cap), "breaks_at_a_capital": f(br & cap), "breaks_without_one": f(br & set(E[k]) - cap), "breaks_at_a_verse_the_edition_lacks": f(br - set(E[k])), "capitals_where_we_have_no_break": f(cap - ours)}
        Path(sys.argv[sys.argv.index("--capitals") + 1]).write_bytes((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print(json.dumps({k: {q: (len(x) if isinstance(x, list) else x) for q, x in o[k].items()} for k in ("SBL", "RP")}))
    return 1 if bad or any(miss.values()) else 0


if __name__ == "__main__": sys.exit(selftest() if "--selftest" in sys.argv else main())
