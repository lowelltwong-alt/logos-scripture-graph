"""K1: (a) positional byte checks for strategy-section statements; (b) extract every number in TOOLKIT.md
(digit tokens and cardinal number words) with line and short context -> k1_numbers_raw.json. Read-only on SP."""
import importlib.util, json, os, re, sys

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
H = SP + "\\Heb\\"
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("heb_lib", H + r"tools\heb_lib.py")
hl = importlib.util.module_from_spec(spec)
sys.modules["heb_lib"] = hl
spec.loader.exec_module(hl)
sk = hl.skeleton


def verses(fn):
    d = {}
    with open(H + fn, encoding="utf-8", newline="") as f:
        for l in f.read().split("\n"):
            if l:
                ref, b = l.split("\t", 1)
                d[ref[4:].replace(".", ":")] = b
    return d


rp, sbl = verses("Heb_rp.txt"), verses("Heb_sbl.txt")
S = lambda v: sk(rp[v]).split()
pos = {
    "6:20 rp last6": rp["6:20"].split()[-6:],
    "6:20 sbl last6": sbl["6:20"].split()[-6:],
    "5:10 rp ends phrase": S("5:10")[-4:] == ["κατα", "την", "ταξιν", "μελχισεδεκ"],
    "6:20 rp ends phrase": S("6:20")[-4:] == ["κατα", "την", "ταξιν", "μελχισεδεκ"],
    "6:20 sbl ends phrase": sk(sbl["6:20"]).split()[-4:] == ["κατα", "την", "ταξιν", "μελχισεδεκ"],
    "επαγγ 6:12/6:13": ["επαγγ" in sk(rp["6:12"]), "επαγγ" in sk(rp["6:13"])],
    "3:12 βλεπετε+αδελφοι": ["βλεπετε" in S("3:12"), "αδελφοι" in S("3:12")],
    "4:1 first": S("4:1")[:1],
    "4:3 first2 + καθωσ ειρηκεν": [S("4:3")[:2], "καθωσ ειρηκεν" in sk(rp["4:3"])],
    "4:12 first2": S("4:12")[:2],
    "7:1 first3": S("7:1")[:3],
    "9:15 first3": S("9:15")[:3],
    "starts": {v: rp[v].startswith(q) for v, q in (("6:19", "ἣν ὡς ἄγκυραν ἔχομεν"), ("10:1", "Σκιὰν γὰρ ἔχων"),
                                                    ("9:23", "Ἀνάγκη οὖν"), ("11:32", "Καὶ τί ἔτι λέγω;"),
                                                    ("13:20", "Ὁ δὲ θεὸς τῆς εἰρήνης,"))},
    "sbl 4:2 run": "μὴ ⸀συγκεκερασμένους τῇ" in sbl["4:2"],
    "ὁρῶμεν bytes rp/sbl": [[v for v in rp if "ὁρῶμεν" in rp[v]], [v for v in sbl if "ὁρῶμεν" in sbl[v]]],
    "13:21 last": S("13:21")[-1:], "13:22 first+αδελφοι": [S("13:22")[:1], "αδελφοι" in S("13:22")],
    "1:7 προσ μεν / 1:8 προσ δε": ["προσ μεν" in sk(rp["1:7"]), S("1:8")[:2]],
    "2:5 first3": S("2:5")[:3],
    "questions ; at 1:5 1:13 1:14": [";" in rp[v] for v in ("1:5", "1:13", "1:14")],
}
for k, v in pos.items():
    print(k, "=", json.dumps(v, ensure_ascii=False))

# (b) number extraction
with open(H + r"tools\TOOLKIT.md", encoding="utf-8", newline="") as f:
    TK = f.read().split("\n")
WORDS = r"two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|hundred|thousand|fifth|sixth|seventh|eighth|ninth|tenth|third|fourth"
out = []
for i, l in enumerate(TK, 1):
    t = re.sub(r"\b\d{4}-\d{2}-\d{2}\b", " DATE ", l)                     # dates
    t = re.sub(r"\b[0-9a-f]{12,64}\b", " DIGEST ", t)                     # digests
    t = re.sub(r"\b\d+:\d+(?:[-|/]\d+(?::\d+)?)*", " REF ", t)            # verse refs, ranges, seams
    t = re.sub(r"Heb\.C\.V|\bHeb\.\d+\.\d+", " REF ", t)
    for m in re.finditer(r"(?<![\w.+\-§#/<])(\d+(?:\.\d+)?)(?![\w]|:\d)", t):
        out.append({"line": i, "token": m.group(1), "ctx": t[max(0, m.start() - 38): m.end() + 22].replace("\n", " ")})
    for m in re.finditer(r"\b(%s)\b" % WORDS, t, re.I):
        out.append({"line": i, "token": m.group(1), "ctx": t[max(0, m.start() - 30): m.end() + 22], "word": True})
with open(os.path.join(HERE, "k1_numbers_raw.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump(out, f, ensure_ascii=False, indent=0)
print("numbers:", len(out), "digit:", sum(1 for o in out if not o.get("word")), "words:", sum(1 for o in out if o.get("word")))
