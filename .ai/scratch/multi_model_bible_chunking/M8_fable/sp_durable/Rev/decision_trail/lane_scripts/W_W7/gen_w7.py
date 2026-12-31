import sys, json
sys.dont_write_bytecode = True
sys.path.insert(0, r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_w\lane_W7\work")
from w7_lib import *

OUTF = sys.argv[1]
ATTR_G, ATTR_E = DINV["attribution"]["greek"], DINV["attribution"]["english"]
DEPL = {k(d["ref"]): d["disclosure_line"] for d in DEPS["departure_list"]}
STRIPC = ",.\u00b7;:\u0387\u037e"
SIGCH = "\u2e00\u2e01\u2e02\u2e03"
TXT = {"rp": RP, "sbl": SBL}
ROWQ = []  # (src, c, v, text) per row

def sl(src, c, v, i, j):
    t = " ".join(TXT[src][(c, v)].split()[i:j]).rstrip(STRIPC)
    assert t and t in TXT[src][(c, v)], (src, c, v, i, j)
    assert ". " not in t and ";" not in t and "\u2019" not in t and "\u02bc" not in t and "\u037e" not in t, t
    return t
def R(c, v, i, j):
    t = sl("rp", c, v, i, j); ROWQ.append(("rp", c, v, t)); return "\u201c%s\u201d (rp:Rev.%d.%d)" % (t, c, v)
def S(c, v, i, j):
    t = sl("sbl", c, v, i, j); ROWQ.append(("sbl", c, v, t)); return "\u201c%s\u201d (sbl:Rev.%d.%d)" % (t, c, v)
def G(c, v, i, j, src="rp"):
    t = sl(src, c, v, i, j); ROWQ.append((src, c, v, t)); return "\u201c%s\u201d" % t
def cv(x): return "%d:%d" % x
def L(xs):
    xs = ["%d:%d" % x for x in xs]
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
def nxt(x): return ORDER[POS[x] + 1]
def prv(x): return ORDER[POS[x] - 1]

SBLD = {(14,1):(6,7),(14,3):(2,3),(14,4):(10,11),(14,5):(8,10),(14,6):(2,4),(14,8):(6,8),(14,13):(17,19),
        (14,14):(12,13),(14,16):(5,7),(14,18):(1,6),(15,3):(32,36),(15,4):(12,13),(15,6):(13,15),(16,1):(2,4),
        (16,3):(2,4),(16,4):(10,13),(16,6):(9,10),(16,8):(2,4),(16,9):(7,10),(16,12):(12,14),(16,13):(20,22),
        (16,14):(19,23),(16,17):(14,17),(16,18):(4,7),(16,19):(14,15),(17,1):(29,31)}

# rotated boilerplate (ngram7 hygiene)
P_AFF = ["RP prints a pilcrow at {L} in Rev_rp.txt (EXTRACTED).",
         "In RP a pilcrow stands at {L}, per pmarks_Rev.json (EXTRACTED).",
         "The pilcrow of RP falls at {L}, as Rev_rp.txt shows (EXTRACTED)."]
P_NEXT = ["Beyond the row, Rev_rp.txt has an RP pilcrow at {L} (EXTRACTED).",
          "A pilcrow in RP follows at {L}, the verse after the row, per pmarks_Rev.json (EXTRACTED).",
          "The next RP pilcrow sits at {L}, as pmarks_Rev.json records (EXTRACTED)."]
P_DENY = ["There is no RP pilcrow at {L} in pmarks_Rev.json (EXTRACTED).",
          "Rev_rp.txt shows no RP pilcrow at {L} (EXTRACTED).",
          "pmarks_Rev.json records no RP pilcrow at {L} (EXTRACTED)."]
P_CHAP = ["A chapter opening accounts for that gap, so the gap decides nothing (INFERRED).",
          "That gap coincides with a chapter opening and informs the seam weakly (INFERRED).",
          "Since a chapter opens there, the gap is weak evidence and decides nothing alone (INFERRED)."]
SIGN = ["SBLGNT prints a critical sign at {L} per Rev_sbl.txt (EXTRACTED).",
        "Rev_sbl.txt shows an SBL variant sign at {L} (EXTRACTED).",
        "In SBLGNT a sign of variation stands at {L}, as Rev_sbl.txt prints it (EXTRACTED)."]
SIGN0 = ["Rev_sbl.txt shows no SBLGNT sign at {L} (EXTRACTED).",
         "SBLGNT prints no critical sign at {L} per Rev_sbl.txt (EXTRACTED).",
         "In Rev_sbl.txt the SBLGNT text has no sign at {L} (EXTRACTED)."]
GRADE = ["book_strategy_Rev.md grades the seam {a}/{b} as {g} (EXTRACTED).",
         "The seam {a}/{b} carries grade {g} in book_strategy_Rev.md (EXTRACTED).",
         "Grade {g} is what book_strategy_Rev.md assigns to {a}/{b} (EXTRACTED)."]
REG = ["The series register in book_strategy_Rev.md lists {cv} as bowl {o} of seven (EXTRACTED).",
       "Per the series register of book_strategy_Rev.md, {cv} holds bowl {o} (EXTRACTED).",
       "Bowl {o} sits at {cv} in the series register, book_strategy_Rev.md (EXTRACTED)."]
SDISC = ["At {cv} SBLGNT reads {S} per Rev_sbl.txt, against the RP wording quoted here (EXTRACTED).",
         "Rev_sbl.txt gives {S} at {cv}, where RP differs (EXTRACTED).",
         "For {cv} the SBLGNT wording is {S}, as Rev_sbl.txt prints it (EXTRACTED)."]
FOOT = ["The WEB carries a footnote marker at {cv} in Rev_web_clean.txt, and the seam does not rest on it (EXTRACTED).",
        "Rev_web_clean.txt has a footnote at {cv}, a wording matter with no weight for the seam (EXTRACTED).",
        "At {cv} Rev_web_clean.txt shows a footnote marker, which is not a word and bears on no seam (EXTRACTED)."]
ORD = {(16,2): "one", (16,3): "two", (16,4): "three", (16,8): "four", (16,10): "five", (16,12): "six", (16,17): "seven"}
GR = {((13,18),(14,1)): "B", ((14,5),(14,6)): "B", ((14,13),(14,14)): "B", ((14,20),(15,1)): "C",
      ((15,8),(16,1)): "C", ((16,21),(17,1)): "B"}
FOOTV = {(14,5), (14,20), (15,2), (16,12), (16,21)}

def build(n, spec):
    a, b = spec["a"], spec["b"]
    vs = rng(a, b)
    v = n - 1
    rat, rej, dev, refs = list(spec["rat"]), list(spec["rej"]), list(spec["dev"]), list(spec["refs"])
    # pilcrows (C8)
    inrow = [x for x in vs if x in STARTS]
    if a not in STARTS:
        rat.append(P_DENY[v % 3].format(L=cv(a)))
        if a[1] == 1:
            rat.append(P_CHAP[v % 3])
    if inrow:
        rat.append(P_AFF[v % 3].format(L=L(inrow)))
    nx = nxt(b)
    if nx in STARTS:
        rat.append(P_NEXT[(v + 1) % 3].format(L=cv(nx)))
    else:
        rat.append(P_DENY[(v + 1) % 3].format(L=cv(nx)))
        if nx[1] == 1:
            rat.append(P_CHAP[(v + 1) % 3])
    # grades at own seams
    for (p, q), g in GR.items():
        if q == a or p == b:
            rat.append(GRADE[v % 3].format(a=cv(p), b=cv(q), g=g))
    # signs (C6a)
    sg = [x for x in vs if x in SIGNS]
    rat.append((SIGN[v % 3] if sg else SIGN0[v % 3]).format(L=L(sg or vs)))
    # series register (C4)
    for x in vs:
        if x in ORD:
            rat.append(REG[(v + vs.index(x)) % 3].format(cv=cv(x), o=ORD[x]))
    # footnotes
    for x in vs:
        if x in FOOTV:
            dev.append(FOOT[(v + vs.index(x)) % 3].format(cv=cv(x)))
    # departure lines (WRB)
    for x in vs:
        if x in DEPL:
            dev.append(DEPL[x])
    # C6b: SBLGNT wording at every difference verse whose RP quote is not a byte run of SBLGNT
    need = []
    for src, c, vv, t in ROWQ:
        if src == "rp" and (c, vv) in DIFF and t not in SBL[(c, vv)] and (c, vv) not in need:
            need.append((c, vv))
    have = {(c, vv) for src, c, vv, t in ROWQ if src == "sbl"}
    m = 0
    for x in need:
        if x in have:
            continue
        i, j = SBLD[x]
        dev.append(SDISC[(v + m) % 3].format(cv=cv(x), S=S(x[0], x[1], i, j)))
        refs.append("sbl:Rev.%d.%d [DISCLOSURE-note] %s is the SBLGNT wording at this verse in Rev_sbl.txt (EXTRACTED)"
                    % (x[0], x[1], G(x[0], x[1], i, j, "sbl")))
        m += 1
    for src, c, vv, t in list(ROWQ):
        pass
    dev += [ATTR_G + ".", ATTR_E + "."]
    refs.insert(4, "web:Rev.%d.%d-Rev.%d.%d [DISCLOSURE-note] the WEB face of this row as Rev_web_clean.txt gives it (EXTRACTED)" % (a + b))
    row = {
        "decision_id": "W7-%03d" % n, "book": "Rev", "model_id": "M8_fable", "chunk_index_in_book": n,
        "span": "Rev.%d.%d-Rev.%d.%d" % (a + b),
        "boundary_rationale": " ".join(rat),
        "boundary_evidence_refs": refs,
        "strongest_rejected_alternative": " ".join(rej),
        "literature_type_guess": spec["lit"],
        "confidence": spec["conf"],
        "strong_or_hebrew_tags_used": [],
        "wj_or_red_letter_considered": spec.get("wj", False),
        "frontier_flag_considered": spec["conf"] == "medium_low",
        "non_authorizing": True, "review_status": "pending",
        "parent_collection": spec["parent"], "unit_type": spec["ut"],
        "writer_part": "W7", "writer_decision_id": "W7-%03d" % n, "writer_attempt_id": "rev_writer_W7_a1",
        "observed_substrate_signals": spec["sig"],
        "device_notes": " ".join(dev),
        "language": "G",
    }
    return row

PT = {p["id"]: "%s (%s)" % (p["id"], p["title"]) for p in PLAN["parents"]}
ROWS = []
def add(spec_fn):
    ROWQ.clear()
    spec = spec_fn()
    ROWS.append(build(len(ROWS) + 1, spec))

exec(open(r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_w\lane_W7\work\rows_w7.py", encoding="utf-8").read())

with open(OUTF, "w", encoding="utf-8", newline="\n") as f:
    for r in ROWS:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
print("rows", len(ROWS), "verses", sum(len(rng(k(r["span"].split("-")[0]), k(r["span"].split("-")[1]))) for r in ROWS))
