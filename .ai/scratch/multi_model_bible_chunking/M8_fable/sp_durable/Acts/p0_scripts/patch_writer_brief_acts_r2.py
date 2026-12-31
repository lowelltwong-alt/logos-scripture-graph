"""Acts' writer brief and builder, round 2. Replaces p0_scripts/patch_writer_lexical_acts.py (never installed).
The layer section follows Revelation's LAYER RULES (Rev/phase0_landed/R3/review/BRIEF_L2.template.md) in Matthew's wording,
with Acts' own figures, Acts' bracket tiers and the 24:7 gap; the section on real reasons is the owner's order of 2026-12-14
as Matthew's brief gives it; the church-teaching rule is the M8 orchestrator's line, verbatim (R40, R41). Every figure and
every example is read here from Acts' files and refused if false. Writes drafts only.
usage: patch_writer_brief_acts_r2.py SP LEX_DIR FIG_JSON PARSE_JSON OUT_DIR"""
import hashlib, json, sys
from pathlib import Path
SP, LEX, FIG, PDJ, OUT = map(Path, sys.argv[1:6])
WL = SP / "Acts/writer_lanes"
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
T_PIN, B_PIN = "f4b03b09fda3bb7342c16db138868dca85ce31f9e44a9b85c107e0f44d637959", "d48b71a511ef"
f, pd = json.loads(FIG.read_text(encoding="utf-8")), json.loads(PDJ.read_text(encoding="utf-8"))
W = [json.loads(x) for x in (LEX / "acts_words.v1.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
PM = json.loads((SP / "Acts/pmarks_Acts.json").read_text(encoding="utf-8"))


def must(ok, what):
    if not ok: raise SystemExit("REFUSED: " + what)


wsha = sha((LEX / "acts_words.v1.jsonl").read_bytes())
must(f["words_sha256"] == pd["words_sha256"] == wsha, "the figures are from another build")
verses = sorted({e["verse"] for e in pd["entries"]}, key=lambda x: tuple(map(int, x.split(":"))))
w11 = [w for w in W if w["witness"] == "rp" and w["ref"] == "Acts.1.1" and w["parse_code"]["value"] == "V-AMI-1S"]
must(len(w11) == 1, "1:1 holds no single V-AMI-1S")
must(any(r.replace("Acts.", "").replace(".", ":") == "6:8" for r in PM["rp_paragraph_starts"]), "RP has no paragraph mark at 6:8")
must(f["G2411"]["sbl"] == 0 and f["G2411"]["rp"] and f["G2411"]["contested"], "G2411 is not the example")
und = [w for w in W if w["parse_decoded"]["tier"] == "UNRESOLVED"]
must(sorted({w["ref"] for w in und}) == ["Acts.24.5", "Acts.24.7", "Acts.5.15"] and len(und) == f["undecoded"], "undecoded words moved")
kk = [w for w in W if w["witness"] == "rp" and str(w["parse_code"]["value"]).endswith("-K") and "omparative" in json.dumps(w["parse_decoded"].get("value"))]
k1, k2 = ([w["token"].strip(" ,.;·") for w in kk if w["ref"] == r] for r in ("Acts.7.4", "Acts.10.26"))
must(len(kk) == 18 and len(k1) == len(k2) == 1, "the -K words moved")
LIST = ""
for i in range(0, len(verses), 13):
    LIST += ("  " if i else "") + ", ".join(verses[i:i + 13]) + (",\n" if i + 13 < len(verses) else "")

LAYER = r'''## THE ORIGINAL-LANGUAGE LAYER (owner directive OW-45, binding on this book)

The owner ordered that the campaign read the Greek words themselves: their grammar, the range of their meaning, how
they were used, and how the Bible itself uses them, so that Scripture interprets Scripture. `SP\Acts\lexical` holds
that layer for Acts, built on both Greek witnesses. You run two commands, in place; both only print:

- `python -I -X utf8 -B SP\Acts\lexical\lexical_layer.py verse --book Acts 6.8`: every word of the verse in RP and in
  SBLGNT, with its lemma, Strong's number, parsing and gloss;
- `python -I -X utf8 -B SP\Acts\lexical\lexical_layer.py lemma --book Acts G1096`: one word's lexicon entry and every
  place it occurs, in Acts first and then in the New Testament.

Never run `build` or `--selftest`. The output is long: have a script of yours run the command for many verses or words
at once, save the output under `{{OUT}}\work\` and print only the lines you need.

What you owe each row:
- Run `verse` on the row's first verse and on the verse after its last. Read the words that carry the edge: the main
  verb and its form, the connective, a change of subject, person or place.
- Run `lemma` before a warrant, a rival or a `device_notes` sentence leans on what a Greek word means or on its
  recurrence. Read how Scripture uses the word before you lean on a one-word gloss.
- List the Strong's numbers you looked up for the row in `strong_or_hebrew_tags_used`, all of them and no others (a bare
  number there never counts as repeated wording), and put `lexical_layer.py` in `provenance`.

Tiers (OW-18, OW-45, C10). The layer prints a tier beside each fact, and it never raises a reading's tier. Each link's own
printed tier is the authority over any summary:
- an occurrence count it prints as MEASURED is `[MEASURED]`; say which witness it counts;
- that a word stands in one named verse, in Acts or in another book, rests on the edition's own numbering: `[REPORTED]`;
- a lemma, a parsing, a gloss or an entry it prints as REPORTED is `[REPORTED]`, with the lexicon named for a gloss or an
  entry;
- an SBLGNT word's Strong's number, and any entry or gloss reached through it, is `[INFERRED]`; so is every reading YOU
  draw from usage or grammar, and a grammatical label of your own, not copied from the layer;
- what it prints as ASSUMED, UNRESOLVED or contested is written as that in words, with `[ASSUMED]` or `[UNAVAILABLE]`, or
  left out. The vocative case of @VOC@ SBLGNT words is the layer's own assumption `[ASSUMED]`.

Form. The tier stands alone in its brackets, and the file name goes in `provenance`, never in prose. These pass:
"The verb «@V11@» (rp:Acts.1.1) is tagged aorist middle indicative [REPORTED]." and "G1096 occurs @O1096@ times in RP's
Acts [MEASURED]." These fail the part validator: "[REPORTED: lexical_layer.py]", "(REPORTED)", and the file named in a
sentence. The examples show the form only; each figure in your rows comes from your own run of the command.

What the layer cannot carry (from Fable's ruling on it, binding here; the figures are Acts', MEASURED):
- **Counts in Acts.** Cite `rp occurrences`. Cite `sbl occurrences` only for a word with no `sbl contested` words: @CON@
  lemmas have them, and G2411 (the temple) prints an SBLGNT count of 0 beside @C2411@ contested words, while RP counts
  @O2411@. Never conclude from counts that the two texts differ; compare the texts.
- **New Testament totals** belong to one edition and are never "the word's New Testament count". Ignore the `NT set B`
  line, its total and its zero alike. No New Testament total goes into a row (fact 7).
- **Case, gender, number, person or mood.** Before a claim rests on one, read the word in BOTH witnesses. The two
  editions parse an identical form differently at @NPD@ word pairs, in these verses: @LIST@.
  There, cite both parsings, say they disagree and choose neither (the owner's lens rule). If one of your seams leans on
  such a word, say so in `boundary_rationale`, set `frontier_flag_considered` true, and list the verse in your final
  message under `end_review`. A different tense or voice label is only the two schemes' naming.
- **"Comparative" on a code ending in -K** is a slip of the layer's key: it marks @NK@ RP words fused with the word for
  "and", such as «@K1@» (7:4) and «@K2@» (10:26). None is a comparative; say it joins "and" to the next word.
- **A lemma that differs** between the witnesses is an editor's convention, never a textual difference.
- **An INFERRED link** may point you to an entry. Alone it carries no boundary and no claim about meaning. A contested
  number or an UNRESOLVED field is never the word's meaning.
- **24:7 has no word data.** RP prints its 13 words only in a separate file, which has no parsed copy, so the layer marks
  each one UNRESOLVED. A row that leans on a word there says the data is missing `[UNAVAILABLE]`; any parsing or sense you
  give for it is your own `[INFERRED]`. One word each at 5:15 and 24:5 has a parse code the layer has no key for: do not
  decode it.
- **An Abbott-Smith entry whose header reads `key K_AS_LEMMA_UNNUMBERED`** was joined to the word by spelling alone. The
  layer prints REPORTED, which covers the entry's text only: that it belongs to this word is `[INFERRED]`. Say so, or
  leave the entry out.
- **A gloss is the named lexicon's claim.** For how a word was used in its own time, LSJ is the only staged source.
  Papyri and Old Testament usage counts are UNAVAILABLE.
- **No Hebrew link printed** does not mean "no Hebrew background". A Hebrew link marked `ambiguous_by_letter` names a
  number that several Hebrew words share: say the word is not chosen, and pick none. An entry marked `aug_relation
  other_letter` belongs to a different Hebrew word. Name a Hebrew word by its Strong's number only, and never copy
  Hebrew into a row (fact 6).

Limits:
- The witnesses are still the text: splice every Greek string from them, never from the layer.
- A fact you know from general background, such as geography, custom or history, with no source named in the sentence, is
  `[ASSUMED]`.

'''
for k, v in {"@VOC@": f["assumed_vocatives"]["sbl"], "@V11@": w11[0]["token"].strip(" ,.;·"), "@O1096@": f["G1096"]["rp"], "@CON@": f["lemmas_with_contested_sbl"],
             "@C2411@": f["G2411"]["contested"], "@O2411@": f["G2411"]["rp"], "@NPD@": len(pd["entries"]), "@LIST@": LIST, "@NK@": len(kk), "@K1@": k1[0], "@K2@": k2[0]}.items():
    must(LAYER.count(k) == 1, "marker " + k); LAYER = LAYER.replace(k, str(v))
REASONS = r'''## THE REASONS MUST BE REAL (the owner's order, 2026-12-14)

In the owner's words: "make sure those reason are real and easy to find. not thin check the box answers". Someone who was
not here must see from the row alone why the boundary stands, what nearly won, and how to tell if you were wrong. A reason
is real when it could only be about this passage.

- **Quote the seam.** `boundary_rationale` quotes the words that close the unit before and the words that open this one,
  each with its verse, and says what changes between them. Greek is spliced (see GREEK); English stands in “ ” and is
  sliced by your script from `Acts_web_clean.txt`. Do the same at the unit's end. Describing the verse before is not
  quoting it: the part validator refuses a row whose `boundary_rationale` quotes fewer than two words of the verse before
  the unit (K14). If you quote that verse in Greek and SBLGNT differs there, C7 asks for SBLGNT's reading too.
- **Name the rival.** `strongest_rejected_alternative` names the best boundary you did not take by its verse, gives the
  strongest argument for it, and then says what defeats it. There is always a nearest rival: the next change of scene or
  speaker, the next paragraph mark, or joining the unit to its neighbour. The part validator refuses one with no verse
  (K12).
- **Say the doubt.** If `confidence` is not `high`, or the boundary was close, the row says what the doubt is, why the
  rival lost, and what evidence would change the decision. The book's record of hard decisions is built from that later.
- **Say where the break really falls.** A span ends on whole verses. Where the real break falls inside a verse, say so in
  the row's prose and quote the words it falls between. Add no field for it.
- **Never reuse a sentence.** The validator refuses a reason sentence that stands in two rows (K13) and warns when only the
  verse numbers differ. If a reason would fit another passage, it is not yet a reason.
- **Do not pad.** If the evidence is thin, say so in plain words and lower the confidence.
- **Never change a row only to quiet a check.** Do not shorten a word list, drop a number or a signal, or reword a true
  statement into a vaguer one to get past a tool. **If a check looks wrong, stop and report it, and never trim a true
  entry to make a row pass.** That includes a Strong's number you looked up. Leave the row right and the check red,
  finish the rest, and name the check in your final message.
- **Keep your evidence.** Any count or comparison a row leans on comes from a script of yours in `{{OUT}}\work\`, which
  names its inputs by exact path and saves its output there. Your final message says which script and output stand
  behind which rows; the orchestrator files them with the rows.

**Required disclosures are where stock wording grows.** Twelve writers work on this book without seeing each other, and
the same seven words in ten rows of the whole book is a failure (`ngram7.py`). Digits and commas do not break a run, so two
lists side by side read as one long stock phrase. Tie each paragraph mark, sign verse and closure to its passage with a
word that belongs only there, every six words or so, as in "an RP pilcrow stands at 6:8, where Stephen first acts". This
holds in `observed_substrate_signals` as much as in `device_notes`. Change the wording only, never the facts disclosed.
USED-RUNS: no part has landed yet.

## CHURCH TEACHING STAYS OUT (the M8 orchestrator's rule, R40 and R41, 2026-12-15; binding)

Don't state what a church, tradition or school teaches unless you quote a source saved in the project and name it. Where a reading is disputed, say what in the words is read two ways, or leave it out. A boundary rests on the text itself: its words, its structure and other Scripture.

No such source is saved for Acts, so no row says what any church, tradition or school holds, in any field and at any tier.
"Traditions differ" alone is the same claim and is left out too. The part validator warns (C15-TEACHING) when a sentence
reads like one; take the claim out and keep the question with its reason in the words of the text.

'''
T = [
    ("# WRITER BRIEF: candidate chunk rows for Acts, part {{PART}} (M8_fable, m8-mesh-r3)\n",
     "# WRITER BRIEF: candidate chunk rows for Acts, part {{PART}} (M8_fable, m8-mesh-r3)\n\nLANE-MODEL: claude-opus-5-5\n", 1),
    ("  run directly. Every other pinned tool is READ ONLY.",
     "  run directly. You may also run `SP\\Acts\\lexical\\lexical_layer.py`, in place and not as a copy: its `verse` and\n"
     "  `lemma` commands only, as the original-language section below says.\n  Every other pinned tool is READ ONLY.", 1),
    ("claims about them are REPORTED or UNAVAILABLE, and cross-tradition material is prose metadata only\n   (strategy §4).",
     "claims about them are REPORTED or UNAVAILABLE, in prose only (strategy §4). What a church, tradition or\n   school teaches is left out (C15).", 1),
    ("   and any other book named by the strategy are metadata in prose, never evidence.\n",
     "   and any other book named by the strategy are metadata in prose, never evidence. **One exception (OW-45):** in\n"
     "   `device_notes` you may cite where another New Testament book uses the same Greek word, as the layer's `lemma`\n"
     "   command prints it, to show the word's sense. Write that book's name in full, with the verse, tiered `[REPORTED]`.\n"
     "   It never decides a seam, gives Acts a figure, or leans on how another book was chunked. The part validator may\n"
     "   warn \"not an Acts verse\" or \"(E-65)\" for such a citation: list the warning in your report and leave the\n"
     "   citation. It fails any 8:37 or 15:34, which it reads as Acts' two unprinted verses: when the other\n"
     "   book's verse has one of those numbers, name the passage in words instead.\n", 1),
    ("C5 (retold accounts) and C15 (reception neutrality) are", "C5 (retold accounts) and C15 (disputed readings) are", 1),
    ("## TASK\n", LAYER + REASONS + "## TASK\n", 1),
    ("   - **C15** a tradition is named only with its attribution; reception never decides a seam.\n",
     "   - **C15** no row says what a church, tradition or school teaches; a disputed reading is given as what in the words\n"
     "     is read two ways, or left out, and never decides a seam.\n"
     "   - **Open sentence ends** (the lean quality check): when a row's last WEB verse does not end with `.`, `?` or `!`\n"
     "     (closing quotation marks aside), say in `boundary_rationale`, with the word \"continuation\", that the sentence\n"
     "     runs on past C:V (name the verse; never write \"next row\", which the register check flags). The book's last\n"
     "     row is exempt.\n", 1),
    ("strong_or_hebrew_tags_used     [] (Acts' witnesses carry no Hebrew)\n",
     "strong_or_hebrew_tags_used     list of the Strong's numbers you looked up for this row, as the layer prints them;\n"
     "                               no Hebrew or Greek letters\n", 1),
    ("strongest_rejected_alternative the best boundary you did NOT take, and why, with its tier\n",
     "strongest_rejected_alternative the best boundary you did NOT take, named by its verse, the strongest case for it, and what\n"
     "                               defeats it, with its tier\n", 1),
    (' "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}],\n',
     ' "unresolved_uncertainty":[{"what":"...","why_it_matters":"..."}],\n'
     ' "row_evidence":[{"rows":["{{PART}}-001"],"script":"work\\\\<name>.py","output":"work\\\\<name>.json"}],\n'
     ' "end_review":[{"verse":"C:V","why":"the two editions parse the word differently, or a question for the end review"}],\n', 1),
    ("Budget: about 80 tool calls.", "Budget: about 90 tool calls.", 1),
]
B = [
    ('        + [("Acts/writer_lanes/_validate_writer_part_acts.py", "RUN on a private copy", "the part validator")])\n',
     '        + [("Acts/writer_lanes/_validate_writer_part_acts.py", "RUN on a private copy", "the part validator"),\n'
     '           ("Acts/lexical/lexical_layer.py", "RUN in place, its `verse` and `lemma` commands only (both only print); "\n'
     '            "never `build` or `--selftest`", "the original-language layer (OW-45)"),\n'
     '           ("Acts/lexical/MANIFEST.v1.json", "READ only through the layer\'s two commands", "the digests the layer "\n'
     '            "checks its data against"),\n'
     '           ("Acts/lexical/acts_words.v1.jsonl", "READ only through the layer\'s two commands", "the layer\'s words, per "\n'
     '            "witness"),\n'
     '           ("Acts/lexical/acts_lemmas.v1.jsonl", "READ only through the layer\'s two commands", "the layer\'s lemmas and "\n'
     '            "their occurrences")])\n', 1),
    ("    ctx = _grant() + (worker_block(M8), plan, strat)", '    ctx = _grant("writer") + (worker_block(M8), plan, strat)   # OW-49: the message names the lane\'s role', 1),
]


def patch(p, reps, ok):
    b = p.read_bytes()
    must(ok(sha(b)) and b"\r" not in b, "%s is not at its pin" % p.name)
    s = b.decode("utf-8")
    for old, new, n in reps:
        must(s.count(old) == n, "%r matches %d, expected %d" % (old[:60], s.count(old), n))
        s = s.replace(old, new)
    must("@" not in s.replace("`@`", "") or p.suffix == ".py", "a marker remains")
    (OUT / p.name).write_bytes(s.encode("utf-8")); print(p.name, sha(b)[:12], "->", sha(s.encode("utf-8")))


OUT.mkdir(parents=True, exist_ok=True)
patch(WL / "BRIEF_W.template.md", T, lambda d: d == T_PIN)
patch(WL / "build_writer_launch.py", B, lambda d: d.startswith(B_PIN))
compile((OUT / "build_writer_launch.py").read_bytes(), "build_writer_launch.py", "exec")
