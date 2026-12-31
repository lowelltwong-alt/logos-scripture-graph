"""measure_w9.py: stem sweeps on the RP and SBLGNT skeletons for part W9 (19:10-21:9), via rev_lib.skeleton.
Writes nothing; prints one line per measure. Stems are given in Latin transliteration and mapped to Greek skeleton
letters by a fixed table, so no Greek is typed here."""
import sys
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
sys.path.insert(0, SP + r"\Rev\tools")
import rev_lib as R

TR = {"a": "\u03b1", "b": "\u03b2", "g": "\u03b3", "d": "\u03b4", "e": "\u03b5", "z": "\u03b6", "h": "\u03b7",
      "q": "\u03b8", "i": "\u03b9", "k": "\u03ba", "l": "\u03bb", "m": "\u03bc", "n": "\u03bd", "x": "\u03be",
      "o": "\u03bf", "p": "\u03c0", "r": "\u03c1", "s": "\u03c3", "t": "\u03c4", "u": "\u03c5", "f": "\u03c6",
      "c": "\u03c7", "y": "\u03c8", "w": "\u03c9", " ": " "}


def gk(lat):
    return "".join(TR[ch] for ch in lat)


w = R.load_witnesses()
order = [(c, v) for c in sorted(R.LAST_VERSE) for v in range(1, R.LAST_VERSE[c] + 1)]
SPAN = [x for x in order if (19, 10) <= x <= (21, 9)]
# (label, kind, latin): kind 'stem' = a skeleton token starting with it; 'phrase' = a contiguous skeleton word run
MEASURES = [
    ("M1 thousand-years phrase", "phrase", "cilia eth"),
    ("M2 name stem", "stem", "onom"),
    ("M3 call stem", "stem", "kal"),
    ("M4 seated stem", "stem", "kaqhmen"),
    ("M5 flesh stem", "stem", "sark"),
    ("M6 bird stem", "stem", "orne"),
    ("M7 lake stem", "stem", "limn"),
    ("M8 beast stem", "stem", "qhri"),
    ("M9 false-prophet stem", "stem", "yeudoprofht"),
    ("M10 dragon/devil/satan stems", "stem", "drakont|diabol|satan"),
    ("M11 passed-away stem", "stem", "aphlq"),
    ("M12 throne stem", "stem", "qron"),
    ("M13 judged form", "stem", "ekriqhsan"),
    ("M14 dead stem", "stem", "nekr"),
    ("M15 new stem", "stem", "kain"),
    ("M16 gather stems", "stem", "sunacq|sunhgm|sunagag"),
    ("M17 mouth stem", "stem", "stomat"),
    ("M18 second-death run", "phrase", "o qanatos o deuteros|o deuteros qanatos"),
    ("M19 kai eidon at verse head", "head", "kai eidon"),
    ("M20 eidon anywhere", "stem", "eidon"),
    ("M21 speech-formula legei/eipen", "stem", "legei|eipen"),
]
for label, kind, lat in MEASURES:
    for wit in ("rp", "sbl"):
        hits = []
        for x in SPAN:
            toks = R.skeleton(w[wit].get(x, "")).split()
            sk = " ".join(toks)
            alts = [gk(a) for a in lat.split("|")]
            if kind == "stem":
                ok = any(t.startswith(a) for t in toks for a in alts)
            elif kind == "phrase":
                ok = any((" " + a + " ") in (" " + sk + " ") for a in alts)
            else:
                ok = any(sk.startswith(a + " ") for a in alts)
            if ok:
                hits.append("%d:%d" % x)
        print("%s [%s] %s: %d verses: %s" % (label, lat, wit, len(hits), " ".join(hits)))
