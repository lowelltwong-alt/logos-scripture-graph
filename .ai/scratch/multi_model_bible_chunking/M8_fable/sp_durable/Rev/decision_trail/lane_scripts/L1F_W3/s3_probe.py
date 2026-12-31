# L1F W3 lane script 3: targeted probes (extract parses, strategy sentences, uniqueness of planned anchors).
import importlib.util, json, re, sys

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W3\work"
BK = SP + "\\Rev"
spec = importlib.util.spec_from_file_location("rev_lib", BK + r"\tools\rev_lib.py")
rev_lib = importlib.util.module_from_spec(spec)
sys.modules["rev_lib"] = rev_lib
spec.loader.exec_module(rev_lib)
skel = getattr(rev_lib, "skeleton", None) or sys.modules["greek_lib"].skeleton

def read_tsv(p):
    d = {}
    for line in open(p, encoding="utf-8", newline="").read().split("\n"):
        if line:
            ref, text = line.split("\t", 1)
            m = re.match(r"Rev\.(\d+)\.(\d+)$", ref)
            d[(int(m[1]), int(m[2]))] = text
    return d
RP = read_tsv(BK + r"\Rev_rp.txt")

print("== extract: verb parses")
want = {("rp", "Rev.4.8"), ("rp", "Rev.4.9"), ("sbl", "Rev.4.9"), ("rp", "Rev.4.10"), ("rp", "Rev.5.8"), ("rp", "Rev.5.9"), ("rp", "Rev.5.14"), ("rp", "Rev.5.10")}
with open(BK + r"\review\extracts\W3_word_study.v1.jsonl", encoding="utf-8") as f:
    for n, line in enumerate(f, 1):
        if n == 1 or not line.strip():
            continue
        o = json.loads(line)
        if "ref" not in o or (o.get("witness"), o.get("ref")) not in want:
            continue
        pc = o.get("parse_code") or {}
        pd = o.get("parse_decoded") or {}
        val = pd.get("value") or {}
        pos = str(val.get("part_of_speech", ""))
        code = str(pc.get("value", ""))
        if "erb" in pos or code.startswith("V"):
            print("  line %d id=%s token=%s code=%s (%s, %s) decoded=%s (%s, %s)" % (
                n, o["id"], o["token"], code, pc.get("tier"), pc.get("src"),
                pd.get("summary") or json.dumps(val, ensure_ascii=False), pd.get("tier"), pd.get("src")))

print("== RP 4:1-5:14 skeleton tokens beginning iota-eta-sigma (the name Jesus), and chi-rho-iota-sigma-tau")
hits = []
for cv, t in sorted(RP.items()):
    if (4, 1) <= cv <= (5, 14):
        for tok in skel(t).split():
            if tok.startswith("\u03b9\u03b7\u03c3") or tok.startswith("\u03c7\u03c1\u03b9\u03c3\u03c4"):
                hits.append((cv, tok))
print("  hits:", hits)

print("== strategy sentences")
lines = open(BK + r"\book_strategy_Rev.md", encoding="utf-8").read().split("\n")
for i, l in enumerate(lines, 1):
    for needle in ("straddl", "A hymn is a row of its own only when", "A hymn stays in the row of the scene it answers", "Length and balance are never reasons", "chapter and verse numbers", "identify none with a person"):
        k = l.find(needle)
        if k >= 0:
            a = l.rfind(". ", 0, k) + 2 if l.rfind(". ", 0, k) >= 0 else 0
            b = l.find(". ", k)
            b = len(l) if b < 0 else b + 1
            print("  line %d [%s]: %s" % (i, needle, l[a:b][:330]))

print("== uniqueness of planned anchors")
rows = {}
for l in open(WORK + r"\W3_rows.jsonl", encoding="utf-8").read().split("\n"):
    if l.strip():
        r = json.loads(l)
        rows[r["decision_id"]] = r
inv = json.load(open(BK + r"\rev_device_inventory.json", encoding="utf-8"))
att = inv["attribution"]
PLAN = [
    ("W3-001", "device_notes", "end with the verse, where a narrative verb in the first person follows,"),
    ("W3-001", "device_notes", "(rp:Rev.4.2) (INFERRED). The creatures speak after"),
    ("W3-001", "strongest_rejected_alternative", " Such a row would hold the whole of chapter 4, which cap_sweep.py treats as a whole-chapter fallback unit capped below medium (EXTRACTED), so it would claim no more than this row (INFERRED)."),
    ("W3-002", "boundary_rationale", "Under \u00a76 of book_strategy_Rev.md a hymn with its introduction may stand as a row when a narrative verb closes the scene after it, as"),
    ("W3-002", "boundary_rationale", "(rp:Rev.5.1) does (EXTRACTED). Confidence is"),
    ("W3-002", "strongest_rejected_alternative", "lets a hymn with its introduction stand as a row when a narrative verb closes the scene after it, as"),
    ("W3-002", "strongest_rejected_alternative", "(rp:Rev.5.1) does (EXTRACTED). A rival opening at 4:10"),
    ("W3-002", "strongest_rejected_alternative", "under book_strategy_Rev.md \u00a75 (EXTRACTED)"),
    ("W3-003", "device_notes", "since the Lamb speaks no words in 5:6-5:10"),
    ("W3-004", "strongest_rejected_alternative", " Such a row would hold the whole of chapter 5, which cap_sweep.py treats as a whole-chapter fallback unit capped below medium (EXTRACTED), so it would claim no more than this row (INFERRED)."),
]
for rid, f, s in PLAN:
    print("  %s %s count=%d :: %s" % (rid, f, rows[rid][f].count(s), s[:70]))
for rid, r in rows.items():
    dn = r["device_notes"]
    print("  %s attribution greek in notes: %s english: %s head: %s" % (rid, att["greek"] in dn, att["english"] in dn, dn.startswith(att["greek"] + " " + att["english"])))
    print("     WJ sentence:", re.search(r"Words-of-Jesus layer:[^.]*\.", dn).group(0)[:260])
