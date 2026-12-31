#!/usr/bin/env python3
"""Build BIBLE_CHUNKING_METHOD.v10.md from v9 by ANCHORED INSERTION of the text an adjudicator adopted.

WHY. Close-gate item 23 (OW-17 c): each ADOPTED proposal is carried into a new method version with a change table.
Romans' proposer made nine proposals and the adjudicator adopted all nine, each with narrowed or corrected text. This
generator carries the adopted texts BYTE FOR BYTE: it reads `adopted_text` from the landed adjudication record, whose
sha256 it pins, and authors none of it. Rom-P07's text holds two parts under bracketed place labels; each part is carried
whole at the place its label names, and the label is not. What this file does author is named in v10's provenance tail.

HOW IT WORKS. Everything that is not book-specific is in method_version_engine.py (unchanged since v8); this file is data
plus one build function. v9's bytes are never modified.

Usage: gen_method_v10.py [--check]   (--check regenerates and compares digests only)
"""
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
from method_version_engine import after_paragraph, at_section_end, carried, once, replace_once, run, sha

M8 = Path(__file__).resolve().parent
SRC = M8 / "BIBLE_CHUNKING_METHOD.v9.md"
OUT = M8 / "BIBLE_CHUNKING_METHOD.v10.md"
ADJ_REL = "sp_durable/Rom/close/landed/D5_e1/method_change_adjudications.Rom.v1.json"
ADJ_SHA = "f781eee224a621fda74f3704aaeefda4e45027978b124018b0b7268db0d46409"
PROP_REL = "sp_durable/Rom/close/landed/D3_e1/method_change_proposals.Rom.candidate.jsonl"
PROP_SHA = "f962da5fb651cbe5d5036ae0fe0406dbe1c7cab7aaab0bf0a55d4fd7b2c959c3"
ROWS_REL = "sp_durable/Rom/rows_v1_final.jsonl"
ROWS_SHA = "e575a241384aa43929b02bc1a2b6e8d8d530e679f5f046bf562cf697c45fce07"
ROUTED_REL = "sp_durable/Rom/fable_end_review/routed_items.v2.jsonl"
ROUTED_SHA = "6c99c31ab7532c450f3fe75877e3e88e101305cddec56b062954729ea3885487"
FIX_REL = "sp_durable/Rom/review/byte_fix/OT_SOURCE_fix.json"
FIX_SHA = "233a3d99df30230d10e405b16b301aa890938f77c6ebf2d36937c00dbdd6d4df"
FIX2_REL = "sp_durable/Rom/review/byte_fix/OT_SOURCE_fix2.json"
FIX2_SHA = "aeee1b2d4694f552eacfa1b69dc9771b72bafe0f1a5f0ca043eab50fbe082a56"
SRC_SHA = "470c4b6af10c3bbf1207d73fe4757a2f25e270dead17a5423ad3dff038f6cf19"
DATE = "2026-12-14"
WANT = {"Rom-P0%d" % i for i in range(1, 10)}

H = {5: "## 6. The received paragraph layer: a convention that will bite you", 9: "## 10. Capture discipline: what you will lose if you are careless",
     11: "## 12. Do not let the scaffolding eat the scholarship", 12: "## 13. Open method questions handed forward",
     13: "## 14. Anti-patterns, stated for a chunker", 18: "## 19. How many lenses: never one, two as the floor, three only if the third is decorrelated"}
A_ITEM4 = "they met for the first time in the third ruling."
A_TABLE = "**The strategy carries this record's pre-writer obligations in a generated table (new, M8, John).**"
A_LAYER5 = "5. A pinned tool is pinned with everything it imports. In Daniel a pinned checker loaded an unpinned library."
A_ORDERED = "**Text ordered by a ruling is row text, and is tested as row text before the ruling is issued (new in v7, M8, Daniel).**"
A_LABEL = "**A grammatical label is a claim about a form (new, M8, 1 Corinthians).**"
A_GATE = "**Show that your gate can fail (new in v6).** A gate whose pass you report must have a **negative control**"
A_RETIRED = "**Expect retired ids.** An id absent from the plan may be a unit nobody is reviewing"
A_Q11 = "11. **A morphology layer for a Greek witness.**"
A_Q12 = "12. **How a row's one confidence relates to the grades of its two seams (new, M8, John).**"
A_OW40 = "**The owner has set rule 2's content for this campaign, and it changes who reads a late byte fix (new, M8, John; owner directive OW-40, 2026-12-06).**"

# Two single sentences that the adjudicator's `target_section` fields order word for word.
S5_ITEM4 = ("A sentence saying that they were read does not meet this item; the run described below under \"The strategy's own plan\" "
            "does (new, M8, Romans).")
S9_POINTER = "How the ruling role's inputs are found is stated in section 18 (new, M8, Romans)."

MARK = "**Changed here (new in v10, M8, Romans; from %s).** %s"
MARKS = {5: MARK % ("Rom-P01", "The last sentence of settling item 4 is new, and so is the paragraph on running the strategy's own plan through its conventions."),
         9: MARK % ("Rom-P02, Rom-P03 and Rom-P09", "The paragraph on ruling a recurring question once is new; so are the last sentence of the paragraph on text ordered by a ruling, and the last sentences of the paragraph on the owner's rule for a late byte fix."),
         11: MARK % ("Rom-P06", "The paragraph after 'Expect retired ids' is new."),
         12: MARK % ("Rom-P05", "The paragraph after 'Show that your gate can fail' is new."),
         13: MARK % ("Rom-P07 and Rom-P08", "What Romans found is added at the end of questions 11 and 12. Both stay open."),
         18: MARK % ("Rom-P02, Rom-P04 and Rom-P07", "The paragraph after the numbered list on a lane that holds its layer is new; so are the last sentences of the paragraph on grammatical labels, and the paragraph after it on a measured sweep.")}

TABLE = [("Rom-P01", "§5 gains: the strategy's own plan is run through its own conventions before the writers run"),
         ("Rom-P02", "§18 gains: the ruling role's inputs are derived by a tool from what it must rule on; §9 gains a pointer to it"),
         ("Rom-P03", "§9 gains: a question that recurs across parts is ruled once, as a class, before the part rulings"),
         ("Rom-P04", "§18 gains: a measured sweep says what was swept"),
         ("Rom-P05", "§12 gains: a check that looks for words is shown a denial"),
         ("Rom-P06", "§11 gains: an id is retired with its unit and is never given to another"),
         ("Rom-P07", "§13 question 11 gains what Romans found; §18 gains: a row says what its writer did not have, not what is staged"),
         ("Rom-P08", "§13 question 12 gains what Romans found when it tried a rule"),
         ("Rom-P09", "§9 gains: the change list of a late byte fix comes from a search of every field, and the confirming lane repeats it")]

HEADER_RE = re.compile(r"\*\*This version:\*\* v9,.*?itself auditable\.", re.S)
HEADER_NEW = """**This version:** v10, written by generation **M8** for the **close of Romans** (the third New Testament book chunked under
this method), before that book's close tool ran. Measured when written: the book's final rows file holds **%(rows)d** units;
nine part rulings, one class ruling and one whole-book ruling are on file, with three amendments; **%(routed)d** questions are
carried open to the end review; the book's proposer made **%(prop)d** method-change proposals, and an adjudicator who was
neither the proposer nor the orchestrator adopted **%(adopted)d**, every one of them with narrowed or corrected text. Every
paragraph v10 adds is that adjudicator's text, apart from the lines the provenance tail names. Five of the nine prescribe a
control that no book has run: read each as a control handed forward untried, which §13 warns about.
**Supersedes v9** (`BIBLE_CHUNKING_METHOD.v9.md`, sha256 `%(src)s`), which carries the supersession chain back to v1 and
whose bytes, like every earlier version's, are kept unchanged so the evolution of this method is itself auditable."""

A_CHANGETABLE = "### v8 → v9 (M8, John close, 2026-12-08)"
A_PROV = re.compile(r"## Provenance and limits of this version\n.*$", re.S)
PROV_NEW = """## Provenance and limits of this version

- Written at **M8, for Romans' close**, %(date)s, before the close tool ran. The text from each proposal is the adopted
  text of one adjudication in `%(adj_rel)s` (sha256 `%(adj)s`), carried byte for byte. The proposals are in
  `%(prop_rel)s` (sha256 `%(prop)s`). All nine adopted texts differ in wording or scope from their proposals; the
  adjudicator records each difference and the part it left out.
- **What the adjudication is, and is not.** One reader adjudicated all nine proposals, on the campaign's recorded fallback
  model (owner directive OW-25), in the proposer's own model family. It agreed with the proposer's rating on eight and lowered
  one (Rom-P04, NECESSARY to USEFUL). Under §19 that agreement is one voice and not a confirmation. Nine adopted of nine is
  weak evidence of the proposals' worth, and the adjudicator says so. It also says that §12's warning applies to a record that
  grows by nine paragraphs, and that a later generation should drop any untried control that the next books do not run.
- **What the adjudicator found beyond the proposals.** It noticed that 25 final rows of Romans say that the Old Testament text
  behind a quotation is not staged, and that it could not test this. The orchestrator tested it: Hebrew texts of ten books are
  staged in this campaign for those books' own chunking, so the bare claim was false wherever one of them is the source. 28
  sentences were narrowed to 'not staged for this book' (%(fix_rel)s, sha256 `%(fix)s`). The one confirming lane was asked to
  search every field of every row itself, as Rom-P09's text now prescribes, and it found two more false sentences and one that it
  could not settle. Those three were corrected and confirmed by one further lane (%(fix2_rel)s, sha256 `%(fix2)s`). So the search
  by the confirming lane, at least, has been tried once, and it paid. The figure of 62 negative statements in §18 was counted
  before these corrections.
- **What a fresh reader found in the record of hard decisions.** The owner made such a record mandatory for every book on
  2026-12-14. Romans' record passed its own checker, which caught all eleven faults planted to test it. A fresh reader then
  compared each of its 28 full entries with the files: 18 were real, 6 thin and 4 held one or two false sentences each, for
  example a refusal by the writer set down as part of a ruling. No check of form can find these; one reader who opens the files can.
- **Two of Romans' pinned inputs are out of date, and are kept as they were.** A parsing product for the book's two Greek
  editions was staged after the writers had finished, and only the reviews used it. The sentences in the book's toolkit
  (`sp_durable/Rom/tools/TOOLKIT.md`) and in section 7 of its strategy that no morphology layer is staged were true for the
  writers and are not true now. That product and the lexical files under it stay on the owner's machine; they are not published.
- **Written by the orchestrator, not by the adjudicator:** the header, the change table, the six "Changed here" lines
  (needed because the adopted texts carry no marker for this version) and this tail. The added sentence of §5's item 4 and the
  pointer sentence in §9 stand in the adjudicator's `target_section` fields and are carried as they stand there. Rom-P07's two
  parts stand at the two places their labels name; the bracketed labels themselves are not carried.
- **Untried controls.** The recorded run of the plan through its own conventions (§5), the derived input list of the ruling
  role (§18), the denial fixture (§12), the record of retired ids with a crosswalk (§11) and the tool that refuses an
  incomplete change list (§9) were not run in Romans in the form the texts give them. Until a book runs them, those controls are weaker
  than their text reads.
- **Checked mechanically.** `check_method_record.py`, kept beside this file, verifies the version in the header
  against the filename, the superseded version's digest against its bytes on disk, the bidirectional agreement
  between the newest change table and the sections it names, the obligation list, the carried-forward open questions
  and the presence of §19's floor. Its selftest tampers with a copy in each of those ways and requires the
  corresponding check to fail. Run both before you trust this file's change table.
- **This file was generated**, by `gen_method_v10.py` over `method_version_engine.py` from v9 by anchored insertion; v9's
  bytes were not modified. The generator pins the adjudication record's digest and refuses to run against any other bytes,
  and it stops unless every adopted text stands in its output byte for byte. `gen_method_v9.py` is retained unchanged beside it.
- **Not verified:** M9's conventions and its closed books, and M7's method — §1 exists *because* that reconciliation
  has not happened. Other books of this campaign are being chunked at the same time, some on a shorter process, and their
  lessons are not here. No statement in v9 was re-verified in making v10; v9's text is carried.
- **Unmeasured, and staying that way:** v6's figure of 11 rate-limited review attempts in Ezekiel's final wave stands
  as v6 disclosed it, and the token use of 1 Corinthians' interrupted close stretches stays unavailable as v8 disclosed it.
- The per-book scholar-facing record required by OW-17 is a **different** document with a different reader, generated
  from the landed records. The record of hard decisions is a third document: for each disputed boundary it says who argued what,
  who ruled, the stated reason and what is still open.
- Witness licensing travels with any published quotation: each witness (OSHB, Robinson-Pierpont, SBLGNT) and the
  translation (WEB) carries its own attribution terms, which a published record must state.
- **Canonical home:** this file sits under `M8_fable/` because that is where this generation's write authority reaches.
  Its proper home is above any single generation's directory; placing it there is the owner's act, as is publication.
"""


def load():
    for rel, want in ((ADJ_REL, ADJ_SHA), (PROP_REL, PROP_SHA), (ROWS_REL, ROWS_SHA), (ROUTED_REL, ROUTED_SHA), (FIX_REL, FIX_SHA),
                      (FIX2_REL, FIX2_SHA)):
        if sha(M8 / rel) != want:
            sys.exit("FAIL: an input is not the bytes this generator pins: %s" % rel)
    if sha(SRC) != SRC_SHA:
        sys.exit("FAIL: v9 is not the bytes this generator was written against")
    d = json.loads((M8 / ADJ_REL).read_bytes().decode("utf-8"))
    adj = {a["proposal_id"]: a for a in d["adjudications"]}
    if {k for k, a in adj.items() if a["verdict"] == "ADOPT"} != WANT:
        sys.exit("FAIL: the adopted set is not the set this generator places")
    t = {k: a["adopted_text"].strip() for k, a in adj.items()}
    m = re.fullmatch(r"\[Section 13, added to question 11\] (.+)\n\n\[Section 18, added sentences\] (.+)", t["Rom-P07"])
    if not m:
        sys.exit("FAIL: Rom-P07's text is not the two labelled parts this generator was written against")
    t["Rom-P07a"], t["Rom-P07b"] = m.groups()
    del t["Rom-P07"]
    if any("\n\n" in x for x in t.values()):
        sys.exit("FAIL: an adopted text is not one paragraph")
    for pid, s in (("Rom-P01", S5_ITEM4), ("Rom-P02", S9_POINTER)):
        if s not in adj[pid]["target_section"]:
            sys.exit("FAIL: the sentence ordered by %s's target is not the one carried" % pid)
    return d, adj, t


def extend(text, anchor, payload, stop="\n\n"):
    """The payload goes to the end of the anchor's own paragraph (or, for a list item, of its line)."""
    pos = once(text, anchor)
    end = text.index(stop, pos)
    return text[:end] + " " + payload + text[end:]


def before(text, anchor, payload):
    pos = once(text, anchor)
    return text[:pos] + payload + "\n\n" + text[pos:]


def change_table(d, adj):
    rows = ["### v9 → v10 (M8, Romans close, %s)" % DATE, "", "| Change | Why |", "|---|---|"]
    for p, cell in TABLE:
        a = adj[p]
        rated = ("rated %s by the adjudicator, as the proposer had estimated" % a["rating"]
                 if a["rating"] == a["proposer_estimate"] else
                 "rated %s by the adjudicator, where the proposer estimated %s" % (a["rating"], a["proposer_estimate"]))
        rows.append("| **%s** (%s) | Adopted by adjudication and %s. The measured cause in Romans is stated in the "
                    "text itself or in the adjudication record. |" % (cell, p, rated))
    r = d["rates"]
    rows.append("| Nothing rejected or deferred. No section is added or renumbered. | Rates for this book: proposed %d, adopted %d, "
                "rejected %d, deferred %d, rated low-reward %d. All %d adopted texts were narrowed or corrected. |"
                % (r["proposed"], r["adopted"], r["rejected"], r["deferred"], r["low_reward"],
                   sum(1 for a in adj.values() if a["adopted_text_differs_from_proposal"])))
    return "\n".join(rows) + "\n\n"


def build():
    d, adj, t = load()
    text = SRC.read_bytes().decode("utf-8")
    head = "# BIBLE CHUNKING METHOD — v9\n"
    if not text.startswith(head):
        sys.exit("FAIL: v9 title line is not what this generator was written against")
    text = head.replace("v9", "v10") + text[len(head):]
    if len(HEADER_RE.findall(text)) != 1 or len(A_PROV.findall(text)) != 1:
        sys.exit("FAIL: the header or the provenance tail was not found exactly once")
    count = lambda rel: sum(1 for ln in (M8 / rel).read_bytes().decode("utf-8").splitlines() if ln.strip())
    text = HEADER_RE.sub(lambda _m: HEADER_NEW % {"rows": count(ROWS_REL), "routed": count(ROUTED_REL), "prop": d["rates"]["proposed"],
                                                  "adopted": d["rates"]["adopted"], "src": SRC_SHA}, text, count=1)
    pos = once(text, A_CHANGETABLE)
    text = text[:pos] + change_table(d, adj) + text[pos:]
    text = replace_once(text, A_ITEM4, A_ITEM4 + " " + S5_ITEM4)
    text = after_paragraph(text, A_TABLE, t["Rom-P01"])
    text = after_paragraph(text, A_LAYER5, t["Rom-P02"])
    text = extend(text, A_ORDERED, S9_POINTER)
    text = before(text, A_ORDERED, t["Rom-P03"])
    text = extend(text, A_OW40, t["Rom-P09"])
    text = after_paragraph(text, A_RETIRED, t["Rom-P06"])
    text = after_paragraph(text, A_GATE, t["Rom-P05"])
    text = extend(text, A_Q11, t["Rom-P07a"], "\n")
    text = extend(text, A_Q12, t["Rom-P08"], "\n")
    text = extend(text, A_LABEL, t["Rom-P07b"])
    text = after_paragraph(text, A_LABEL, t["Rom-P04"])
    for n, m in MARKS.items():
        text = at_section_end(text, H[n], m)
    text = text.rstrip("\n") + "\n"
    tail = {"date": DATE, "adj_rel": ADJ_REL, "adj": ADJ_SHA, "prop_rel": PROP_REL, "prop": d["proposals_sha256"], "fix_rel": "`" + FIX_REL + "`", "fix": FIX_SHA,
            "fix2_rel": "`" + FIX2_REL + "`", "fix2": FIX2_SHA}
    text = A_PROV.sub(lambda _m: PROV_NEW % tail, text, count=1)
    carried(text, t)
    return text.encode("utf-8")


if __name__ == "__main__":
    run(build, OUT, sys.argv)
