"""W3 lane measurements on the RP (and SBLGNT) skeleton. Read-only on SP; prints only.
mode 'stems': for each stem key (skeleton prefix, given as ASCII transliteration mapped below) list the verses of
4:11-7:13 whose RP skeleton has a word starting with it, plus the book-wide RP verse count.
mode 'idx C:V ...': print RP and SBLGNT words with indices."""
import importlib.util
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
BK = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb")
spec = importlib.util.spec_from_file_location("heb_lib", BK / "tools" / "heb_lib.py")
H = importlib.util.module_from_spec(spec)
spec.loader.exec_module(H)
W = H.load_witnesses()
order = [(c, v) for c in sorted(H.LAST_VERSE) for v in range(1, H.LAST_VERSE[c] + 1)]
pos = {x: i for i, x in enumerate(order)}
win = order[pos[(4, 11)]:pos[(7, 13)] + 1]

# Latin transliteration -> Greek skeleton letters, so no Greek is typed here.
TR = {"a": "α", "b": "β", "g": "γ", "d": "δ", "e": "ε", "z": "ζ", "E": "η", "Q": "θ", "i": "ι", "k": "κ", "l": "λ",
      "m": "μ", "n": "ν", "x": "ξ", "o": "ο", "p": "π", "r": "ρ", "s": "σ", "t": "τ", "u": "υ", "f": "φ", "X": "χ",
      "y": "ψ", "O": "ω"}


def gk(t):
    return "".join(TR[ch] for ch in t)


def verses_with(prefix, wit="rp", scope=None):
    out = []
    for x in (scope or order):
        if any(w.startswith(prefix) for w in H.skeleton(W[wit][x]).split()):
            out.append(x)
    return out


mode = sys.argv[1]
if mode == "stems":
    for t in sys.argv[2:]:
        p = gk(t)
        inw = verses_with(p, scope=win)
        book = verses_with(p)
        sb = verses_with(p, "sbl", scope=win)
        print("%-14s win=%s | book_rp_verses=%d | sbl_win_same=%s" % (
            t, " ".join("%d:%d" % x for x in inw), len(book), sb == inw))
elif mode == "bookstem":
    for t in sys.argv[2:]:
        p = gk(t)
        print("%-14s book=%s" % (t, " ".join("%d:%d" % x for x in verses_with(p))))
elif mode == "phrase":
    # contiguous skeleton word sequence, given as transliterated words joined by '_'
    for t in sys.argv[2:]:
        seq = [gk(w) for w in t.split("_")]
        hits = []
        for x in order:
            sk = H.skeleton(W["rp"][x]).split()
            if any(sk[i:i + len(seq)] == seq for i in range(len(sk) - len(seq) + 1)):
                hits.append(x)
        print("%-30s rp=%s" % (t, " ".join("%d:%d" % x for x in hits)))
elif mode == "idx":
    for a in sys.argv[2:]:
        c, v = (int(n) for n in a.split(":"))
        for wit in ("rp", "sbl"):
            ws = W[wit][(c, v)].split(" ")
            print("%s %d:%d %s" % (wit, c, v, " ".join("%d=%s" % (i, w) for i, w in enumerate(ws))))
elif mode == "spaces":
    bad = [x for x in order for wit in ("rp", "sbl") if "  " in W[wit][x] or W[wit][x] != W[wit][x].strip()]
    print("verses with double or edge spaces:", bad)
