"""build.py: carries out the 20 orders of ruling_PB_W5.json on the landed W5 rows.

Replacement strings are cut out of the ruling's own order text (never typed here). Every other Greek string is
sliced by word index from Rev_rp.txt or Rev_sbl.txt. Each order's facts are tested before it is applied; a failed
test stops the build.
"""
import copy, hashlib, json, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = SP + "\\Rev\\"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_FIXUP_W5"
W = OUT + "\\work\\"
def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()
def put(p, t):
    open(p, "wb").write(t.encode("utf-8"))
def load(p):
    d = {}
    for l in open(R + p, encoding="utf-8"):
        if "\t" in l:
            a, b = l.rstrip("\n").split("\t", 1)
            d[a] = b
    return d
rp, sbl = load("Rev_rp.txt"), load("Rev_sbl.txt")
def S(face, ref, i, j):
    """Words i..j (1-based, inclusive; negative counts from the end) of a verse line, trailing stop removed."""
    t = {"rp": rp, "sbl": sbl}[face]["Rev." + ref]
    m = list(re.finditer(r"\S+", t))
    a = m[i - 1 if i > 0 else i].start()
    b = m[j - 1 if j > 0 else j].end()
    s = re.sub(r"[,.;\u00b7\u0387\u037e:]+$", "", t[a:b])
    assert s in t
    return s
def Q(face, ref, i, j):
    return f"{S(face, ref, i, j)} ({face}:Rev.{ref})"

raw = open(W + "landed_W5_rows.jsonl", "rb").read()
assert hashlib.sha256(raw).hexdigest() == "f560e0294099c67ca861ccc10261d06b06870ee8fd87fba24cb07a005d73e115"
lines = raw.decode("utf-8").split("\n")
assert lines[-1] == "" and len(lines) == 14
landed = [json.loads(l) for l in lines[:-1]]
assert all(json.dumps(r, ensure_ascii=False) == l for r, l in zip(landed, lines)), "serialisation is not the default"
L = {r["decision_id"]: r for r in landed}
rul_p = SP + r"\Rev\review\landed\ruling_PB_W5.json"
O = {o["id"]: o for o in json.load(open(rul_p, encoding="utf-8"))["fixup_orders"]}
inv = json.load(open(R + "rev_device_inventory.json", encoding="utf-8"))
csc = inv["citation_sweep_constants"]
pm = json.load(open(R + "pmarks_Rev.json", encoding="utf-8"))
plan = json.load(open(R + "strategy_plan_Rev.json", encoding="utf-8"))
strat = open(R + "book_strategy_Rev.md", encoding="utf-8").read()
webtxt = open(R + "Rev_web_clean.txt", encoding="utf-8").read()
dep = [x for x in json.load(open(R + "rev_web_departures.v1.json", encoding="utf-8"))["departure_list"] if x["ref"] == "Rev.8.7"][0]["disclosure_line"]
meas = json.load(open(W + "fixup_w5_measure.out.json", encoding="utf-8"))
def fam(c, v):
    return sorted(k[:-6] for k, x in csc.items() if k.endswith("_PAIRS") and isinstance(x, list) and [c, v] in x)
role = csc["family_role"]
pil = pm["rp_paragraph_starts"]
quoted = {k: re.findall(r'"([^"]*)"', o["order"]) for k, o in O.items()}

W_rows = {k: copy.deepcopy(v) for k, v in L.items()}
changes, items = [], []
open(W + "items.jsonl", "wb").close()
order_ids = [f"FX-W5-{n:02d}" for n in range(1, 21)]
def save(oid, what, evidence):
    items.append(oid)
    with open(W + "items.jsonl", "ab") as f:
        f.write((json.dumps({"order": oid, "judged": "carried out", "what": what, "evidence": evidence}, ensure_ascii=False) + "\n").encode("utf-8"))
    nxt = order_ids[order_ids.index(oid) + 1] if oid != order_ids[-1] else "DONE"
    put(W + "cursor.json", json.dumps({"next": nxt, "saved": len(items)}))
def swap(oid, field, before, after, tier, evidence, idx=None, kind="replace"):
    """kind replace: before -> after. kind add: 'after' already holds the kept span and the added words."""
    r = W_rows[O[oid]["row_id"]]
    assert field in O[oid]["fields"], (oid, field)
    v = r[field] if idx is None else r[field][idx]
    assert v.count(before) == 1, (oid, field, v.count(before))
    n = v.replace(before, after)
    if idx is None:
        r[field] = n
    else:
        r[field][idx] = n
    changes.append({"row_id": O[oid]["row_id"], "field": field, "order": oid, "before": before, "after": after, "tier": tier,
                    "evidence": evidence, "span": r["span"]})

# ---------------------------------------------------------------- FX-W5-01 and FX-W5-02: the split
old = L["W5-001"]
assert meas["rp_no_noun_after_ordinal"] == ["8:7"] == meas["sbl_no_noun_after_ordinal"]
assert meas["rp_noun_after_ordinal"] == ["8:8", "8:10", "8:12", "9:1", "9:13", "11:15"] == meas["sbl_noun_after_ordinal"]
assert fam(8, 6) == [] and fam(8, 7) == ["TRUMPET"] and fam(8, 5) == ["THEOPHANY_CATALOGUE"] and "TRUMPET" in fam(8, 8)
assert "8:7" in plan["cal_no_onset"]["verses_web"] and "8:6" not in plan["cal_no_onset"]["verses_web"]
assert all(x in pil for x in ("Rev.8.6", "Rev.8.7", "Rev.8.8"))
assert "Rev.8.6" in pm["sbl_variant_sites"] and "Rev.8.7" not in pm["sbl_variant_sites"]
assert "Rev.8.7" in pm["web_footnote_verses"]
assert "2. A septet formula opens a septet-member ROW." in strat and "the first four trumpets in 8:7-8:12" in strat
assert "A one-verse member row (8:7, 8:12, 16:2 and 16:3 are the candidates)" in strat
assert "the candidates this record expects are 8:1, 11:14, 11:19, 15:1 and 22:21" in strat
assert "rival: 8:2-8:6 continuous, the altar scene inside it" in strat and "closing-side texture at 8:5" in strat
assert "A row never straddles a parent seam." in strat and "A septet member is by default one row" in strat
assert any(p["start"] == "8:6" for p in plan["parents"])
w4 = [json.loads(l) for l in open(SP + r"\Rev\writer_landed\W4\W4_rows.jsonl", encoding="utf-8")][10]
assert w4["span"] == "Rev.8.2-Rev.8.5" and "8:2-8:6" in w4["strongest_rejected_alternative"] and "the strongest reading against this close" in w4["strongest_rejected_alternative"]
CAT = S("rp", "8.5", 20, 28)
SEV = S("rp", "8.6", 1, 9)
RDY, RDYS = S("rp", "8.6", 10, 13), S("sbl", "8.6", 10, 13)
F1, F2 = S("rp", "8.7", 1, 4), S("rp", "8.8", 1, 5)
END7 = S("rp", "8.7", -5, -1)
GR = "Greek witnesses: " + inv["attribution"]["greek"].split("Greek witnesses: ")[-1] if isinstance(inv["attribution"], dict) and "greek" in inv["attribution"] else None
tail = old["device_notes"][old["device_notes"].index("Greek witnesses: Robinson-Pierpont"):]
gline = tail[:tail.index("World English Bible (WEB);")].rstrip()
wline = tail[tail.index("World English Bible (WEB);"):]

A = copy.deepcopy(old)
A["span"] = "Rev.8.6-Rev.8.6"
A["boundary_rationale"] = (
    f"Onset, far side: in Rev_rp.txt 8:5 ends on the storm catalogue {CAT} (rp:Rev.8.5), filed as THEOPHANY_CATALOGUE in rev_device_inventory.json (EXTRACTED). "
    "book_strategy_Rev.md counts that catalogue as closing-side texture at 8:5 (EXTRACTED). "
    "The row that ends there, 8:2-8:5 in W4_rows.jsonl, closes on the same words and names 8:2-8:6 as the strongest reading against its close (EXTRACTED). "
    f"Onset, near side: 8:6 begins {SEV} (rp:Rev.8.6) in Rev_rp.txt (EXTRACTED). "
    f"The subject passes from the one angel at the altar to the seven, whom 8:2 brought in with {Q('rp', '8.2', 1, 5)} and furnished with trumpets in {Q('rp', '8.2', 11, 15)} (INFERRED). "
    "rev_device_inventory.json records no device family at 8:6 (EXTRACTED). "
    "So the onset rests on the finished act at the altar, the catalogue that ends it and the change of participants (INFERRED). "
    "The seam 8:5/8:6 is graded C in book_strategy_Rev.md, and its recorded rival keeps 8:2-8:6 continuous with the altar scene inside it (EXTRACTED). "
    "That rival is weighed and held open: the return of the angels and trumpets of 8:2 at 8:6 is its best evidence, against the ending that 8:5 gives the altar act (INFERRED). "
    f"Close, near side: 8:6 ends on the readiness {RDY} (rp:Rev.8.6), where SBLGNT reads {RDYS} (sbl:Rev.8.6), as Rev_rp.txt and Rev_sbl.txt print them (EXTRACTED). "
    "The verse tells that act whole, with its purpose (INFERRED). It tells no sounding (INFERRED). "
    f"Close, far side: 8:7 opens {F1} (rp:Rev.8.7), TRUMPET in rev_device_inventory.json, with the ordinal {Q('rp', '8.7', 3, 3)} (EXTRACTED). "
    "book_strategy_Rev.md rules that a septet formula opens a septet-member row (EXTRACTED). "
    "At 8:7 the subject narrows from the seven together to one of them (INFERRED). "
    "8:6 stands outside the one-verse candidates that book_strategy_Rev.md lists (EXTRACTED). "
    "It still stands as a one-verse row because each face has a warrant of its own, the change of participants after the altar act and the numbered formula of 8:7 (INFERRED). "
    "Confidence is held below medium because the onset has the C-graded seam with a live rival and the close parts a readiness from the sounding it prepares (INFERRED)."
)
A["boundary_evidence_refs"] = [
    "web:Rev.8.6-Rev.8.6 [ANCHOR] this row's span on the WEB face (INFERRED)",
    f"rp:Rev.8.5 [WARRANT-onset:far] {CAT} ends the verse, the THEOPHANY_CATALOGUE hit in rev_device_inventory.json (EXTRACTED)",
    f"rp:Rev.8.6 [WARRANT-onset:near] {SEV} takes up the seven angels of 8:2, sliced from Rev_rp.txt (EXTRACTED)",
    f"rp:Rev.8.2 [QUOTE] {S('rp', '8.2', 1, 5)} and {S('rp', '8.2', 11, 15)}, sliced from Rev_rp.txt (EXTRACTED)",
    f"rp:Rev.8.6 [WARRANT-close:near] {RDY} ends the verse, sliced from Rev_rp.txt (EXTRACTED)",
    f"sbl:Rev.8.6 [DISCLOSURE-note] {RDYS}, sliced from Rev_sbl.txt (EXTRACTED)",
    f"rp:Rev.8.7 [WARRANT-close:far] TRUMPET with its ordinal, {F1}, in rev_device_inventory.json (EXTRACTED)",
    "web:Rev.8.2-Rev.8.6 [DISCLOSURE-note] the recorded rival that keeps the altar scene inside one span (INFERRED)",
    f"rp:Rev.8.7 [DISCLOSURE-note] the ground of the rival 8:6-8:7, {S('rp', '8.7', 2, 3)} with no noun after the ordinal, by fixup_w5_measure.py (MEASURED)",
]
A["strongest_rejected_alternative"] = (
    "Rival one: 8:2-8:6 continuous with the altar scene inside it, the rival book_strategy_Rev.md records for the seam 8:5/8:6 (EXTRACTED). "
    "Its ground is that the seven angels and the trumpets given them at 8:2 stand again at 8:6 (INFERRED). "
    "strategy_plan_Rev.json starts a parent at 8:6, and book_strategy_Rev.md lets no row straddle a parent seam (EXTRACTED). "
    "On the bytes it is set aside because the altar act ends at 8:5 on the catalogue and other participants act at 8:6, and it stays the strongest reading against this onset (INFERRED). "
    f"Rival two: 8:6-8:7, the readiness joined to the opening sounding, since {Q('rp', '8.6', 12, 13)} looks to that sounding (INFERRED). fixup_w5_measure.py finds no noun after the ordinal at 8:7 (MEASURED). "
    "It is set aside because it would hide the numbered formula of 8:7 inside a row that opens on another act (INFERRED). "
    "Rival three: 8:6-8:12, the readiness heading one row for the four soundings (INFERRED). "
    "It is set aside for the same reason, four numbered formulas standing inside it (INFERRED)."
)
A["literature_type_guess"] = "vision report: the seven trumpets made ready"
A["unit_type"] = "vision_report"
A["observed_substrate_signals"] = ["THEOPHANY_CATALOGUE 8:5", "TRUMPET 8:7", "RP pilcrow 8:6", "RP pilcrow 8:7", "SBLGNT sign 8:6"]
A["device_notes"] = (
    "SBLGNT sign verses in this span: 8:6 (EXTRACTED), from the sbl_variant_sites list in pmarks_Rev.json. "
    f"At that sign RP prints {Q('rp', '8.6', 11, 11)} and SBLGNT {Q('sbl', '8.6', 11, 11)}, as Rev_rp.txt and Rev_sbl.txt have them (EXTRACTED). "
    "Neither seam of this row rests on that word (INFERRED). "
    "pmarks_Rev.json gives RP a pilcrow at 8:6 (EXTRACTED). "
    "That pilcrow at 8:6 informs the onset drawn here and decides nothing by itself (INFERRED). "
    "pmarks_Rev.json gives RP a pilcrow at 8:7, the verse after this row (EXTRACTED). "
    "The pilcrow at 8:7 informs the close and agrees with the numbered formula there (INFERRED). "
    "The unit type chosen here is ASSUMED, since no type in the list of book_strategy_Rev.md is made for a readiness verse (ASSUMED). "
    "The vision report type is taken because the seven angels came in under the seeing verb of 8:2 (ASSUMED). "
    "8:6 itself has no first-person seeing verb (INFERRED). "
    "Question for Fable's end review: whether 8:6 stands alone, closes 8:2-8:6, goes with 8:7, or heads one row for the four soundings (INFERRED). "
    + gline
)

B = copy.deepcopy(old)
B["span"] = "Rev.8.7-Rev.8.7"
B["boundary_rationale"] = (
    f"Onset, far side: 8:6 ends on the readiness of the seven, {RDY} (rp:Rev.8.6), where SBLGNT reads {RDYS} (sbl:Rev.8.6), as Rev_rp.txt and Rev_sbl.txt print them (EXTRACTED). "
    "That act is complete in 8:6, its purpose clause naming what it is for (INFERRED). "
    f"Onset, near side: 8:7 opens {F1} (rp:Rev.8.7), which rev_device_inventory.json lists under TRUMPET (EXTRACTED). "
    f"The subject turns from the seven together to one of them, whom the text numbers {Q('rp', '8.7', 3, 3)} (INFERRED). "
    "book_strategy_Rev.md rules that a septet formula opens a septet-member row, and it names 8:7 among its one-verse member candidates (EXTRACTED). "
    "rev_device_inventory.json records no closing family at 8:6 (EXTRACTED). "
    "The closure that the onset rule of book_strategy_Rev.md asks for is the finished act of 8:6 and the change of participant (INFERRED). "
    "What the formula governs runs through the verse: the hail and the fire, then the earth, the trees and the grass that burn (INFERRED). "
    f"Close, near side: 8:7 ends on {END7} (rp:Rev.8.7) in Rev_rp.txt (EXTRACTED). "
    "fixup_w5_measure.py finds that last verb three times in the verse, in RP and in SBLGNT (MEASURED). "
    f"Close, far side: 8:8 opens {F2} (rp:Rev.8.8), a TRUMPET verse with its ordinal in rev_device_inventory.json (EXTRACTED). "
    "This is a one-verse row because its own numbered formula opens it and the next numbered formula follows it (INFERRED). "
    "Confidence is held below medium because the ordinal at 8:7, with no noun beside it, keeps a tie to 8:6 and leaves the join a live rival (INFERRED)."
)
B["boundary_evidence_refs"] = [
    "web:Rev.8.7-Rev.8.7 [ANCHOR] this row's span on the WEB face (INFERRED)",
    f"rp:Rev.8.6 [WARRANT-onset:far] {RDY} ends the verse of readiness, sliced from Rev_rp.txt (EXTRACTED)",
    f"sbl:Rev.8.6 [DISCLOSURE-note] {RDYS}, sliced from Rev_sbl.txt (EXTRACTED)",
    f"rp:Rev.8.7 [WARRANT-onset:near] TRUMPET with its ordinal, {F1}, in rev_device_inventory.json (EXTRACTED)",
    f"rp:Rev.8.7 [WARRANT-close:near] {END7} ends the verse, sliced from Rev_rp.txt (EXTRACTED)",
    f"rp:Rev.8.8 [WARRANT-close:far] TRUMPET with its ordinal, {F2}, in rev_device_inventory.json (EXTRACTED)",
    "web:Rev.8.7 [DISCLOSURE-note] WEB departure at 8:7 in rev_web_departures.v1.json and a WEB footnote site in pmarks_Rev.json (EXTRACTED)",
    f"rp:Rev.8.7 [DISCLOSURE-note] {S('rp', '8.7', 2, 3)} has no noun after the ordinal, where the six other TRUMPET verses have one, by fixup_w5_measure.py: the ground of the rival 8:6-8:7 (MEASURED)",
    "web:Rev.8.7-Rev.8.12 [DISCLOSURE-note] the grouped rival that takes the four soundings as one row (INFERRED)",
]
B["strongest_rejected_alternative"] = (
    "Rival one: 8:6-8:7 as one row, the readiness and the sounding it prepares (INFERRED). "
    f"Across the seven TRUMPET verses fixup_w5_measure.py finds the noun {Q('rp', '8.8', 4, 4)} right after the ordinal at six, 8:8, 8:10, 8:12, 9:1, 9:13 and 11:15, and not at 8:7, in RP and in SBLGNT alike (MEASURED). "
    f"So {F1} (rp:Rev.8.7) can be read as leaning on {Q('rp', '8.6', 4, 4)} of 8:6, and its verb as answering {Q('rp', '8.6', 12, 13)} there (INFERRED). "
    "8:6 stands outside the one-verse candidates that book_strategy_Rev.md lists (EXTRACTED). That too favours the join (INFERRED). "
    "It is set aside because the ordinal and the TRUMPET formula stand at 8:7, and a row opening on 8:6 would hide this member's head (INFERRED). "
    "The missing noun shows that the wording of 8:7 leans on 8:6, and the two verses still tell two acts (INFERRED). "
    "Rival two: 8:7-8:12 as one row, the four soundings told in one repeated formula ahead of 8:13 (INFERRED). "
    "book_strategy_Rev.md names that grouping as the rival a writer weighs, and it makes one row the default for a septet member (EXTRACTED). "
    "The grouping is set aside because each of the four soundings has an ordinal of its own and strikes an object of its own (INFERRED)."
)
B["literature_type_guess"] = "septet member: the first trumpet"
B["unit_type"] = "septet_member"
B["observed_substrate_signals"] = ["TRUMPET 8:7", "TRUMPET 8:8", "RP pilcrow 8:7", "RP pilcrow 8:8", "WEB departure 8:7"]
assert dep in old["device_notes"] and dep.endswith(O["FX-W5-02"]["exact_spans"][0])
add02 = quoted["FX-W5-02"][0]
B["device_notes"] = (
    "pmarks_Rev.json lists no SBL sign at 8:7 (EXTRACTED). "
    "pmarks_Rev.json gives RP a pilcrow at 8:7 (EXTRACTED). "
    "The pilcrow at 8:7 informs this onset and stands with the numbered formula, deciding nothing alone (INFERRED). "
    "pmarks_Rev.json gives RP a pilcrow at 8:8 (EXTRACTED). "
    "The pilcrow at 8:8 informs the close and agrees with the numbered formula there (INFERRED). "
    f"In the series register, section 5 of book_strategy_Rev.md, 8:7 is a trumpet verse, and the text numbers its sounding {Q('rp', '8.7', 2, 3)} (EXTRACTED). "
    + dep + " " + add02 + " "
    "pmarks_Rev.json lists 8:7 among its WEB footnote verses (EXTRACTED). "
    "This row takes no evidence from that footnote (INFERRED). "
    "Question for Fable's end review: whether 8:7 stands alone, takes 8:6 with it, or goes into one row for the four soundings (INFERRED). "
    + gline + " " + wline
)
ev01 = ("work/fixup_w5_measure.py on Rev_rp.txt, Rev_sbl.txt, rev_device_inventory.json, pmarks_Rev.json: noun after the ordinal at 8:8 8:10 8:12 9:1 9:13 11:15 and "
        "not at 8:7, RP and SBLGNT; no *_PAIRS family at 8:6, TRUMPET at 8:7; RP pilcrows 8:6 8:7 8:8; SBLGNT sign at 8:6 and none at 8:7. "
        "work/build.py asserts on strategy section 2 ruling 2, section 5 P16, section 6, plan cal_no_onset (8:7 in, 8:6 out) and W4_rows.jsonl line 11: all hold")
tiers01 = {"span": "EXTRACTED", "boundary_rationale": "INFERRED", "boundary_evidence_refs": "EXTRACTED", "strongest_rejected_alternative": "MEASURED",
           "literature_type_guess": "INFERRED", "unit_type": "INFERRED", "observed_substrate_signals": "EXTRACTED", "device_notes": "EXTRACTED"}
for new in (A, B):
    for f in O["FX-W5-01"]["fields"]:
        changes.append({"row_id": "W5-001", "field": f, "order": "FX-W5-01", "before": old[f], "after": new[f], "tier": tiers01[f], "evidence": ev01, "span": new["span"]})
save("FX-W5-01", "row split into 8:6 and 8:7, eight named fields rewritten in each", ev01)
ev02 = "work/build.py: disclosure_line of rev_web_departures.v1.json Rev.8.7 stands byte for byte in the 8:7 row, the added sentence directly after it"
assert dep + " " + add02 in B["device_notes"]
changes.append({"row_id": "W5-001", "field": "device_notes", "order": "FX-W5-02", "before": dep, "after": dep + " " + add02, "tier": "EXTRACTED", "evidence": ev02, "span": B["span"]})
save("FX-W5-02", "sentence added after the departure line in the 8:7 row", ev02)

# ---------------------------------------------------------------- FX-W5-03 to FX-W5-06
first = [x for x in pil if x.endswith(".1")]
assert len(pil) == 65 and first == [] and "Rev.9.1" not in pil and "Rev.8.13" in pil and "Rev.9.13" in pil
ev9 = "work/build.py on pmarks_Rev.json rp_paragraph_starts: 65 entries, 0 at a chapter's first verse; Rev.8.13 and Rev.9.13 in it, Rev.9.1 not"
e = O["FX-W5-03"]["exact_spans"]
swap("FX-W5-03", "device_notes", e[0], quoted["FX-W5-03"][0], "EXTRACTED", ev9)
swap("FX-W5-03", "device_notes", e[1], "", "INFERRED", ev9 + "; the question now ends as the order words it")
assert quoted["FX-W5-03"][1] in W_rows["W5-005"]["device_notes"]
save("FX-W5-03", "two spans", ev9)
e = O["FX-W5-04"]["exact_spans"]
swap("FX-W5-04", "strongest_rejected_alternative", e[0], quoted["FX-W5-04"][0], "INFERRED", ev9)
swap("FX-W5-04", "strongest_rejected_alternative", e[1], e[1] + " " + quoted["FX-W5-04"][1], "INFERRED", ev9)
save("FX-W5-04", "one span replaced, one sentence added", ev9)
assert "TRUMPET" in fam(9, 1) and "VISION" in fam(9, 1)
ev = f"work/build.py on rev_device_inventory.json: families at 9:1 are {', '.join(fam(9, 1))}; the file carries no verb or subject label"
swap("FX-W5-05", "boundary_rationale", O["FX-W5-05"]["exact_spans"][0], quoted["FX-W5-05"][0], "INFERRED", ev)
save("FX-W5-05", "label parted from the listing", ev)
swap("FX-W5-06", "device_notes", O["FX-W5-06"]["exact_spans"][0], quoted["FX-W5-06"][0], "INFERRED", ev9)
save("FX-W5-06", "one span", ev9)

# ---------------------------------------------------------------- FX-W5-07 to FX-W5-13
on = {f"9:{v}": [x for x in fam(9, v) if role.get(x) == "onset_candidate"] for v in range(2, 12)}
assert not any(on.values()) and "KAI_EDOTHE" in fam(9, 3) and "KAI_EDOTHE" in fam(9, 5) and role["KAI_EDOTHE"] == "evidence"
ev = "work/build.py on rev_device_inventory.json: KAI_EDOTHE (role evidence) at 9:3 and 9:5; no onset_candidate family at any of 9:2 to 9:11"
swap("FX-W5-07", "boundary_rationale", O["FX-W5-07"]["exact_spans"][0], quoted["FX-W5-07"][0], "EXTRACTED", ev)
save("FX-W5-07", "one word added", ev)
assert fam(9, 7) == [] and "it is the last verse of its row and of its parent" in strat
ev = "work/build.py: no *_PAIRS family at 9:7; book_strategy_Rev.md section 2 ruling 4 (9:12 closes its parent) and section 6 (11:14 listed, 9:12 not)"
for k in (0, 1):
    swap("FX-W5-08", "strongest_rejected_alternative", O["FX-W5-08"]["exact_spans"][k], quoted["FX-W5-08"][k], "INFERRED", ev)
save("FX-W5-08", "two judgments parted from file facts", ev)
g = re.findall(r"rp:Rev\.9\.20|sbl:Rev\.9\.20", quoted["FX-W5-09"][0])
a, b = S("rp", "9.20", 13, 14), S("sbl", "9.20", 13, 14)
assert a in quoted["FX-W5-09"][0] and b in quoted["FX-W5-09"][0] and len(g) == 2
ev = "work/build.py: words 13-14 (counted from 1) of Rev.9.20 sliced from Rev_rp.txt and from Rev_sbl.txt equal the order's two Greek strings"
swap("FX-W5-09", "boundary_rationale", O["FX-W5-09"]["exact_spans"][0], quoted["FX-W5-09"][0], "EXTRACTED", ev)
save("FX-W5-09", "the refusal quoted with its negative, SBLGNT beside it", ev)
assert fam(9, 20) == [] and any(p["start"] == "10:1" for p in plan["parents"])
ev = "work/build.py: no *_PAIRS family at 9:20; strategy_plan_Rev.json starts a parent at 10:1"
for k in (0, 1):
    swap("FX-W5-10", "strongest_rejected_alternative", O["FX-W5-10"]["exact_spans"][k], quoted["FX-W5-10"][k], "INFERRED", ev)
save("FX-W5-10", "two judgments parted from file facts", ev)
assert fam(8, 11) == []
ev = "work/build.py: no *_PAIRS family at 8:11"
swap("FX-W5-11", "strongest_rejected_alternative", O["FX-W5-11"]["exact_spans"][0], quoted["FX-W5-11"][0], "INFERRED", ev)
save("FX-W5-11", "judgment parted from the denial", ev)
assert "KAI_EDOTHE" in fam(11, 1)
ev = "work/build.py: KAI_EDOTHE_PAIRS holds 11:1"
swap("FX-W5-12", "strongest_rejected_alternative", O["FX-W5-12"]["exact_spans"][0], quoted["FX-W5-12"][0], "INFERRED", ev)
save("FX-W5-12", "judgment parted from the listing", ev)
assert "an act the seer is told to perform (10:8-10:11, 11:1-11:2)" in strat
ev = "work/build.py: book_strategy_Rev.md section 6, prophetic_act row, names 11:1-11:2"
swap("FX-W5-13", "strongest_rejected_alternative", O["FX-W5-13"]["exact_spans"][0], quoted["FX-W5-13"][0], "INFERRED", ev)
save("FX-W5-13", "judgment parted from the strategy fact", ev)

# ---------------------------------------------------------------- FX-W5-14 to FX-W5-20
q = quoted["FX-W5-14"][0]
for ref, s in re.findall(r"rp:Rev\.(11\.\d+)", q) and [("11.4", S("rp", "11.4", 1, 2)), ("11.7", S("rp", "11.7", 14, 14)), ("11.11", S("rp", "11.11", 13, 13))]:
    assert s in q, (ref, s)
ev = "work/build.py: Rev_rp.txt 11:4 words 1-2, 11:7 word 14 and 11:11 word 13 (counted from 1) equal the order's strings; the person and tense labels are the order's, tiered INFERRED in the row"
x = O["FX-W5-14"]["exact_spans"][0]
swap("FX-W5-14", "device_notes", x, q + " " + x, "INFERRED", ev)
save("FX-W5-14", "signals for three endings added", ev)
end_rp, end_sbl = S("rp", "11.6", -3, -1), S("sbl", "11.6", -6, -1)
for oid in ("FX-W5-15", "FX-W5-16"):
    q = quoted[oid][0]
    assert end_rp in q and end_sbl in q
    ev = "work/build.py: the last three words of Rev_rp.txt 11:6 and the last six of Rev_sbl.txt 11:6 (signs kept) equal the order's strings"
    x = O[oid]["exact_spans"][0]
    swap(oid, "boundary_rationale", x, x + " " + q, "EXTRACTED", ev)
    save(oid, "both witnesses' verse ends added", ev)
a, b = S("rp", "11.9", 15, 17), S("sbl", "11.9", 15, 18)
assert a in quoted["FX-W5-17"][0] and b in quoted["FX-W5-17"][0] and a in quoted["FX-W5-17"][1]
ev = "work/build.py: Rev_rp.txt 11:9 words 15-17 and Rev_sbl.txt 11:9 words 15-18 (counted from 1, sign kept) equal the order's strings"
swap("FX-W5-17", "boundary_rationale", O["FX-W5-17"]["exact_spans"][0], quoted["FX-W5-17"][0], "EXTRACTED", ev)
ix = [i for i, t in enumerate(W_rows["W5-012"]["boundary_evidence_refs"]) if O["FX-W5-17"]["exact_spans"][1] in t]
assert len(ix) == 1 and W_rows["W5-012"]["boundary_evidence_refs"][ix[0]].startswith("rp:Rev.11.9 ")
swap("FX-W5-17", "boundary_evidence_refs", O["FX-W5-17"]["exact_spans"][1], quoted["FX-W5-17"][1], "EXTRACTED", ev + f"; the rp:Rev.11.9 entry is index {ix[0]} counted from 0", idx=ix[0])
save("FX-W5-17", "span of days quoted whole in two fields", ev)
wd = json.dumps(inv["formulae"]["kai_ekousa"].get("witness_disagreements"), ensure_ascii=False)
assert "Rev.11.12" in wd and "AUDITION" in fam(11, 12)
ev = "work/build.py on rev_device_inventory.json: AUDITION holds 11:12; formulae kai_ekousa witness_disagreements names Rev.11.12: " + json.dumps([y for y in inv["formulae"]["kai_ekousa"]["witness_disagreements"] if "Rev.11.12" in json.dumps(y)], ensure_ascii=False)
swap("FX-W5-18", "boundary_rationale", O["FX-W5-18"]["exact_spans"][0], quoted["FX-W5-18"][0], "EXTRACTED", ev)
save("FX-W5-18", "labels parted, RP-only hit recorded", ev)
w1112 = re.findall(r"(?m)^\[v\] 12 (.*)$", re.split(r"(?m)^===== REVELATION \d+ =====$", webtxt)[11])
assert len(w1112) == 1 and "I heard" in w1112[0]
ev = "work/build.py: the order's Greek strings are slices of 11:12 in their files; Rev_web_clean.txt 11:12 begins " + repr(w1112[0][:40])
assert S("rp", "11.12", 1, 2) in quoted["FX-W5-19"][0] and S("sbl", "11.12", 1, 2) in quoted["FX-W5-19"][0]
swap("FX-W5-19", "device_notes", O["FX-W5-19"]["exact_spans"][0], quoted["FX-W5-19"][0], "EXTRACTED", ev)
save("FX-W5-19", "files named, person labels parted", ev)
ev = "work/build.py: book_strategy_Rev.md section 6 lists 11:14 among the one-verse candidates it expects"
swap("FX-W5-20", "boundary_rationale", O["FX-W5-20"]["exact_spans"][0], quoted["FX-W5-20"][0], "INFERRED", ev)
save("FX-W5-20", "purpose clause parted from the strategy fact", ev)

# ---------------------------------------------------------------- assemble
new, idmap = [], []
for src, r in [("W5-001", A), ("W5-001", B)] + [(k, W_rows[k]) for k in list(L)[1:]]:
    n = len(new) + 1
    r = copy.deepcopy(r)
    r["decision_id"] = r["writer_decision_id"] = f"W5-{n:03d}"
    r["chunk_index_in_book"] = n
    idmap.append({"landed_id": src, "new_id": r["decision_id"], "span": r["span"]})
    new.append(r)
put(OUT + "\\fixup_W5_rows.jsonl", "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in new))
put(W + "changes_partial.json", json.dumps({"changes": changes, "id_map": idmap, "ruling_sha256": sha(rul_p)}, ensure_ascii=False, indent=1))
print("rows", len(new), "changes", len(changes), "orders saved", len(items), "sha", sha(OUT + "\\fixup_W5_rows.jsonl"))
print("web 11:12", w1112[:1])
print("ref index FX-17", ix)
