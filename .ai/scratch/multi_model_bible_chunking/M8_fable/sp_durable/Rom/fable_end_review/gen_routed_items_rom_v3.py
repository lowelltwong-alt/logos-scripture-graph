#!/usr/bin/env python3
"""Romans routed items, version 3: version 2, with a numbering note on five items, and the items that the last four blind lanes raised.

Both merged close lanes (2026-12-14) found what version 2 left out:
  * lane A: ten end-review notes of the confirming lanes TF5 and TF6 stood in no item (they landed after version 2);
  * lane B: ROM-FE-PB2-W3-01 to -05 use the writer's row ids of part 3 and do not say so;
  * both: low points of their own that no item carried. Points that an item already carried are not repeated.
No other line of version 2 changes. Versions 1 and 2 stay: closing lanes, the method record, the atlas and the scholar record pin them.
usage (from SP): gen_routed_items_rom_v3.py (--write | --check)"""
import hashlib, json, sys
from pathlib import Path
sys.dont_write_bytecode = True
BK = Path(__file__).resolve().parents[1]; V2 = BK / "fable_end_review/routed_items.v2.jsonl"; OUT = BK / "fable_end_review/routed_items.v3.jsonl"
sha = lambda b: hashlib.sha256(b).hexdigest(); rd = lambda r: (BK.parent / r).read_bytes()
T5, T6 = "Rom/close/landed/TF5_e1/confirm_tf5.json", "Rom/close/landed/TF6_e1/confirm_tf6.json"; A, B = ("Rom/merged_close/lane_%s_e1/postcheck.json" % x for x in "ab"); QA, QB = ("Rom/merged_close/lane_%s_e1/named_questions.json" % x for x in "ab"); FB = "Rom/merged_close/lane_b_e1/final_check.json"; D1 = "Rom/close/landed/D1_e1/build_notes.json"
NOTE = "written on the writer's row ids of part 3, before the fix-up changed them; Rom/close/row_id_crosswalk.v1.json maps them to the delivered ids (W3-011 there is W3-009 here)"
NAMES = {T5: "rom_ot_source_fix_confirm_tf5_a1#e1", T6: "rom_ot_source_fix_confirm_tf6_a1#e1", A: "rom_merged_close_lane_a_a1#e1", B: "rom_merged_close_lane_b_a1#e1", QA: "rom_merged_close_lane_a_a1#e1", QB: "rom_merged_close_lane_b_a1#e1", FB: "rom_merged_close_lane_b_a1#e1", D1: "rom_close_scholar_record_a1#e1"}
def res(rel, rid):  # position of a lane's own residual, checked to be there
    r = json.loads(rd(rel))["residual"]; p = [i for i, x in enumerate(r, 1) if x["row_id"] == rid]; assert len(p) == 1, (rel, rid); return p[0], r[p[0] - 1]
b3 = res(B, "W3-010"); ITEMS = [
 ("ROM-FE-LATE-01", T5, "for_the_end_review", 1, "W5-002 and W4-007 say that the manuscripts, or the manuscript readings, behind SBLGNT's signs are not staged. An SBLGNT apparatus for this book is staged and closed to lanes. Does it name them, and should either sentence change?", "TF5, TF6 and merged lane A each met the question and none could open the apparatus."),
 ("ROM-FE-LATE-02", T6, "for_the_end_review", 1, "W9-007 and the doxology's other placements: should the row say that WEB's footnote reports one other placement, and does the staged apparatus report more?", "The sentence is true as it stands (TF6); this is wording and completeness."),
 ("ROM-FE-LATE-03", T6, "for_the_end_review", 2, "W9-001 says 'travel narratives elsewhere'. Would 'in other writings' be plainer, since Romans has a travel notice of its own in chapter 1?", "Wording only."),
 ("ROM-FE-LATE-04", T5, "for_the_end_review", 3, "Sentences that no reception source is staged are true today. Should they say 'for this book', so that they stay true if one is staged later?", "A preference, not a fault."),
 ("ROM-FE-LATE-05", T5, "for_the_end_review", 4, "The writer briefs say that no SBLGNT apparatus is staged, and TOOLKIT.md that no morphology layer is. Both are out of date. Are the templates corrected for the books that follow?", "The likely source of 31 false or unsettled sentences in this book (INFERRED by TF6)."),
 ("ROM-FE-LATE-06", A, "residual", res(A, "W6-010")[0], "W6-010 says by its own sweep that the graft stem stands in 11:23 and 11:24. It stands also at 11:17 and 11:19, outside the row. Add 'within this row'?", "Both merged lanes found it, each on its own; W6-009 discloses the wider run."),
 ("ROM-FE-LATE-07", A, "residual", res(A, "W6-001")[0], "W6-001 lists where the righteousness noun stands from 9:30 on and does not say where its count begins. RP prints the noun at 9:28 also.", "Scope of a measured list."),
 ("ROM-FE-LATE-08", A, "residual", res(A, "W7-005")[0], "W7-005 prints the reference rp:Rom.12.15 twice for one quotation.", "Both merged lanes found it. Wording."),
 ("ROM-FE-LATE-09", A, "residual", res(A, "W7-002, W7-008")[0], "W7-002 and W7-008 name RP's pilcrow among the onset signs without the words 'informs only' that the other rows carry.", "Another text sign carries both seams."),
 ("ROM-FE-LATE-10", B, "residual", b3[0], "W3-010 counts the full stop after 5:17 as a text sign on which its seam stands, while the plan and three other rows say that punctuation is the editors' and decides nothing. " + b3[1]["proposed_cure"].split("Exact change if taken: ", 1)[1].join(["Change proposed: ", ""]), "The sentence was ordered by the first ruling on part 3 and kept by the second. The seam, the span and the grade stand without it."),
 ("ROM-FE-LATE-11", B, "residual", res(B, "W4-004")[0], "W4-004 says of 7:9-7:10 that one witness prints a word the other lacks. Both print the clause; they divide the verses differently. Say so at both places?", "True verse by verse, misleading as put; the row's own list of signs says it rightly."),
 ("ROM-FE-LATE-12", QB, "NQ-14", 1, "Method v10, the atlas files, the boundary trail index and this list do not say which model ran which lens (L1 on claude-opus-5-5, L2 and the rulings on claude-fable-5-2). Add it in the next version?", "Both merged lanes found the silence; no record is false."),
 ("ROM-FE-LATE-13", FB, "process_findings", 3, "The suite's report gives no figure for E-23 (an English edition's punctuation named as a ground), though gate item 4 asks every receipt for one. Should the suite count it?", "A gap in the campaign's suite, not in this book's rows."),
 ("ROM-FE-LATE-14", FB, "process_findings", 7, "Some closing texts still speak as if another hand merged the atlas feed. Align them with OW-37?", "Wording of templates."),
 ("ROM-FE-LATE-15", D1, "whole file", 1, "The builder of the scholar record names its own limits there. Which of them matter before publication? One does by its nature: the licence terms were not compared with the source distributions.", "Both merged lanes class the licence check as a debt due before publication.")]
def build():
    out, noted = [], 0
    raw = V2.read_bytes(); assert raw.endswith(b"\n") and b"\r" not in raw
    for l in raw.decode("utf-8").splitlines():
        r = json.loads(l)
        if r["id"].startswith("ROM-FE-PB2-W3-"): assert "numbering_note" not in r; r["numbering_note"] = NOTE; noted += 1; l = json.dumps(r, ensure_ascii=False)
        out.append(l)
    assert noted == 5, noted
    for i, rel, lst, pos, what, why in ITEMS:
        out.append(json.dumps({"id": i, "book": "Rom", "from": NAMES[rel], "ruling": rel, "source": {"path": rel, "sha256": sha(rd(rel)), "list": lst, "position": pos, "source_id": "%s-%d" % (lst.replace(" ", "_"), pos)}, "what": what, "why": why, "status": "open", "tier": "REPORTED"}, ensure_ascii=False))
    ids = [json.loads(x)["id"] for x in out]; assert len(set(ids)) == len(ids)
    return ("\n".join(out) + "\n").encode("utf-8"), len(out)
b, n = build()
if sys.argv[1:] == ["--check"]: print("MATCH" if OUT.read_bytes() == b else "DIFFERS")
elif sys.argv[1:] == ["--write"]:
    with open(OUT, "xb") as o: o.write(b)
    print(json.dumps({"sha256": sha(b), "written": n, "new": len(ITEMS)}))
elif sys.argv[1:] == ["--draft"]: print(n, sha(b)[:12]); print(json.loads(b.decode().splitlines()[-6])["what"])
else: raise SystemExit("usage: --write | --check")
