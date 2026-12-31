"""Render ROMANS_DISPUTES.v1.md from disputes_data.v1.jsonl.

Opens one input, <out-root>/disputes/disputes_data.v1.jsonl, and writes one output, <out-root>/disputes/ROMANS_DISPUTES.v1.md.
No clock, no directory scan, no network. --book-root is accepted for a common command line; the renderer does not need it.
"""
import argparse
import json

DATA = "disputes/disputes_data.v1.jsonl"
MD = "disputes/ROMANS_DISPUTES.v1.md"
SUMMARY = "Summary written 2026-12-14 by claude-opus-5-5 from the records named below."
LATER = "Summary written 2026-12-22 by claude-opus-5-6 from the records named below."
PARTS = [("writer", "1. What the writer decided, and why"), ("objections", "2. What the reviewers objected"),
         ("greek", "3. The Greek: where the editions, the parsings or the reviewers differ"),
         ("escalation", "4. How it went up"), ("ruling", "5. The ruling"), ("change", "6. What changed"),
         ("open", "7. What is still open")]
WORDS = {"medium_low": "fairly low", None: "no passage opens here now"}

HEAD = """# How the hard boundary decisions of Romans were made

This record tells why the passages of Romans begin and end where they do, at every place where somebody doubted it. It changes
nothing and judges nothing. It was made from the files of the review by a model that took part in neither the writing nor the
reviewing of these passages, so that a later reader can see the best case on each side and where a better attempt could start.

## Who did what

- **The writer.** Nine writers (claude-opus-5-5) each divided one stretch of the letter into passages and wrote down the
  reasons, the best boundary they had rejected, and how sure they were.
- **The two reviewers.** "One reviewer" and "the other reviewer" are two separate readings of each stretch: a first lens
  (claude-opus-5-5) and an original-language lens (claude-fable-5-2). Neither saw the other's work.
- **The boss.** Every ruling was made by claude-fable-5-2: one for questions that touch the whole class of cases, one for each
  stretch, a second one for the three stretches that had to be repaired, and one for the book as a whole.
- **No second-level reviewer.** Romans had no separate second-level review between the reviewers and the boss. Where a
  record of that kind would stand in another book, it does not exist here.
- All of these models come from one provider. When they agree, that is one voice and not several independent witnesses.

## How to read an entry

- The order is hardest first: boundaries that the review changed, then places where the extent of a passage was disputed or
  its grade is low, then places the plan or a ruling names as disputed. Inside each group the order is this record's own
  judgment.
- “Curly marks” hold an exact quotation from a file, and the number in square brackets names that file in the entry's
  trail. "Straight marks" hold an English gloss or rendering of the biblical text, or a word that is being talked about. The
  glosses are this record's own plain renderings.
- Greek stands with its verse and its edition. **RP** is the Byzantine text of Robinson and Pierpont, the base text here.
  **SBLGNT** is the SBL Greek New Testament, the second edition. The small signs that SBLGNT prints around a word to mark a
  variant are left out. A grammar label after a Greek word, such as "verb, future active indicative", is copied from the
  parsing file of that edition, in plain words.
- Differences that only concern spelling, accents or the shortening of a word are passed over unless a reviewer raised them.
- **THIN** means that the files hold only a thin reason for the boundary, and the entry says what is missing. **UNAVAILABLE**
  means that a step was not recorded.
- In the trail, "dismissed" at a second ruling mostly means that the point had been repaired and was closed. The ruling file gives
  the reason in each case.
- The confidence grades are high, medium, fairly low (the files write `medium_low`) and low.
- How sure this record is of itself: quotations and Greek are copied out of the files (EXTRACTED) and were checked by
  `check_disputes.py`; the plain sentences around them are this lane's summary (INFERRED); grammar labels are repeated from the
  parsing files (REPORTED).

## Words that the quotations use

| word | meaning |
|---|---|
| strategy, plan | the written plan for dividing Romans, made before the writers began |
| row | one passage with its reasons |
| seam, edge | the boundary between two passages, written as two verses: 2:5/2:6 |
| parent, parent seam | a main section of the letter, and the boundary between two main sections |
| onset, close | the opening and the ending of a passage |
| near side, far side | the text before a boundary and the text after it |
| rival | the best other place for a boundary |
| witness | a Greek edition |
| bytes | the exact characters of a text |
| device, formula | a fixed phrase that often opens or closes a passage, such as "what then shall we say?" |
| device-onset verse | a verse that begins with such an opening phrase |
| stem | the part of a word that stays the same when its ending changes |
| gar, de, oun, ara oun, dio, dia touto, kai touto | Greek joining words: "for", "but" or "now", "then", "so then", "therefore", "for this reason", "and this" |
| me genoito | "may it not be!", Paul's sharp answer to his own question |
| nyni de | "but now" |
| hina | "in order that" |
| vocative | a word of direct address, such as "brothers" |
| inclusio | a frame made by the same word at the start and at the end |
| catena | a chain of quotations |
| doxology | words of praise to God, often ending in "amen" |
| frontier flag | the mark that a passage has an unsettled edge |
| pilcrow | a paragraph mark that an edition prints |
| fix-up, correction | a repair that the boss ordered or wrote |
| tier, EXTRACTED, MEASURED, INFERRED, REPORTED, ASSUMED | labels that say how a statement is known: copied, counted, concluded, told by a source, or supposed |

"""

TAIL = """## Sources of the biblical text

- Greek, RP: *The New Testament in the Original Greek: Byzantine Textform*, ed. Maurice A. Robinson and William G. Pierpont.
  Released by its editors to the public domain (Unlicense).
- Greek, SBLGNT: *The Greek New Testament: SBL Edition*, ed. Michael W. Holmes. Copyright Society of Biblical Literature and
  Logos Bible Software. Licensed under CC BY 4.0.
- English glosses are this record's own. Where the files quote an English version it is the World English Bible (public domain).

**Added 2026-12-22.** This file describes the book as it was closed on 2026-12-14, with 86 passages. On 2026-12-22 Lowell, who owns this work, joined 9:19-24 with 9:25-29 and 11:16-21 with 11:22-24. The book now has 84 passages, and the boundaries 9:24/9:25 and 11:21/11:22 are gone from it. Entry 29, for 9:24/9:25, was written that day in place of a short entry. Entry 7 tells the story of 11:21/11:22 as it was on 2026-12-14; only the line it copies from the seam index is of 2026-12-22. The decisions, their reasons and what they answered are in `decision_trail/owner_decisions.v1.json`; the current account of every hard decision is in `disputes.json`.
"""


def conf(c):
    return WORDS.get(c, c)


def fence(seams):
    return ", ".join(seams)


def status_lines(d):
    out = []
    for s in d["status"]:
        a = "stood" if s["in_writer_rows"] else "did not stand"
        b = "stands" if s["in_final_rows"] else "does not stand"
        t = "%s %s in the writer's version and %s now" % (s["seam"], a, b)
        if s["in_final_rows"]:
            t += " (confidence of the passage that opens there: %s)" % conf(s["final_confidence_of_row_opening_here"])
        out.append(t)
    return "Copied from the seam index: " + "; ".join(out) + "."


def findings_line(d):
    if not d["findings"]:
        return "No reviewer finding is recorded at these seams."
    out = []
    for f in d["findings"]:
        t = "`%s` (%s on %s, `%s`; first ruling: %s" % (f["finding"], f["kind"], f["row"], f["field"], f["first"])
        if f["first_ref"] is not None:
            t += " %s" % f["first_ref"]
        if f["second"]:
            t += "; second ruling: " + ", ".join(f["second"])
        out.append(t + ")")
    return "Findings on the passages at these seams: " + "; ".join(out) + "."


def row_line(d):
    w, r = [], []
    for s in d["status"]:
        for x in s["writer_rows"]:
            if x not in w:
                w.append(x)
        for x in s["reviewed_rows"]:
            if x not in r:
                r.append(x)
    return "Rows with an edge at these seams: in the writer's version %s; in the reviewed version %s." % (", ".join(w) or "none", ", ".join(r) or "none")


def render(objs):
    full = [o for o in objs if o["kind"] == "full"]
    short = [o for o in objs if o["kind"] == "short"]
    none = [o for o in objs if o["kind"] == "not_questioned"]
    out = [HEAD]
    n = sum(len(o["seams"]) for o in full)
    out.append("## Contents\n\n%d full entries on %d seams, %d short entries, and %d seams whose reason for the boundary nobody questioned.\n" % (
        len(full), n, len(short), sum(len(o["seams"]) for o in none)))
    for o in full:
        out.append("%d. %s%s" % (o["entry"], o["title"], " (THIN)" if o["thin"] else ""))
    out.append("\n## Find a verse\n\nEvery boundary in the order of the letter, with the place where it is told. The number is the full entry.\n")
    where = [(s, "entry %d" % o["entry"] if o["kind"] == "full" else "short" if o["kind"] == "short" else "not questioned") for o in objs for s in o["seams"]]
    chapters = {}
    for s, w in sorted(where, key=lambda x: [int(n) for n in x[0].split("/")[0].split(":")]):
        chapters.setdefault(int(s.split(":")[0]), []).append("%s %s" % (s, w))
    for c in sorted(chapters):
        out.append("- **Chapter %d:** %s" % (c, "; ".join(chapters[c])))
    out.append("\n## Full entries\n")
    for o in full:
        out.append("### Entry %d. %s\n" % (o["entry"], o["title"]))
        out.append("Seams: %s. Best rival as the record stands now: %s.\n" % (fence(o["seams"]), o["rival_text"]))
        if o["thin"]:
            out.append("**THIN:** %s.\n" % o["thin"])
        out.append("#### The story\n\n%s\n\n%s\n" % (o["story"], LATER if o.get("written") == "2026-12-22" else SUMMARY))
        for k, t in PARTS:
            out.append("#### %s\n" % t)
            ps = o["parts"][k]["paragraphs"]
            if k == "objections" and len(ps) > 1:
                out.extend("- " + p for p in ps)
                out.append("")
            else:
                out.extend(p + "\n" for p in ps)
            if k == "change":
                out.append(status_lines(o) + "\n")
        out.append("#### 8. The trail\n")
        out.append("Paths run from the book folder `Rom`; the numbers are the ones used above.\n")
        for t in o["trail"]:
            out.append("- [%d] `%s` `%s`" % (t["n"], t["path"], t["sha256"][:12]))
        out.append("- " + row_line(o))
        out.append("- " + findings_line(o) + "\n")
    out.append("## Short entries\n\nAt these seams a reviewer questioned a reason, a label or a fact, and nobody asked for the boundary to move. A point "
               "that concerns a passage with two edges is counted at both, so some answers speak of the neighbouring edge.\n")
    for o in short:
        out.append("- **%s** (%s). Questioned: %s. Answer: %s. Ruling: %s" % (
            o["seams"][0], conf(o["confidence"]), o["questioned"], o["answered"],
            ", ".join("`%s` `%s`" % (t["path"], t["sha256"][:12]) for t in o["trail"])))
    out.append("\n## Seams whose reason for the boundary nobody questioned\n")
    for o in none:
        out.append("%s. Source: `%s` `%s`." % (fence(o["seams"]), o["trail"][0]["path"], o["trail"][0]["sha256"][:12]))
        out.append("\n%s\n" % o["note"])
    out.append(TAIL)
    return "\n".join(out)


def load(path):
    with open(path, "rb") as f:
        return [json.loads(x) for x in f.read().decode("utf-8").split("\n") if x]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--book-root", required=False)
    ap.add_argument("--out-root", required=True)
    a = ap.parse_args()
    root = a.out_root.rstrip("/\\")
    md = render(load(root + "/" + DATA))
    with open(root + "/" + MD, "wb") as f:
        f.write(md.encode("utf-8"))
    print("rendered", len(md.encode("utf-8")), "bytes")


if __name__ == "__main__":
    main()
