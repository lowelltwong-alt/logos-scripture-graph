"""word_lookup_rev.py --sp SP  then one of:  verse C:V | word G0000 | find <Greek letters> | web "<English words>" | rules
Looks words of Revelation up in the Byzantine text (rp), SBLGNT (sbl) and the World English Bible (web). It prints and writes nothing."""
import json, re, sys, unicodedata
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
if len(sys.argv) < 4 or sys.argv[1] != "--sp": sys.exit(__doc__)
R = Path(sys.argv[2]) / "Rev"; what, arg = sys.argv[3], " ".join(sys.argv[4:])
tx = lambda n: [(l.split("\t", 1)[0][4:].replace(".", ":"), l.split("\t", 1)[1]) for l in (R / n).read_text(encoding="utf-8").splitlines() if l.startswith("Rev.")]  # noqa: E731
bare = lambda s: "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c)).casefold().replace("ς", "σ")  # noqa: E731
words = lambda: (json.loads(l) for l in open(R / "lexical/rev_words.v1.jsonl", encoding="utf-8"))  # noqa: E731
def shown(name, hits):
    n = sum(k for _, k in hits); print("%s: %d time%s in %d verse%s%s" % (name, n, "s"[:n != 1], len(hits), "s"[:len(hits) != 1], ": " + ", ".join(v if k == 1 else "%s (%d)" % (v, k) for v, k in hits[:120]) if hits else ""))
if what == "rules":
    print("word G0000  the verses where that dictionary word stands, every form of it, in each edition (the numbers are REPORTED from the two marked-up source files; 'verse' shows them)\nfind ...    a run of Greek letters, accents and capitals ignored; it also finds the letters inside longer words, so a stem finds every form that keeps the stem\nweb ...     an English phrase, capitals ignored\nA verse that differs between the editions shows in one list and not in the other. A search that finds nothing is an answer only if the stem is right: try a shorter one.")
elif what == "verse":
    v = "Rev." + arg.strip().replace(":", ".")
    for n, f in (("rp", "Rev_rp.txt"), ("sbl", "Rev_sbl.txt")): print(n, dict(tx(f)).get(arg.strip(), "(no such verse in this edition)"))
    for w in words():
        if w["ref"] == v: print("%s %2d %s  %s  %s" % (w["witness"], w["index"], w["token"], ",".join((w.get("strongs") or {}).get("value") or []), (w.get("parse_code") or {}).get("value") or ""))
elif what == "word":
    k = "G%04d" % int(re.sub(r"\D", "", arg)); c = {}
    for w in words():
        if k in ((w.get("strongs") or {}).get("value") or []) or k in (w.get("lexeme_keys") or []): c.setdefault(w["witness"], {}).setdefault(w["ref"][4:].replace(".", ":"), 0); c[w["witness"]][w["ref"][4:].replace(".", ":")] += 1
    [shown(n, list(c.get(n, {}).items())) for n in ("rp", "sbl")]
elif what == "find":
    q = bare(arg.strip()); [shown(n, [(v, bare(re.sub(r"[⸀⸁⸂⸃⸄⸅⟦⟧\[\]]", "", t)).count(q)) for v, t in tx(f) if q in bare(re.sub(r"[⸀⸁⸂⸃⸄⸅⟦⟧\[\]]", "", t))]) for n, f in (("rp", "Rev_rp.txt"), ("sbl", "Rev_sbl.txt"))]
elif what == "web":
    c = cur = None; W = {}
    for l in re.split(r"(===== REVELATION \d+ =====|\[v\]\s*\d+)", (R / "Rev_web_clean.txt").read_text(encoding="utf-8")):
        m, n = re.match(r"===== REVELATION (\d+)", l), re.match(r"\[v\]\s*(\d+)", l)
        if m: c, cur = m[1], None
        elif n: cur = "%s:%s" % (c, n[1])
        elif c and cur: W[cur] = " ".join(l.replace("’", "'").split()).casefold()
    q = " ".join(arg.replace("’", "'").split()).casefold(); shown("web", [(v, t.count(q)) for v, t in W.items() if q in t])
else: sys.exit(__doc__)
