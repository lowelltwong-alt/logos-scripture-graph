# WRA1 independent person/number signal (written before reading lane WR's builder rules).
# Usage: python -B wra1_signal.py build            -> writes wra1_signals.json, prints counts + raised refs
#        python -B wra1_signal.py show C.V [C.V..] -> short slices (signal tokens with +-N context) for the refs
#        python -B wra1_signal.py ctx N C.V ...    -> same with context width N
import json, re, sys
from pathlib import Path

OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(OUT / "mirror" / "M8" / "sp_durable" / "Rev" / "tools"))
import rev_lib  # mirror copy; binds itself to the mirror witnesses

W = rev_lib.load_witnesses()
SK = rev_lib.skeleton


def gkey(tok):
    s = SK(tok).lower().replace("ς", "σ")
    return "".join(ch for ch in s if "α" <= ch <= "ω")


def gtoks(text):
    out = []
    for raw in text.split():
        k = gkey(raw)
        if k:
            out.append((raw, k))
    return out


def etoks(text):
    s = rev_lib.norm_english(text).lower()
    return re.findall(r"[a-z]+(?:'[a-z]+)?", s)


# ---------------- English rules (E-*) ----------------
EN = {
    "1sg": {"i", "me", "my", "mine", "myself", "i'm", "i've", "i'll", "i'd"},
    "1pl": {"we", "us", "our", "ours", "ourselves", "we're", "we've", "we'll"},
    "2": {"you", "your", "yours", "you're", "you've", "you'll"},          # number HELD (E-AMB-YOU)
    "2sg": {"yourself"},
    "2pl": {"yourselves"},
    "3sg": {"he", "him", "his", "himself", "she", "her", "hers", "herself", "it", "its", "itself", "he's", "it's"},
    "3pl": {"they", "them", "their", "theirs", "themselves", "they're"},
}
EN_PL_DEM = {"those", "these", "who", "ones", "all", "both", "each", "every", "everyone", "whoever", "which", "whom",
             "whose", "many", "some", "others", "rest"}

# ---------------- Greek pronoun rules (G-P-*) on the skeleton key ----------------
GP = {
    "1sg": {"εγω", "εμου", "μου", "εμοι", "μοι", "εμε", "με", "εμαυτον", "εμαυτου", "εμαυτω", "καγω", "καμοι", "καμε",
            "εμην", "εμησ", "εμον", "εμα", "εμοισ", "εμοσ", "εμη"},
    "1pl": {"ημεισ", "ημων", "ημιν", "ημασ", "ημετερ", "ημετεραν", "ημετερασ", "ημετερον"},
    "2sg": {"συ", "σου", "σοι", "σε", "σεαυτον", "σεαυτου", "σεαυτω"},
    "2pl": {"υμεισ", "υμων", "υμιν", "υμασ", "υμετερον", "υμετερασ", "υμετεραν"},
    "3sg": {"αυτοσ", "αυτου", "αυτω", "αυτον", "αυτησ", "αυτην", "αυτο", "εαυτον", "εαυτου", "εαυτω", "εαυτην",
            "εαυτησ", "αυτη"},     # αυτη also the demonstrative: counted, flagged G-AMB-AUTH
    "3pl": {"αυτοι", "αυτων", "αυτοισ", "αυτουσ", "αυταισ", "αυτασ", "αυτα", "εαυτουσ", "εαυτων", "εαυτοισ",
            "εαυτασ", "εαυταισ", "αυται"},
}
ART = {"ο", "η", "το", "του", "τησ", "τω", "τη", "τον", "την", "οι", "αι", "τα", "των", "τοισ", "ταισ", "τουσ", "τασ"}
ART_PL = {"οι", "αι", "τα", "των", "τοισ", "ταισ", "τουσ", "τασ"}
DEM_PL = {"ουτοι", "ταυτα", "τουτων", "τουτοισ", "τουτουσ", "ταυτασ", "εκεινοι", "εκειναισ", "παντεσ", "παντων",
          "πασιν", "παντασ", "παντα", "πασαι", "οιτινεσ", "αιτινεσ", "οσοι", "οσα", "οσουσ", "αλλοι", "λοιποι",
          "λοιπων", "λοιποισ", "πολλοι", "πολλων", "α", "ων", "οισ", "ουσ", "τινεσ", "δυο"}
PREP = {"εν", "εκ", "εξ", "απο", "εισ", "επι", "προσ", "μετα", "δια", "υπο", "κατα", "παρα", "περι", "συν", "υπερ",
        "ενωπιον", "αχρι", "εωσ", "οπισω", "εμπροσθεν"}
NOT_VERB = {"εγω", "ουτω", "ανω", "κατω", "εσω", "εξω", "οπισω", "ω", "τω", "αυτω", "εαυτω", "δυο", "οκτω", "καγω",
            "μεν", "τε", "οτε", "ποτε", "τοτε", "ουτε", "μητε", "ωστε", "παντοτε", "ειτε", "εισ", "τρεισ", "ωδε",
            "δε", "ουδε", "μηδε", "γε", "ινα", "αλλα", "μια", "μη", "και", "οτι", "ου", "ουκ", "ιδου", "ναι", "αμην"}
CORPUS = set()
for sp in ("rp", "sbl"):
    for t in W[sp].values():
        for _, k in gtoks(t):
            CORPUS.add(k)
NOMINAL_ALTS = ("οσ", "ον", "ου", "οι", "ων", "οισ", "ουσ")


def nominal_omega(k):
    stem = k[:-1]
    return any(stem + a in CORPUS for a in NOMINAL_ALTS)


def verb_signals(toks):
    """Finite-verb ending rules (G-V-*). Returns {'firm': {cls: [tok]}, 'amb': {cls: [tok]}}."""
    firm = {c: [] for c in ("1sg", "1pl", "2sg", "2pl", "3pl")}
    amb = {c: [] for c in ("1sg", "2sg", "2pl", "3pl")}
    for i, (raw, k) in enumerate(toks):
        prev = toks[i - 1][1] if i else ""
        if k in NOT_VERB or k in ART or k in PREP or any(k in s for s in GP.values()) or len(k) < 3:
            if k in ("ειμι", "οιδα"):
                firm["1sg"].append(raw)
            continue
        after_art = prev in ART
        # 1sg
        if k in ("ειμι", "οιδα", "ημην") or k.endswith(("μαι", "ομην", "αμην")) and k != "αμην":
            firm["1sg"].append(raw)
        elif k.endswith("μι") and len(k) > 3:
            firm["1sg"].append(raw)
        elif k.endswith("ω") and not after_art and prev not in PREP:
            (amb if nominal_omega(k) else firm)["1sg"].append(raw)
        elif k.endswith(("σα", "ξα", "ψα", "κα", "φα", "ον", "ην", "θα", "να", "λα", "ρα", "πα")) and not after_art \
                and prev not in PREP and len(k) >= 4:
            amb["1sg"].append(raw)                      # G-AMB-1SG-PAST: also accusatives, participles, 3pl -ον
        # 1pl
        if k.endswith(("μεν", "μεθα")) and k not in ("μεν",) and not after_art:
            firm["1pl"].append(raw)
        # 2sg
        if k.endswith(("εισ", "σαι")) and not after_art and prev not in PREP and len(k) >= 4:
            amb["2sg"].append(raw)                      # G-AMB-2SG: also nom/acc plurals, infinitives
        elif k.endswith(("ασ", "ησ", "ον", "ε", "ου", "ει", "θι", "σο", "οσ" if False else "σο")) and not after_art \
                and prev not in PREP and len(k) >= 3:
            amb["2sg"].append(raw)                      # G-AMB-2SG-IMPV: imperative / 2sg endings shared with nominals
        # 2pl
        if k.endswith("σθε") or (k.endswith("τε") and len(k) >= 5):
            firm["2pl"].append(raw)
        # 3pl
        if k in ("εισιν", "εισι", "ησαν") or (k.endswith(("ουσιν", "ουσι", "ωσιν", "ωσι", "ονται", "ωνται", "ουνται",
                 "οντο", "ουντο", "ησαν", "ασιν", "ασι", "καν")) and prev not in ("τοισ", "ταισ")):
            firm["3pl"].append(raw)
        elif k.endswith(("σαν", "αν", "ον", "εν")) and not after_art and prev not in PREP and len(k) >= 4 \
                and k[0] in "εη":
            amb["3pl"].append(raw)                      # G-AMB-3PL: -ον/-αν/-σαν shared with 1sg and accusatives
    return {"firm": firm, "amb": amb}


def gsig(text):
    toks = gtoks(text)
    pro = {c: [raw for raw, k in toks if k in s] for c, s in GP.items()}
    v = verb_signals(toks)
    plmark = [raw for raw, k in toks if k in ART_PL or k in DEM_PL]
    return {"pro": pro, "vfirm": v["firm"], "vamb": v["amb"], "plmark": plmark}


def esig(text):
    t = etoks(text)
    d = {c: [w for w in t if w in s] for c, s in EN.items()}
    d["pldem"] = [w for w in t if w in EN_PL_DEM]
    return d


def raise_rules(e, g):
    """Return (firm_tags, held_tags) for WEB signals e against Greek signals g."""
    firm, held = [], []
    # A: first person singular / plural, second person presence
    for P in ("1sg", "1pl"):
        if e[P]:
            if not g["pro"][P] and not g["vfirm"][P]:
                (held if g["vamb"].get(P) else firm).append("A1:" + P)
        elif g["pro"][P]:
            firm.append("A2:" + P)
    e2 = e["2"] + e["2sg"] + e["2pl"]
    g2p = g["pro"]["2sg"] + g["pro"]["2pl"]
    if e2:
        if not g2p and not g["vfirm"]["2pl"]:
            (held if g["vamb"]["2sg"] else firm).append("A1:2")
    elif g2p:
        firm.append("A2:2")
    # B: WEB third plural pronoun with no Greek plural marker of any kind
    gpl_pro = g["pro"]["3pl"]
    if e["3pl"] and not gpl_pro and not g["vfirm"]["3pl"]:
        if not g["plmark"] and not g["vamb"]["3pl"]:
            firm.append("B:3pl-no-greek-plural")
        elif not g["plmark"]:
            held.append("B:3pl-only-amb-verb")
    # D1 / D2: Greek third-person pronoun number with no WEB counterpart
    if gpl_pro and not e["3pl"] and not e["pldem"]:
        firm.append("D1:gr3pl-no-web3pl")
    gsg = [x for x in g["pro"]["3sg"] if gkey(x) != "αυτη"]
    if gsg and not e["3sg"]:
        firm.append("D2:gr3sg-no-web3sg")
    # E: swap suspicion by counts
    if e["3pl"] and not gpl_pro and len(gsg) > len(e["3sg"]):
        firm.append("E:gr-sg-pronoun-web-pl")
    wobj = [w for w in e["3sg"] if w in ("him", "his", "her", "its", "himself", "herself", "itself")]
    if len(gpl_pro) > len(e["3pl"]) and len(wobj) > len(gsg):
        firm.append("E2:gr-pl-pronoun-web-sg")
    return firm, held


def allrefs():
    return sorted(W["web"].keys())


def build():
    res = {}
    raised, heldonly = {}, {}
    rp_sbl_diff = []
    for (c, v) in allrefs():
        e = esig(W["web"][(c, v)])
        g = gsig(W["rp"][(c, v)])
        s = gsig(W["sbl"][(c, v)]) if (c, v) in W["sbl"] else None
        f, h = raise_rules(e, g)
        fs, hs = raise_rules(e, s) if s else ([], [])
        r = "%d.%d" % (c, v)
        res[r] = {"web": {k: len(x) for k, x in e.items()},
                  "rp": {"pro": {k: len(x) for k, x in g["pro"].items()},
                         "vfirm": {k: len(x) for k, x in g["vfirm"].items()}},
                  "sbl": None if s is None else {"pro": {k: len(x) for k, x in s["pro"].items()},
                                                 "vfirm": {k: len(x) for k, x in s["vfirm"].items()}},
                  "rp_firm": f, "rp_held": h, "sbl_firm": fs, "sbl_held": hs}
        if f:
            raised[r] = f
        elif h:
            heldonly[r] = h
        if s is not None:
            a = [[gkey(x) for x in g["pro"][k]] for k in GP] + [[gkey(x) for x in g["vfirm"][k]] for k in g["vfirm"]]
            b = [[gkey(x) for x in s["pro"][k]] for k in GP] + [[gkey(x) for x in s["vfirm"][k]] for k in s["vfirm"]]
            if a != b:
                rp_sbl_diff.append(r)
    doc = {"verses": res, "raised_firm": raised, "held_only": heldonly, "rp_sbl_person_signal_diff": rp_sbl_diff}
    (OUT / "wra1_signals.json").write_text(json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8",
                                           newline="\n")
    print("verses", len(res), "firm", len(raised), "held_only", len(heldonly), "rp_sbl_sig_diff", len(rp_sbl_diff))
    from collections import Counter
    print("firm tags", dict(Counter(t for f in raised.values() for t in f)))
    print("held tags", dict(Counter(t for f in heldonly.values() for t in f)))
    print("FIRM:", " ".join("%s[%s]" % (r, ",".join(f)) for r, f in raised.items()))
    print("HELD:", " ".join("%s[%s]" % (r, ",".join(f)) for r, f in heldonly.items()))
    print("RPSBL:", " ".join(rp_sbl_diff))


def window(toks, idxs, n):
    spans, out = [], []
    for i in idxs:
        a, b = max(0, i - n), min(len(toks), i + n + 1)
        if spans and a <= spans[-1][1]:
            spans[-1][1] = b
        else:
            spans.append([a, b])
    for a, b in spans:
        out.append(" ".join(toks[a:b]))
    return " ... ".join(out)


def show(refs, n=3):
    allen = set().union(*EN.values())
    allgp = set().union(*GP.values())
    for r in refs:
        c, v = (int(x) for x in r.split("."))
        if (c, v) in W["web"]:
            et = rev_lib.norm_english(W["web"][(c, v)]).split()
            idx = [i for i, w in enumerate(et) if re.sub(r"[^a-z']", "", w.lower()) in allen]
            print("%s WEB: %s" % (r, window(et, idx, n)))
        for sp in ("rp", "sbl"):
            if (c, v) not in W[sp]:
                print("%s %s: (no verse)" % (r, sp.upper()))
                continue
            raws = W[sp][(c, v)].split()
            g = gsig(W[sp][(c, v)])
            mark = set(x for d in (g["vfirm"], g["vamb"]) for l in d.values() for x in l)
            idx = [i for i, w in enumerate(raws) if gkey(w) in allgp or w in mark]
            print("%s %s: %s" % (r, sp.upper(), window(raws, idx, n)))
        print()


if __name__ == "__main__":
    if sys.argv[1] == "build":
        build()
    elif sys.argv[1] == "show":
        show(sys.argv[2:])
    elif sys.argv[1] == "ctx":
        show(sys.argv[3:], int(sys.argv[2]))
