"""Look a word of Matthew up in the reader extract. Prints only; writes nothing. Never open the extract itself: it is 67 MB unpacked.
usage: word_lookup.py WORDS_DIR verse 4:12          each word of the verse in RP and in SBLGNT: form, lemma, number, parse
       word_lookup.py WORDS_DIR word G3466 [--full]  one word: counts, glosses, lexicon texts (shortened unless --full), Hebrew links
                                                     (a word shown with no number: give its key, such as lemma:ἀποκρίνομαι)
       word_lookup.py WORDS_DIR rules                the rules of use that bind every claim drawn from this data
       word_lookup.py WORDS_DIR parsed               the words the two editions parse differently in case, gender, number, person or mood,
                                                     with both parsings; tense and voice are not compared
Marks: CONTESTED = the editions' parses give this SBLGNT word more than one number, so it is held out of the counts;
PARSED DIFFERENTLY = the editions parse the same form differently: cite both and choose neither."""
import hashlib, json, lzma, sys
from pathlib import Path


def die(m): print("REFUSED: " + m, file=sys.stderr); sys.exit(2)


def rows(d, e):
    b = (d / e["file"]).read_bytes()
    if hashlib.sha256(b).hexdigest() != e["sha256"]: die("%s is not at its digest in words.json" % e["file"])
    L = lzma.decompress(b).decode("utf-8").split("\n"); return json.loads(L[0]), L[1:]


def main(v):
    sys.stdout.reconfigure(encoding="utf-8", newline="\n"); sys.stderr.reconfigure(encoding="utf-8")
    full = "--full" in v; v = [x for x in v if x != "--full"]
    if len(v) < 2 or v[1] not in ("verse", "word", "rules", "parsed") or len(v) != (2 if v[1] in ("rules", "parsed") else 3): print(__doc__, file=sys.stderr); return 2
    d = Path(v[0]); E = json.loads((d / "words.json").read_text(encoding="utf-8"))["extracts"]
    if v[1] == "rules":
        h, _ = rows(d, E[0]); print("\n".join("- " + x for x in (h["rules"] if isinstance(h["rules"], list) else [json.dumps(h["rules"], ensure_ascii=False)]))); return 0
    if v[1] == "parsed":
        h, L = rows(d, E[0]); got = [r for r in (json.loads(x) for x in L[:h["counts"]["words"]]) if r.get("editions_parse_differently")]
        at = lambda r: tuple(int(x) for x in r["ref"].split(".")[1:]); got.sort(key=lambda r: (at(r), r["witness"] != "rp", r["index"]))
        for r in got: print("%d:%d %s word %d %s | %s | differs in %s" % (*at(r), r["witness"].upper(), r["index"], r["token"], (r.get("parse_decoded") or {}).get("summary") or json.dumps((r.get("parse_decoded") or {}).get("value"), ensure_ascii=False), ", ".join(r["editions_parse_differently"])))
        print("%d words in %d verses, compared in case, gender, number, person and mood (tense and voice are not compared). Cite both parsings and choose neither." % (sum(r["witness"] == "rp" for r in got), len({at(r) for r in got}))); return 0
    if v[1] == "verse":
        try: c = tuple(int(x) for x in v[2].replace("Matt.", "").replace(".", ":").split(":")); assert len(c) == 2
        except (ValueError, AssertionError): die("give a verse as 4:12")
        e = next((e for e in E if tuple(int(x) for x in e["range"].split("-")[0].split(":")) <= c <= tuple(int(x) for x in e["range"].split("-")[1].split(":"))), None)
        if e is None: die("no extract covers Matt %d:%d" % c)
        h, L = rows(d, e); got = [r for r in (json.loads(x) for x in L[:h["counts"]["words"]]) if r["ref"] == "Matt.%d.%d" % c]
        if not got: die("no word of %d:%d in either edition: Matt has no such verse" % c)
        for w in ("rp", "sbl"):
            R = [r for r in got if r["witness"] == w]; print("%s %d:%d (%d words)" % (w.upper(), *c, len(R)) if R else "%s has no %d:%d" % (w.upper(), *c))
            for r in R:
                s = r.get("strongs") or {}; p = r.get("parse_decoded") or {}; nums = r.get("lexeme_keys") or r.get("contested_keys") or []
                print("  %2d %s | %s | %s (%s) | %s%s%s" % (r["index"], r["token"], (r.get("lemma") or {}).get("value"), " ".join(nums) or "no number", s.get("tier", "?"), p.get("summary") or json.dumps(p.get("value"), ensure_ascii=False),
                      " | CONTESTED" if r.get("contested_keys") else "", " | PARSED DIFFERENTLY " + json.dumps(r["editions_parse_differently"], ensure_ascii=False) if r.get("editions_parse_differently") else ""))
        return 0
    k = v[2].upper() if v[2][:1] in "gG" and v[2][1:2].isdigit() else v[2]; cut = lambda t, n: t if full or len(t) <= n else t[:n].rsplit(" ", 1)[0] + " [... %d characters in all; --full shows more]" % len(t)
    for e in E:
        h, L = rows(d, e); r = next((o for o in (json.loads(x) for x in L[h["counts"]["words"]:] if x) if o["key"] == k), None)
        if r: break
    else: die("%s stands on no word of Matt in either edition" % k)
    b, n = r["book_occurrences"], r["nt_occurrences"]; show = lambda q: " ".join(x.replace("Matt.", "").replace(".", ":") for x in (q if full else q[:40])) + ("" if full or len(q) <= 40 else " ...")
    print("%s %s" % (k, " / ".join(sorted(set(r["headwords"].get("value") or [])))))
    print("RP in Matt [MEASURED count, REPORTED numbers]: %d  %s" % (b["rp"]["count"], show(b["rp"]["refs"])))
    print("SBLGNT in Matt [MEASURED count over INFERRED links]: %s  %s" % (b["sbl"]["count"].replace("SBLGNT ", ""), show(b["sbl"]["refs"])))
    if b["sbl"]["contested"]["count"]: print("  contested, held out of that count: %d  %s" % (b["sbl"]["contested"]["count"], show(b["sbl"]["contested"]["refs"])))
    print("RP New Testament [MEASURED]: %d  %s" % (n["A"]["total"], ", ".join("%s %d" % (x, y["count"]) for x, y in n["A"]["by_book"].items()))); print("  %s" % n["B"])
    for name, key, field, size in (("Abbott-Smith", "abbott_smith", "text_plain", 700), ("TBESG", "tbesg", "meaning_plain", 350), ("LSJ (period usage)", "lsj", "meaning_plain", 500)):
        for x in r["lexicon"].get(key) or []:
            t = " ".join((x.get(field) or x.get("text") or "").split()); g = (x.get("columns") or {}).get("gloss")
            print("%s [REPORTED%s]%s: %s" % (name, "; LINK INFERRED, by spelling" if x.get("link_tier") else "", " gloss '%s'" % g if g else "", cut(t, size)))
    hb = r.get("hebrew") or {}
    for x in (hb.get("named") or [])[:None if full else 8]: print("Hebrew [%s]: %s %s, named by %s, %s" % (x.get("tier"), x.get("named_strong"), x.get("named_form"), x.get("named_by"), x.get("status")))
    for h, x in list((hb.get("entries") or {}).items())[:None if full else 6]:
        for t in (x.get("tbesh") or [])[:2]: print("  %s [REPORTED: TBESH] gloss '%s'" % (h, (t.get("columns") or {}).get("gloss")))
    return 0


if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
