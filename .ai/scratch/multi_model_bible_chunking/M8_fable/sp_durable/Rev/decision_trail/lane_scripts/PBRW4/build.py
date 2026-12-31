import json, hashlib, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_PBRW4"
WORK = OUT + "\\work"
def sha(b): return hashlib.sha256(b).hexdigest()
items = [json.loads(l) for l in open(WORK + "\\items.jsonl", encoding="utf-8").read().split("\n") if l.strip()]
base = open(WORK + "\\W4_rows.jsonl", "rb").read()
assert b"\r" not in base
lines = base.decode("utf-8").split("\n")
rows = [json.loads(l) if l.strip() else None for l in lines]
idx = {r["decision_id"]: i for i, r in enumerate(rows) if r}
pins = json.load(open(WORK + "\\pins.json", encoding="utf-8"))
corrs = []; changed = set()
for it in items:
    if it["k"] == "corr":
        r = rows[idx[it["row_id"]]]; v = r[it["field"]]
        assert isinstance(v, str) and v.count(it["old"]) == 1, (it["row_id"], it["field"], v.count(it["old"]))
        r[it["field"]] = v.replace(it["old"], it["new"])
        c = {"n": len(corrs) + 1, "row_id": it["row_id"], "field": it["field"], "old": it["old"], "new": it["new"], "from_findings": it["from_findings"], "reason": it["reason"]}
    elif it["k"] == "corr_list_entry":
        r = rows[idx[it["row_id"]]]; v = r[it["field"]]
        old = list(v); e = v[it["index"]]
        assert e.endswith(it["entry_old_tail"]) and sum(1 for x in v if it["entry_old_tail"] in x) == 1
        new = list(v); new[it["index"]] = e[:-len(it["entry_old_tail"])] + it["entry_new_tail"]
        r[it["field"]] = new
        c = {"n": len(corrs) + 1, "row_id": it["row_id"], "field": it["field"], "old": old, "new": new, "from_findings": it["from_findings"], "reason": it["reason"], "_key": "entry 7 tier"}
    else:
        continue
    corrs.append(c); changed.add(idx[it["row_id"]])
outl = [json.dumps(rows[i], ensure_ascii=False) if i in changed else l for i, l in enumerate(lines)]
after = "\n".join(outl).encode("utf-8")
open(WORK + "\\W4_rows_corrected.jsonl", "wb").write(after)
six = [l for l in after.decode("utf-8").split("\n") if l.strip()][:6]
open(WORK + "\\W4_rows_corrected_six.jsonl", "wb").write(("\n".join(six) + "\n").encode("utf-8"))
def refn(ref):
    _, row, field, pre = ref.split(":", 3)
    for c in corrs:
        if c["row_id"] == row and c["field"] == field and (c.get("_key") == pre or (isinstance(c["old"], str) and c["old"].startswith(pre))):
            return "correction %d" % c["n"]
    raise SystemExit("no corr for " + ref)
rulings = []; fer = []
for it in items:
    if it["k"] == "ruling":
        ref = refn(it["ref"]) if it["ref"] else None
        rulings.append({"finding_id": it["finding_id"], "lane": it["lane"], "disposition": it["disposition"], "ref": ref, "reason": it["reason"]})
        if it["disposition"] == "for_fable_end_review":
            fer.append({"finding_id": it["finding_id"], "lane": it["lane"], "what": it["what"], "why": it["reason"]})
    elif it["k"] == "fer":
        rulings.append({"finding_id": "PBR-W4-05", "lane": "PB", "disposition": "for_fable_end_review", "ref": None,
                        "reason": "My own item, split out of the literary reviewer's finding L1F-W4-002 on the row for 6:5-6:6, whose tier error is corrected in this ruling. What remains is this: " + it["what"] + " " + it["why"] + " The Byzantine text and SBLGNT both have the hearing verb and the voice from among the four creatures at 6:6; SBLGNT adds a comparing particle under a sign, and nothing here rests on it. A ruling at the end review on what counts as a new speaker would settle it."})
        fer.append({"finding_id": "PBR-W4-05", "lane": "PB", "what": it["what"], "why": it["why"]})
ids = [r["finding_id"] for r in rulings]
assert len(ids) == len(set(ids)), "duplicate finding ids"
need = ["L1-W4-003", "L1-W4-004", "L1-W4-005"] + ["L1F-W4-%03d" % i for i in range(1, 5)] + ["L2-W4-%03d" % i for i in range(1, 5)] + ["L2O-W4-%03d" % i for i in range(1, 13)]
missing = [x for x in need if x not in ids]
assert not missing, missing
for c in corrs:
    c.pop("_key", None)
U = [
 {"what": "Scope. By the coordinator's message during the run, this ruling covers the rows W4-001 to W4-006 (6:1-6:17) only. I opened whole, with the file-reading tool, the packets P_W4_001, P_W4_002, P_W4_003, P_W4_004, P_W4_005 and P_W4_006, and no other packet. P_W4_007 to P_W4_011, P_W4_rest and the three P_W2 packets were never opened, and no W2 ruling file is written.", "why_it_matters": "The findings on 7:1-8:5 and on the three W2 rows, the reviewers' whole-part notes and their end_review lists (which the brief places in P_W4_rest) are not ruled or carried here; another judge has them. The end_review field of this file is therefore empty, and the parse-disagreement and Abbott-Smith lists of L2 and L2O for 6:1-6:17, if any stand in P_W4_rest, still have to be carried by whoever rules that packet."},
 {"what": "The findings L1-W4-001 and L1-W4-002 were not shown to me in the six packets I read, so I take them to belong to rows outside 6:1-6:17 and give them no ruling. The near/far label inversion (L1-W4-003, L1F-W4-001, L2-W4-001) is filed under the row 6:1-6:2 but concerns all 11 rows; I measured all 11 on the row file and ruled it once, as a class.", "why_it_matters": "A reader reconciling the 50 W4 finding ids against the split rulings should expect 23 reviewer ids here plus 5 of my own (PBR-W4-01 to PBR-W4-05)."},
 {"what": "No earlier ruling, accepted W4 or W2 row, or file quoting one was opened or seen. The brief itself carries the two accepted W5 rows for 8:6 and 8:7 as seam context; I read them there and used only the wording of one sentence of the 8:7 row as the model for the sentence that names the departures file in correction 10. The 8:5/8:6 edge is outside my share and I did not rule it.", "why_it_matters": "Step one was to be blind to earlier rulings."},
 {"what": "What the Byzantine spelling at 6:4 means. The layer reports the Byzantine word after 'horse' as the genitive of the noun for fire and gives the colour adjective only for the SBLGNT spelling; no staged file says whether the Byzantine spelling is a by-form of the adjective. The same pair of spellings stands at 12:3.", "why_it_matters": "Correction 1 removes the row's gloss without choosing a sense; the title of the row 6:3-6:4 still says 'the red horse' on the WEB face and is sent to the end review."},
 {"what": "The row's own counts of Greek runs (for example '15 Greek runs' in the row 6:7-6:8) were made by gen_w4_rows.py, which is not pinned to this lane. My collation script uses its own segmentation (196 runs over the 11 rows, 0 failures) and does not reproduce the writer's 216. No correction of mine adds, removes or alters a Greek run, so those counts are as true after the corrections as before.", "why_it_matters": "The writer's MEASURED sentences are taken as REPORTED here; three reviewers report that the suite's normalizer counts ok=216."},
 {"what": "Corrections 2, 4, 6 and 12 change 'reading', 'variant' or 'content' behind a sign to the manuscripts behind it. The row 6:1-6:2 ('No staged apparatus says what stands behind either sign') and the row 6:9-6:11 ('No staged apparatus tells what stands behind these signs') were left as they are because no reviewer raised them and each sentence is literally true of the apparatus.", "why_it_matters": "The six rows will not word this denial identically after the corrections; the end review may wish to make them uniform."},
 {"what": "The validator runs reported in tool_runs and verification were made on the whole 11-row file with my corrections applied to six rows; the other five rows are as landed. Another judge's corrections to rows 7 to 11 will change the part's final digest.", "why_it_matters": "expected_rows_sha256_after is, as instructed, the digest for my corrections alone on the landed W4 file."},
]
verif = [{"claim": it["claim"], "how": it["how"], "result": it["result"]} for it in items if it["k"] == "verif"]
extra = json.load(open(WORK + "\\extra_verif.json", encoding="utf-8")) if len(sys.argv) > 1 else []
verif += extra
doc = {
 "attempt_id": "rev_review_pbr_w4_a1", "execution_id": "rev_review_pbr_w4_a1#e1", "book": "Rev", "lane": "PB", "part": "W4",
 "scope": "rows W4-001 to W4-006 (6:1-6:17) only, by the coordinator's split of the make-up ruling",
 "rows_file": {"path": "Rev/writer_landed/W4/W4_rows.jsonl", "sha256": sha(base)},
 "lens_inputs": [{"lane": l, "path": "Rev/review/landed/lens_%s_W4.json" % l, "sha256": pins["SP\\Rev\\review\\landed\\lens_%s_W4.json" % l]} for l in ("L1", "L1F", "L2", "L2O")],
 "verdict": "ACCEPT_WITH_CORRECTIONS",
 "rulings": rulings,
 "corrections_in_order": corrs,
 "expected_rows_sha256_after": sha(after),
 "fixup_orders": [],
 "dismissed": [],
 "for_fable_end_review": fer,
 "boundary_rulings": [{k: v for k, v in it.items() if k not in ("f", "k")} for it in items if it["k"] == "boundary"],
 "layer_rulings": [{k: v for k, v in it.items() if k not in ("f", "k")} for it in items if it["k"] == "layer"],
 "end_review": [],
 "target_answers": [{
   "target": "6:1-8:1 seals with the 7:1-17 interlude and the 8:1 seventh seal",
   "rows": ["W4-001", "W4-002", "W4-003", "W4-004", "W4-005", "W4-006"],
   "follows_disposition": True,
   "answer": "For the six rows of 6:1-6:17 only. The disposition puts 6:1-6:17 in parent P13 and carries each seal's membership by the series register. All six rows name P13 as their parent, none straddles 5:14/6:1 or 6:17/7:1, each is typed septet_member, each opens at a verse in the inventory's SEAL pairs (6:1, 6:3, 6:5, 6:7, 6:9, 6:12) and each cites the register and gives the seal's number in the text's own word. None says what stands between the sixth seal and the seventh; the row for 6:12-6:17 names the facing of 7:1-7:17 as a parent question it cannot settle. The disposition's expectation of medium_low or low concerns P15 (8:1-8:5), which is outside these rows; here five rows hold medium and the row 6:9-6:11 holds high, each with its reason stated. The parts of this target that concern P14 and P15 are for the judges of those rows.",
   "evidence": "work/pbr_checks.py dev 5:14 8:7 (SEAL_PAIRS 6:1 6:3 6:5 6:7 6:9 6:12 8:1); setup.py row listing (parent_collection, unit_type, span, confidence of each row); the six packets read whole."}],
 "verification": verif,
 "unresolved_uncertainty": U,
 "e19_selfreport": "I ran no listing and no glob, no existence check and no recursive search. Every file was opened by its exact path as written in the brief or the launch message; every Read call named one file; my scripts open pinned files by exact path only and write only under my OUT directory.",
 "limit": "one BOSS ruling on one part; candidate-only, non-authorizing research",
}
GR = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e0f][\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2e00-\u2e0f ,.;\u00b7\u2019'\u02bc]*[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2e00-\u2e0f]")
def verses(fn):
    d = {}
    for l in open(SP + "\\Rev\\" + fn, encoding="utf-8").read().split("\n"):
        if "\t" in l:
            k, v = l.split("\t", 1); d[k] = v
    return d
RP = verses("Rev_rp.txt"); SBL = verses("Rev_sbl.txt")
txt0 = json.dumps(doc, ensure_ascii=False)
runs = [m.group(0) for m in GR.finditer(txt0)]
badg = [g for g in runs if not any(g in v for v in RP.values()) and not any(g in v for v in SBL.values())]
doc["greek_collation"] = {"greek_runs_in_deliverable": len(runs), "not_found_in_Rev_rp_or_Rev_sbl": len(badg),
  "how": "work/build.py: every Greek-script run in this file is searched as an exact substring of a verse line of Rev_rp.txt or Rev_sbl.txt. All Greek here stands in correction 11 (the old and new values of boundary_evidence_refs of W4-006), copied by script from the row file and never typed; the reasons and rulings name places by verse and position and quote no Greek."}
out = json.dumps(doc, ensure_ascii=False, indent=1) + "\n"
assert "\r" not in out
open(OUT + "\\ruling_PBRW4.json", "wb").write(out.encode("utf-8"))
print("rulings", len(rulings), "corrections", len(corrs), "fer", len(fer), "boundaries", len(doc["boundary_rulings"]), "layer", len(doc["layer_rulings"]), "verif", len(verif))
print("greek runs", len(runs), "bad", len(badg))
print("expected_after", sha(after))
print("deliverable sha256", sha(out.encode("utf-8")), "bytes", len(out.encode("utf-8")))
print("dispositions", {d: sum(1 for r in rulings if r["disposition"] == d) for d in set(r["disposition"] for r in rulings)})
