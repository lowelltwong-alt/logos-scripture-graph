"""apply.py: reviewed_rows.jsonl -> rows_fixed.jsonl and FIX_LOG.json.
Greek comes in by placeholder: {q:R11.7:4-6} -> "words" (rp:Mark.11.7); {t:S13.2:13-17} -> words (sbl:Mark.13.2)."""
import json, re, sys, hashlib
from newrows import M1, S1, S2, W1ORDER
from wi import T
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Mark" + "\\"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv\fix" + "\\"
IDX = "chunk_index_in_book"
raw = open(SP + r"review\r1\reviewed_rows.jsonl", "rb").read()
assert b"\r" not in raw and raw.endswith(b"\n")
lines = raw[:-1].split(b"\n"); rows = [json.loads(x) for x in lines]
def dump(r): return json.dumps(r, ensure_ascii=False).encode("utf-8")
assert all(dump(r) == x for r, x in zip(rows, lines)), "serialisation differs"
B = {r["decision_id"]: r for r in rows}; R = {k: json.loads(json.dumps(v)) for k, v in B.items()}
LIST = json.load(open(SP + r"review\r1\FIX_LIST.json", encoding="utf-8"))["items"]
SPLICED = []

def greek(s):
    def f(m):
        style, w, v, a, b = m.groups(); a = int(a); b = int(b or a)
        run = " ".join(T[w, v].split(" ")[a - 1:b]).rstrip(",.;·"); assert run and run in T[w, v], m.group(0)
        SPLICED.append((w, v, run)); tag = "(%s:Mark.%s)" % ("rp" if w == "R" else "sbl", v)
        return {"q": '"%s" %s' % (run, tag), "t": "%s %s" % (run, tag), "b": run}[style]
    s = re.sub(r"\{([qtb]):([RS])(\d+\.\d+):(\d+)(?:-(\d+))?\}", f, s)
    assert "{" not in s and "}" not in s, s
    return s

LOG = {}
def claim(n, rid, *fields, note=None):
    x = LOG.setdefault(n, {"n": n, "status": "done", "rows": {}, "note": ""})
    for f in fields:
        L = x["rows"].setdefault(rid, [])
        if f not in L: L.append(f)
    if note: x["note"] = note

def sub(n, rid, field, old, new):
    """Replace one ASCII-anchored stretch. old is a full string, or (start, end): from start through end, inclusive."""
    ns = n if isinstance(n, (list, tuple)) else [n]; t = R[rid][field]
    if isinstance(old, tuple):
        a, z = old; assert t.count(a) == 1, (rid, field, a, t.count(a)); i = t.index(a); j = t.index(z, i) + len(z)
    else: assert t.count(old) == 1, (rid, field, old, t.count(old)); i = t.index(old); j = i + len(old)
    R[rid][field] = t[:i] + greek(new) + t[j:]
    for k in ns: claim(k, rid, field)

def item(n, rid, field, k, old, new):
    t = R[rid][field][k]; assert t.count(old) == 1, (rid, field, k, t); R[rid][field][k] = t.replace(old, greek(new)); claim(n, rid, field)

DN, BR, RA, RE, SG, WL = "device_notes", "boundary_rationale", "strongest_rejected_alternative", "boundary_evidence_refs", "observed_substrate_signals", "strong_or_hebrew_tags_used"

# ---- 1 and 2: the boundary items
def fill(rid, base, spec):
    r = json.loads(json.dumps(base)); r["decision_id"] = rid
    for f, v in spec.items():
        assert f in r, f; r[f] = [greek(x) for x in v] if isinstance(v, list) else greek(v)
    return r
R["W8-001"] = fill("W8-001", B["W8-001"], M1); ch = [f for f in B["W8-001"] if R["W8-001"][f] != B["W8-001"][f]]
claim(1, "W8-001", *ch); claim(1, "W8-002", *ch, note="W8-002 is merged into W8-001 (11:1-11:11); its true disclosures now stand there.")
del R["W8-002"]
R["W9-014"] = fill("W9-014", B["W9-007"], S2); R["W9-007"] = fill("W9-007", B["W9-007"], S1)
ch7 = [f for f in B["W9-007"] if R["W9-007"][f] != B["W9-007"][f]]; ch14 = ["decision_id"] + [f for f in B["W9-007"] if f not in ("decision_id", IDX) and R["W9-014"][f] != B["W9-007"][f]]
claim(2, "W9-007", *ch7); claim(2, "W9-014", *ch14, note="confidence medium_low by addendum 1 for W9-007; W9-014 stays medium_low. The writer fields of the old row are kept in both rows.")

# ---- 3 to 12
sub(3, "W10-004", DN, ("At 14:14 SBLGNT has the guest room as", "(EXTRACTED)."), 'At 14:14 SBLGNT has the pronoun after the noun for the guest room, {q:S14.14:14-16}, and RP has the noun without it, {q:R14.14:14-15} (EXTRACTED).')
sub(4, "W10-005", DN, ("At 14:20 RP has", "(EXTRACTED)."), 'At 14:20 RP has {q:R14.20:6-9} and SBLGNT {q:S14.20:5-7}, without the preposition (EXTRACTED), and no edge rests on it (INFERRED).')
sub(5, "W1-005", DN, "stands also at 9:31, 10:33 and 14:41 (MEASURED: lexical_layer.py). There it is said", "stands also, among other places, at 9:31, 10:33 and 14:41 (MEASURED: lexical_layer.py). At those three it is said")
sub([6, 39], "W3-008", DN, "stands at 4:35, 6:47, 14:17 and 15:42 in both witnesses (MEASURED: phrase sweep over RP and SBLGNT), and at 6:47 it again sets", "stands at 1:32, 4:35, 6:47, 14:17 and 15:42 in both witnesses, at 1:32 with the connective between its two words, {t:R1.32:1-3} (MEASURED: phrase sweep over RP and SBLGNT); at 6:47 it again sets")
sub(7, "W5-005", DN, "its stem stands in 17 RP and 16 SBLGNT verses, and 8:14 is the latest in both", "its stem stands in 17 RP and 16 SBLGNT verses, a count that takes in the word for a small boat at 3:9, and at 4:36 in RP, and 8:14 is the latest in both")
sub(8, "W1-006", DN, "stands at 1:17 and 1:20 and again at 8:34 (MEASURED: lexical_layer.py).", "stands at 1:17 and 1:20 and again at 8:34, and 8:33 has it in the command to Peter to get behind him (MEASURED: lexical_layer.py).")
sub(9, "W11-007", DN, "of 15:46 returns at 16:1 (MEASURED", "of 15:46 returns in this stretch, 15:42 to 16:20, at 16:1 (MEASURED")
sub(10, "W11-010", RA, "The telling verb (G0518) stands in RP at 16:10 and at 16:13", "In this stretch, 15:42 to 16:20, the telling verb (G0518) stands in RP at 16:10 and at 16:13")
sub(11, "W11-010", RA, "which RP has at 16:12 and at 16:14", "which RP has in this stretch at 16:12 and at 16:14")
sub(12, "W3-002", DN, "is traced to Isaiah (REPORTED), though", "is traced to Isaiah (ASSUMED: background knowledge, no staged source), though")
# ---- 13 to 21
for n, rid, ks in ((13, "W5-003", (10, 11)), (14, "W5-005", (10,)), (15, "W5-006", (11,)), (16, "W5-008", (11, 12))):
    for k in ks: item(n, rid, RE, k, "(REPORTED)", "(REPORTED: the parsed text)")
for n, rid, src in ((17, "W2-008", "word sweep, RP and SBLGNT"), (18, "W2-010", "word sweep, RP and SBLGNT"), (19, "W8-003", "the parsed text"), (20, "W8-005", "the parsed text"), (21, "W8-006", "a phrase sweep over both witnesses")):
    item(n, rid, SG, 2, "(MEASURED)", "(MEASURED: %s)" % src)
# ---- 22 to 40
sub(22, "W7-010", BR, "(rp:Mark.11.1) marks the approach to the city", "(rp:Mark.11.1), where SBLGNT spells the name {t:S11.1:4-5}, marks the approach to the city")
sub(23, "W2-003", BR, "6 occurrences in 3 verses (MEASURED", "6 occurrences in 3 verses in each edition (MEASURED")
sub(24, "W2-005", BR, "3:6 and 15:1, 2 occurrences in Mark (MEASURED", "3:6 and 15:1, 2 occurrences in Mark in each edition (MEASURED")
sub(24, "W2-005", DN, "3:6 and 12:13, 2 occurrences in Mark (MEASURED", "3:6 and 12:13, 2 occurrences in Mark in each edition (MEASURED")
sub(25, "W2-006", BR, "3:7 and 3:8, 2 occurrences in Mark (MEASURED", "3:7 and 3:8, 2 occurrences in Mark in each edition (MEASURED")
sub(26, "W3-002", DN, "occurs in Mark at 4:11 and at no second place (MEASURED", "occurs in Mark at 4:11 and at no second place in either edition (MEASURED")
sub(27, "W3-006", DN, "is found in Mark here and at no second place (MEASURED", "is found in Mark here and at no second place in either edition (MEASURED")
sub(28, "W3-007", DN, "occurs in Mark at 4:34 and at no second place (MEASURED", "occurs in Mark at 4:34 and at no second place in either edition (MEASURED")
sub(29, "W3-011", DN, "stand together at 4:1 and 5:21 (MEASURED", "stand together at 4:1 and 5:21 in both editions (MEASURED")
sub(30, "W3-012", DN, "5:24 and 5:31, 2 occurrences in Mark (MEASURED", "5:24 and 5:31, 2 occurrences in Mark in each edition (MEASURED")
sub(31, "W9-002", DN, "in RP both forms are parsed as present passives of the second person plural (REPORTED: the parsed text), and RP's Mark has the verb again at 13:5 and 13:6", "in both editions the two forms are parsed as present passives of the second person plural (REPORTED: the parsed text), and Mark has the verb again at 13:5 and 13:6 in both")
sub(32, "W10-014", DN, "at 14:68 and twice at 14:72 (MEASURED", "at 14:68 and twice at 14:72, in both editions (MEASURED")
sub(33, "W2-001", BR, "stands at 1:45 and at 2:1 (MEASURED", "stands at 1:45 and at 2:1 in both editions (MEASURED")
sub(34, "W2-002", BR, "stands twice at 2:14 and again at 2:15 (MEASURED", "stands twice at 2:14 and again at 2:15 in both editions (MEASURED")
sub(35, "W6-008", DN, "1CO.8.13", "1 Corinthians 8:13")
sub(36, "W9-008", DN, "1TH.5.3", "1 Thessalonians 5:3")
item(37, "W6-005", SG, 2, "KAI_ELEGEN_AUTOIS at 9:31, continuation of teaching on the road (EXTRACTED: mark_device_inventory.json)", "KAI_ELEGEN_AUTOIS at 9:31 (EXTRACTED: mark_device_inventory.json), the speech frame inside the road journey that begins at 9:30 (INFERRED)")
sub(38, "W3-010", BR, "cast and scene turn together once the herd has gone under at 5:13 (INFERRED)", "with the herd gone under at 5:13, the new subject takes the action from the shore to the town and the fields (INFERRED)")
sub(40, "W9-011", DN, "The phrase for those days stands in both texts at 1:9, 8:1, 13:17 and 13:24, and in RP also at 2:20 (MEASURED: word sweep of RP and SBLGNT); at 1:9 and 8:1 the narrator uses it to start a scene, while at 13:17 it ends a sentence (INFERRED).",
    "The phrase {t:R13.24:2-5} stands in both texts at 1:9, 8:1, 13:17 and 13:24, and in RP also at 2:20 (MEASURED: word sweep of RP and SBLGNT); at 1:9 and 8:1 the narrator uses it to start a scene, while at 13:17 it ends a sentence (INFERRED). In both texts 13:19 names those days in another form, {t:R13.19:3-5}, as the subject of its sentence (EXTRACTED: both texts).")
# ---- 41 to 52: read in divided ways, with no list of who holds what; the wording differs from row to row
sub(41, "W4-001", DN, ("How the brothers and sisters of 6:3", "they move no seam (INFERRED)."), "How the brothers and sisters of 6:3 are related to Jesus is read in divided ways (REPORTED: the strategy): they may be children of Mary, or wider kin (INFERRED). The verse names the brothers, speaks of the sisters, and says no more about the tie (INFERRED). This row takes no side between the two readings, and they move no seam (INFERRED).")
sub(42, "W2-009", DN, ("The warning of 3:28-30 is understood differently", "(REPORTED: general reference knowledge)."), "The warning of 3:28-30 is read in divided ways (REPORTED: the strategy): it may mean the one charge that 3:30 reports, or a settled refusal of which that charge is an instance (INFERRED). 3:30 gives the charge as the reason for the saying (EXTRACTED).")
sub(43, "W2-004", DN, ("How the phrase fits the priest of the older account", "(REPORTED: general reference knowledge)."), "2:26 is read in divided ways (REPORTED: the strategy): {t:R2.26:8} with the priest's name may give the time of the act, or the part of the account that is about him (INFERRED). The same word fits the second sense at 12:26, {t:R12.26:13-15}, of the bush, where it tells which part of the book is meant (INFERRED).")
sub(44, "W7-001", DN, ("Traditions differ on what 10:2-12 rules", "(ASSUMED: background knowledge, no staged source)."), "What 10:2-12 rules about divorce and remarriage is read in divided ways (REPORTED: the strategy).")
sub(45, "W7-002", DN, ("The disputed teaching of 10:2-12 is shared", "takes no side (INFERRED)."), "The teaching of 10:2-12, which this row shares with 10:1-9, is read in divided ways (REPORTED: the strategy); the split at 10:10 takes no side, adopts no reading and rests on none (INFERRED).")
sub(46, "W7-009", DN, ("The saying of 10:45 is read in divided ways across traditions", "(ASSUMED: background knowledge, no staged source)."), "The saying of 10:45 is read in divided ways (REPORTED: the strategy): the ransom may be a price given in the place of many, a deliverance won for them, or chiefly the pattern of service that 10:43-44 asks for (INFERRED).")
sub(47, "W9-012", DN, ("Which generation 13:30 means", "no edge depends on it (INFERRED)."), "The verse itself does not settle which generation 13:30 means, or what the things it speaks of are (INFERRED); nothing here decides it, and no edge depends on it (INFERRED).")
sub(48, "W9-013", DN, ("is a divided question: readers in", "(ASSUMED: background knowledge, no staged source);"), "is a divided question (REPORTED: the strategy);")
sub(49, "W10-006", DN, ("The words over the bread and cup, 14:22-24", "This row adopts no account, and its edges do not depend on one (INFERRED)."), "The words over the bread and the cup, 14:22-24, are read in divided ways (REPORTED: the strategy). This row adopts no reading of them, and its edges do not depend on one (INFERRED).")
sub(50, "W11-004", DN, "is a matter of reception and is left open (REPORTED: the strategy).", "is left open here (REPORTED: the strategy), and neither edge turns on the answer (INFERRED).")
sub(51, "W11-009", DN, "Different traditions judge the passage's standing differently, and no judgement is made here (REPORTED: the strategy).", "The passage's standing is judged in divided ways, and no judgement is made here (REPORTED: the strategy).")
sub(52, "W11-011", DN, "are read in divided ways by different traditions, and no reading is chosen here (REPORTED: the strategy).", "are read in divided ways, and no reading is chosen here (REPORTED: the strategy); neither edge rests on how they are read (INFERRED).")
# ---- 53 to 71: the word lists, taken from should_stand
for it in LIST:
    if it["finding"] == "word list":
        rid = it["rows"][0]; new = re.findall(r"G\d{4}", it["should_stand"]); old = B[rid][WL]
        assert re.findall(r"G\d{4}", it["wrong"]) == old, rid; assert sorted(new) == new and set(old) < set(new), rid
        assert set(new) - set(old) == set(re.findall(r"G\d{4}", it["evidence"])), rid
        R[rid][WL] = new; claim(it["n"], rid, WL)
if "G1909" not in R["W2-004"][WL]: R["W2-004"][WL] = R["W2-004"][WL] + ["G1909"]; claim(43, "W2-004", WL, note="G1909 is added to the word list because the new sentence leans on that word at 2:26 and 12:26.")
LOG[5]["note"] = "The next sentence now opens 'At those three', so that it speaks of the three places named and not of every place."

# ---- write
order = []
for r in rows:
    k = r["decision_id"]
    if k == "W8-002": continue
    order.append(k)
    if k == "W9-007": order.append("W9-014")
out = []; same = 0
for i, k in enumerate(order, 1):
    r = R[k]; r[IDX] = i
    if k in B and r == B[k]: out.append(lines[[x["decision_id"] for x in rows].index(k)]); same += 1
    else: out.append(dump(r))
data = b"\n".join(out) + b"\n"; open(OUT + "rows_fixed.jsonl", "wb").write(data)
log = {"items": [LOG[n] for n in sorted(LOG)]}; lb = (json.dumps(log, ensure_ascii=False, indent=1) + "\n").encode("utf-8"); open(OUT + "FIX_LOG.json", "wb").write(lb)
open("spliced.json", "wb").write(json.dumps(SPLICED, ensure_ascii=False).encode("utf-8"))
content = [k for k in order if k not in B or {f: v for f, v in R[k].items() if f != IDX} != {f: v for f, v in B[k].items() if f != IDX}]
print(len(order), "rows;", same, "byte-same lines;", len(content), "content rows;", len(LOG), "items answered; missing", [i["n"] for i in LIST if i["n"] not in LOG])
print("CHANGED", " ".join(content)); print("rows", hashlib.sha256(data).hexdigest()); print("log ", hashlib.sha256(lb).hexdigest())
