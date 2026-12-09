#!/usr/bin/env python3
"""Build BIBLE_CHUNKING_METHOD.v9.md from v8 by ANCHORED INSERTION of the text an adjudicator adopted.

WHY. Close-gate item 23 (OW-17 c): each ADOPTED proposal is carried into a new method version with a change table.
John's proposer made five proposals and the adjudicator adopted all five, each with narrowed or corrected text. This
generator carries the adopted texts BYTE FOR BYTE: it reads `adopted_text` from the landed adjudication record, whose
sha256 it pins, and authors none of it. What it does author is named in v9's provenance tail.

HOW IT WORKS. Everything that is not book-specific is in method_version_engine.py (unchanged since v8); this file is data
plus one build function. v8's bytes are never modified.

Usage: gen_method_v9.py [--check]   (--check regenerates and compares digests only)
"""
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
from method_version_engine import after_line, after_paragraph, at_section_end, carried, once, replace_once, run, sha

M8 = Path(__file__).resolve().parent
SRC = M8 / "BIBLE_CHUNKING_METHOD.v8.md"
OUT = M8 / "BIBLE_CHUNKING_METHOD.v9.md"
BOOK = M8 / "sp_durable" / "John"
ADJ_REL = "sp_durable/John/close/landed/D5_e1/method_change_adjudications.John.v1.json"
ADJ = M8 / ADJ_REL
ADJ_SHA = "fd569b4425611273a520edefacd8212a8074d44920b529b6022fbbf158d4eb14"
PROP_REL = "sp_durable/John/close/landed/D3_e1/method_change_proposals.John.candidate.jsonl"
PROP = M8 / PROP_REL
PROP_SHA = "2d5a6140d87eef51fc64e61831ac42ad6c95a9bdc30f878dd553046bbb866b05"
ROWS = BOOK / "rows_v1_final.jsonl"
ROWS_SHA = "4687702e3be91dc59265a7aab0dcfa11eba021d08b5451b4a5784845675478d6"
ROUTED = BOOK / "fable_end_review" / "routed_items.v1.jsonl"
ROUTED_SHA = "63e9d3f33939f4e1a305fd5a95e14d592214a408646b0cc3e5a401fd674d2f44"
DATE = "2026-12-08"
WANT = {"John-P01", "John-P02", "John-P03", "John-P04", "John-P05"}

NEXT_5 = "## 6. The received paragraph layer: a convention that will bite you"
NEXT_7 = "## 8. Numbering divergence between witnesses"
NEXT_9 = "## 10. Capture discipline: what you will lose if you are careless"
NEXT_13 = "## 14. Anti-patterns, stated for a chunker"

A_NOTPROVE = "**What the check does not prove.** A form check proves that a tier word stands where one is required."
A_VALIDATOR = "**MAKE EVERY VALIDATOR FLAG A QUESTION, NOT A VERDICT.**"
A_RULE5 = "5. A round may be applied by a tool with no author when every change in it is a run of prose bytes"
A_Q11 = "11. **A morphology layer for a Greek witness.**"
A_RATIO = "**The ratio held as the round grew, which is the part worth carrying forward.**"
A_BAN = ("by difficulty, difficulty may change coverage, scrutiny and who adjudicates; it may never reduce the lens count.")

# John-P01's target: the marker [pre-writer] at each pre-writer sentence, at least section 5 items 1-5 and section 7's
# witness-pair rule 3. Each anchor is the start of the list item; the marker goes after its numeral.
PRE = "[pre-writer] "
PRE_ANCHORS = [
    "1. Before the writer brief is built, the strategy gives the convention as the pattern the tool uses",
    "2. For the tier layer (section 18) the strategy fixes, before any row is written",
    "3. The same holds for placeholder strings, and for reference notation in a numbering zone",
    "4. Check the conventions against each other before the writers run.",
    "5. A convention introduced or changed by ruling after the writers have run",
    "3. There are two duties and two checks. (a) Every sign verse inside a row's span",
]

MARK = "**Changed here (new in v9, M8, John; from %s).** %s"
MARK_S5 = MARK % ("John-P01", "The paragraph on the generated obligation table is new, and the five items of the list "
                  "above it on settling a convention now open with the marker [pre-writer].")
MARK_S7 = MARK % ("John-P01", "Rule 3 of the witness pair above now opens with the marker [pre-writer]; no other word "
                  "of this section changed.")
MARK_S9 = MARK % ("John-P02 and John-P04", "The paragraph after the validator rule, on disposing every challenge by its "
                  "id, is new; so is the paragraph after repair-round rule 5, which states the owner's rule for a late byte "
                  "fix. The disposition 'fixed under the late byte-fix rule' in the first means the rule the second states.")
MARK_S13 = MARK % ("John-P05", "Question 12 is new; its number is the orchestrator's, as the adjudicator left it.")
MARK_S19 = MARK % ("John-P03 and John-P04", "The paragraph after 'The ratio held as the round grew' is new, and so is "
                   "the pointer under the ban.")
POINTER_S19 = ("**Pointer (new in v9, M8, John; from John-P04).** One blind lane confirming a late byte fix is the owner's "
               "rule for that case (OW-40; §9, the paragraph after repair-round rule 5). It does not lower this ban for the "
               "review of a unit group.")

TABLE = [("John-P01", "§5 gains: the strategy carries this record's pre-writer obligations in a generated table; the items "
                      "of §5's settling list and rule 3 of §7's witness pair carry the marker [pre-writer]"),
         ("John-P02", "§9 gains: every challenge a lane returns is disposed by its id"),
         ("John-P04", "§9 gains: the owner's rule for a late byte fix and who reads it (OW-40); §19's ban gains a pointer"),
         ("John-P05", "§13 gains question 12: how a row's one confidence relates to the grades of its two seams"),
         ("John-P03", "§19 gains: three same-family lenses on every row, measured in John")]

HEADER_RE = re.compile(r"\*\*This version:\*\* v8,.*?itself auditable\.", re.S)
HEADER_NEW = """**This version:** v9, written by generation **M8** for the **close of John** (book 29 of 66, and the second
New Testament book), before that book's close tool ran. Measured when written: the book's final rows file holds **%(rows)d**
units; **3** controlling rulings (r1 to r3) are on file; **%(routed)d** questions are carried open to the end review; the
book's proposer made **%(prop)d** method-change proposals, and an adjudicator who was neither the proposer nor the
orchestrator adopted **%(adopted)d**, every one of them with narrowed or corrected text. Every paragraph v9 adds is that
adjudicator's text, apart from the lines the provenance tail names. Most of them prescribe a control John did not run or
ran only in part: read each as a control handed forward untried, which §13 warns about.
**Supersedes v8** (`BIBLE_CHUNKING_METHOD.v8.md`, sha256 `%(v8)s`), which carries the supersession chain back to v1 and
whose bytes, like every earlier version's, are kept unchanged so the evolution of this method is itself auditable."""

A_CHANGETABLE = "### v7 → v8 (M8, 1 Corinthians close, 2026-11-02)"
A_PROV = re.compile(r"## Provenance and limits of this version\n.*$", re.S)
PROV_NEW = """## Provenance and limits of this version

- Written at **M8, for John's close**, %(date)s, before the close tool ran. The text from each proposal is the adopted
  text of one adjudication in `%(adj_rel)s` (sha256 `%(adj)s`), carried byte for byte. The proposals are in
  `%(prop_rel)s` (sha256 `%(prop)s`). All five adopted texts differ in wording or scope from their proposals; the
  adjudicator records each difference.
- **What the adjudication is, and is not.** One reader adjudicated all five proposals. That reader ran on the campaign's
  recorded fallback model (owner directive OW-25), in the same model family as the proposer and the ruling role. It agreed
  with the proposer's rating on four and lowered one (John-P04, NECESSARY to USEFUL). Under §19 that agreement is one voice
  and not a confirmation. Five adopted of five is not evidence that the proposal loop is working, and the changed-text count
  stands beside the adopt count for that reason. Nothing was rejected or deferred. The adjudicator's own gaps are in
  `sp_durable/John/close/landed/D5_e1/adjudicator_notes.json`: among them, the boss audit file was not among its inputs, so
  its identification of the two single-lane challenges the later audit returned (W2-001, W3-002) is REPORTED to it.
- **A figure the manifest has since moved.** John-P04's text measures that, of three confirming lanes the close manifest
  identifies, one deliverable was durable when the manifest was built. That was true of the manifest frozen for the close
  lanes. The deliverables existed in the book's review folder with their digests, and the manifest's search roots did not
  name that folder; the live manifest, rebuilt after the roots were corrected, finds them. The sentence stands as the
  adjudicator measured it; the gap it found was in the manifest's roots, and the lander rule it adopts still holds.
- **Markers placed, and not placed.** John-P01's target asked for the marker [pre-writer] at each pre-writer sentence,
  at least at §5's settling items 1 to 5, §7's witness-pair rule 3 and §18's paragraph on grammatical labels where it binds
  the strategy. The first two are marked. §18's paragraph has no sentence that binds the strategy, so it carries no
  marker. Outside this tail the phrase 'before the writer' (in any case) stands %(bw)d times in this file,
  %(bw_unmarked)d of them in no marked item;
  which of those are obligations is left to the first book that runs John-P01's generator, whose list settles it.
- **Untried controls.** The generated obligation table and its form check (§5), the challenge-disposition list and its
  must-fail fixture (§9), and the lander's refusal to mark a late byte fix confirmed before its lane's deliverable is
  durable (§9) do not exist yet, and the texts say so. Until they exist those controls are weaker than their text reads.
- **Written by the orchestrator, not by the adjudicator:** the header, the change table, the five "Changed here" lines
  (needed because the adopted texts carry no marker for this version), the pointer under §19's ban (ordered by John-P04's
  target), the [pre-writer] markers (ordered by John-P01's target), the numeral 12 before John-P05's question (left to the
  orchestrator by the adjudicator), and this tail.
- **Checked mechanically.** `check_method_record.py`, kept beside this file, verifies the version in the header
  against the filename, the superseded version's digest against its bytes on disk, the bidirectional agreement
  between the newest change table and the sections it names, the obligation list, the carried-forward open questions
  and the presence of §19's floor. Its selftest tampers with a copy in each of those ways and requires the
  corresponding check to fail. Run both before you trust this file's change table.
- **This file was generated**, by `gen_method_v9.py` over `method_version_engine.py` from v8 by anchored insertion; v8's
  bytes were not modified. The generator pins the adjudication record's digest and refuses to run against any other bytes,
  and it stops unless every adopted text stands in its output byte for byte. `gen_method_v8.py` is retained unchanged beside it.
- **Not verified:** M9's conventions and its closed books, and M7's method — §1 exists *because* that reconciliation
  has not happened. The remaining 37 books are not here. John is the second New Testament book chunked under this method,
  on the same witness pair as 1 Corinthians (OW-31: Byzantine primary, SBLGNT secondary) and with no morphology layer. No
  statement in v8 was re-verified in making v9; v8's text is carried.
- **Unmeasured, and staying that way:** v6's figure of 11 rate-limited review attempts in Ezekiel's final wave stands
  as v6 disclosed it, and the token use of 1 Corinthians' interrupted close stretches stays unavailable as v8 disclosed it.
- The per-book scholar-facing record required by OW-17 is a **different** document with a different reader, generated
  from the landed records. John's is at v1. The term for its WEB text is not stated in that book's files; settle that and
  confirm the licence wording against the witness files before any publication.
- Witness licensing travels with any published quotation: each witness (OSHB, Robinson-Pierpont, SBLGNT) and the
  translation (WEB) carries its own attribution terms, which a published record must state.
- **Canonical home:** this file sits under `M8_fable/` because that is where this generation's write authority reaches.
  Its proper home is above any single generation's directory; placing it there is the owner's act, as is publication.
"""


def load():
    if sha(ADJ) != ADJ_SHA or sha(PROP) != PROP_SHA or sha(ROWS) != ROWS_SHA or sha(ROUTED) != ROUTED_SHA:
        sys.exit("FAIL: an input is not the bytes this generator pins")
    d = json.loads(ADJ.read_bytes().decode("utf-8"))
    adj = {a["proposal_id"]: a for a in d["adjudications"]}
    if {k for k, a in adj.items() if a["verdict"] == "ADOPT"} != WANT:
        sys.exit("FAIL: the adopted set is not the set this generator places")
    for k, a in adj.items():
        if "\n\n" in a["adopted_text"].strip():
            sys.exit("FAIL: %s's adopted text is not one paragraph, as this generator was written against" % k)
    return d, adj


def change_table(d, adj):
    rows = ["### v8 → v9 (M8, John close, %s)" % DATE, "", "| Change | Why |", "|---|---|"]
    for p, cell in TABLE:
        a = adj[p]
        rated = ("rated %s by the adjudicator, as the proposer had estimated" % a["rating"]
                 if a["rating"] == a["proposer_estimate"] else
                 "rated %s by the adjudicator, where the proposer estimated %s" % (a["rating"], a["proposer_estimate"]))
        rows.append("| **%s** (%s) | Adopted by adjudication and %s. The measured cause in John is stated in the "
                    "text itself or in the adjudication record. |" % (cell, p, rated))
    r = d["rates"]
    rows.append("| Nothing rejected or deferred. No section changes. | Rates for this book: proposed %d, adopted %d, "
                "rejected %d, deferred %d, rated low-reward %d. All %d adopted texts were narrowed or corrected. |"
                % (r["proposed"], r["adopted"], r["rejected"], r["deferred"], r["low_reward"],
                   r["adopted_narrowed_or_corrected"]))
    return "\n".join(rows) + "\n\n"


def build():
    d, adj = load()
    text = SRC.read_bytes().decode("utf-8")
    head = "# BIBLE CHUNKING METHOD — v8\n"
    if not text.startswith(head):
        sys.exit("FAIL: v8 title line is not what this generator was written against")
    text = head.replace("v8", "v9") + text[len(head):]
    if len(HEADER_RE.findall(text)) != 1 or len(A_PROV.findall(text)) != 1:
        sys.exit("FAIL: the header or the provenance tail was not found exactly once")
    nrows = sum(1 for ln in ROWS.read_bytes().decode("utf-8").splitlines() if ln.strip())
    nrouted = sum(1 for ln in ROUTED.read_bytes().decode("utf-8").splitlines() if ln.strip())
    text = HEADER_RE.sub(lambda _m: HEADER_NEW % {"rows": nrows, "routed": nrouted, "prop": d["rates"]["proposed"],
                                                  "adopted": d["rates"]["adopted"], "v8": sha(SRC)}, text, count=1)
    pos = once(text, A_CHANGETABLE)
    text = text[:pos] + change_table(d, adj) + text[pos:]
    for a in PRE_ANCHORS:  # the numeral stays; the marker follows it
        text = replace_once(text, a, a[:3] + PRE + a[3:])
    text = after_paragraph(text, A_NOTPROVE, adj["John-P01"]["adopted_text"])
    text = at_section_end(text, NEXT_5, MARK_S5)
    text = at_section_end(text, NEXT_7, MARK_S7)
    text = after_paragraph(text, A_VALIDATOR, adj["John-P02"]["adopted_text"])
    text = after_paragraph(text, A_RULE5, adj["John-P04"]["adopted_text"])
    text = at_section_end(text, NEXT_9, MARK_S9)
    text = after_line(text, A_Q11, "12. " + adj["John-P05"]["adopted_text"])
    text = at_section_end(text, NEXT_13, MARK_S13)
    text = after_paragraph(text, A_BAN, POINTER_S19)
    text = after_paragraph(text, A_RATIO, adj["John-P03"]["adopted_text"])
    text = text.rstrip("\n") + "\n"
    text = append_s19_mark(text)
    bw = marked = 0
    for ln in text.splitlines():
        n = ln.lower().count("before the writer")
        bw += n
        if re.match(r"\d+\. \[pre-writer\] ", ln):
            marked += n
    tail = {"date": DATE, "adj_rel": ADJ_REL, "adj": ADJ_SHA, "prop_rel": PROP_REL, "prop": d["proposals_sha256"],
            "bw": bw, "bw_unmarked": bw - marked}
    text = A_PROV.sub(lambda _m: PROV_NEW % tail, text, count=1)
    carried(text, {k: ("12. " if k == "John-P05" else "") + adj[k]["adopted_text"] for k in WANT})
    return text.encode("utf-8")


def append_s19_mark(text):
    """§19 is the last numbered section: its end is the provenance heading, stepping back over a closing rule line."""
    return at_section_end(text, "## Provenance and limits of this version", MARK_S19)


if __name__ == "__main__":
    run(build, OUT, sys.argv)
