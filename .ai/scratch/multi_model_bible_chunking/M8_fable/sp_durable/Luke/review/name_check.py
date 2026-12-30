"""Every person or place a row names as standing under an SBLGNT sign must be the name SBLGNT prints there, not RP's name for the same place. This closes the gap that hid M8-Luke-018.
Each capitalised name in WORDS.json's phrases is compared by its letters with the Greek beside it, and with RP's words of that verse. usage, from SP: name_check.py WORDS.json"""
import difflib, json, re, sys, unicodedata
sys.stdout.reconfigure(encoding="utf-8"); W = json.load(open(sys.argv[1], encoding="utf-8"))
TR = dict(zip("αβγδεζηθικλμνξοπρστυφχψως", ["a", "b", "g", "d", "e", "z", "e", "th", "i", "k", "l", "m", "n", "x", "o", "p", "r", "s", "t", "u", "ph", "ch", "ps", "o", "s"]))
lat = lambda g: "".join(TR.get(c, c) for c in "".join(c for c in unicodedata.normalize("NFD", g) if not unicodedata.combining(c)).lower() if c.isalpha() or c == " "); fold = lambda s: s.lower().replace("j", "i").replace("y", "u")  # noqa: E731
# looked at by eye: phrases that name the matter of the verse or the place beside a name, and are true as written
EYE = {("006", "1:49", "Mary"), ("008", "1:69", "David"), ("070", "11:30", "Ninevites"), ("107", "18:40", "Jesus"), ("117", "20:42", "David")}
RP = {l.split("\t")[0]: l.split("\t")[1] for l in open("Luke/Luke_rp.txt", encoding="utf-8") if "\t" in l}; bad = n = 0
best = lambda name, greek: max([difflib.SequenceMatcher(None, fold(name), w).ratio() for w in lat(greek).split()] or [0])  # noqa: E731
for d, V in W.items():
    if d == "scenes": continue
    for v, L in V.items():
        for phrase, greek in L:
            for name in re.findall(r"\b[A-Z][a-z]{2,}", phrase):
                n += 1; a, b = best(name, greek), best(name, RP["Luke." + v.replace(":", ".")]); f = (a < 0.62 or b > a + 0.05) and (d, v, name) not in EYE; bad += f
                print("FAULT" if f else "ok   ", d, v, name, "|", greek, "| like the signed word %.2f, like RP's verse %.2f" % (a, b))
print(n, "names,", bad, "to look at"); sys.exit(1 if bad else 0)
