"""Look the text of Romans up in the three text files of the book: RP and SBLGNT (Greek) and the World English Bible. Prints only; writes nothing. Ask many things in one call.
usage: rom_text_lookup.py verse 9:24 11:16-18 ...     the verses as each edition prints them, capitals, points and signs included
       rom_text_lookup.py word ἐκάλεσεν "ἄρα οὖν" καλε* ...   every verse where a Greek word, or words side by side, stand, with a count for each edition;
                                                      accents and capitals don't matter; a star at the end finds every word that begins so (ask each stem: augments and compounds are other stems)
       rom_text_lookup.py web called "I say then" ...  the same in the English
It finds forms, not dictionary words: a count of a dictionary word needs every form or stem asked for."""
import re, sys, unicodedata
from pathlib import Path
B = Path(__file__).resolve().parents[1]; F = {"RP": "Rom_rp.txt", "SBLGNT": "Rom_sbl.txt", "WEB": "Rom_web_clean.txt"}


def web(t):
    out, c, k = {}, 0, None
    for l in t.split("\n"):
        h = re.match(r"=+ ROMANS (\d+) =+", l)
        if h: c, k = int(h[1]), None; continue
        for q in re.split(r"(?=\[v\] \d)", re.sub(r"\|[a-z]+\d?\s?|\[fn\]", "", l).replace("\u00b6", " ")):
            m = re.match(r"\[v\] (\d+)\s*(.*)", q)
            if m: k = (c, int(m[1])); assert k not in out, k; out[k] = m[2].strip()
            elif k and q.strip(): out[k] = (out[k] + " " + q.strip()).strip()
    return out


def load(e):
    out = {}
    if e == "WEB": return web((B / F[e]).read_text(encoding="utf-8"))
    for l in (B / F[e]).read_text(encoding="utf-8").split("\n"):
        m = re.match(r"Rom\.(\d+)\.(\d+)\t(.*)", l)
        if m: out[(int(m[1]), int(m[2]))] = m[3].strip()
    return out


def bare(s):
    s = "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c)[0] in "LN" or c in " '’*")
    return s.replace("ς", "σ").replace("’", "'")


def words(s): return re.findall(r"[^\W_]+(?:'[^\W_]+)*'?", bare(re.sub(r"[^\w\s'’\u0300-\u036f]", " ", unicodedata.normalize("NFD", s))))


def hits(t, q):
    star = q.endswith("*"); w = words(q.rstrip("*")); n = 0
    if not w: return 0
    v = words(t)
    for i in range(len(v) - len(w) + 1):
        p = v[i:i + len(w)]
        if p[:-1] == w[:-1] and (p[-1].startswith(w[-1]) if star else p[-1] == w[-1]): n += 1
    return n


def main(a):
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    if len(a) < 2 or a[0] not in ("verse", "word", "web"): print(__doc__); return 2
    T = {e: load(e) for e in F}
    if a[0] == "verse":
        for q in a[1:]:
            m = re.fullmatch(r"(\d+):(\d+)(?:-(?:(\d+):)?(\d+))?", q)
            if not m: print("not a verse: " + q); continue
            c, v = int(m[1]), int(m[2]); c2, v2 = int(m[3] or c), int(m[4] or v); K = [k for k in sorted(set(T["RP"]) | set(T["SBLGNT"]) | set(T["WEB"])) if (c, v) <= k <= (c2, v2)]
            if not K: print("no such verse: " + q)
            for k in K: print("%d:%d" % k); [print("  %s: %s" % (e, T[e].get(k, "(does not print this verse)"))) for e in F]
        return 0
    for q in a[1:]:
        for e in (("WEB",) if a[0] == "web" else ("RP", "SBLGNT")):
            H = [(k, hits(t, q)) for k, t in sorted(T[e].items())]; H = [(k, n) for k, n in H if n]
            print("%s | %s: %d time(s) in %d verse(s)%s" % (q, e, sum(n for _, n in H), len(H), ": " + ", ".join("%d:%d%s" % (*k, " x%d" % n if n > 1 else "") for k, n in H) if H else ""))
    return 0


if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
