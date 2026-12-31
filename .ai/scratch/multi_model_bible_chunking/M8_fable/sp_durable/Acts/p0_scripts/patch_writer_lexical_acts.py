"""Draft the original-language layer (OW-45) and the open-sentence rule into Acts' writer template and builder.
Counted replacements on pinned inputs; writes drafts under OUT_DIR only. Model: Mark/p0_scripts/patch_writer_lexical_mark.py.
usage: patch_writer_lexical_acts.py WRITER_LANES_DIR OUT_DIR"""
import hashlib, sys
from pathlib import Path

WL, OUT = Path(sys.argv[1]), Path(sys.argv[2])
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
T_PIN = "f4b03b09fda3bb7342c16db138868dca85ce31f9e44a9b85c107e0f44d637959"
B_PIN12 = "d48b71a511ef"
SECTION = r'''## THE ORIGINAL-LANGUAGE LAYER (owner directive OW-45, binding on this book)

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
- List the Strong's numbers you looked up for the row in `strong_or_hebrew_tags_used`, and `lexical_layer.py` in
  `provenance`.

Tiers (OW-18, OW-45, C10). The layer prints a tier beside each fact, and it never raises a reading's tier:
- an occurrence count it prints as MEASURED is `[MEASURED]`; say which witness it counts;
- that a word stands in one named verse, in Acts or in another book, rests on the edition's own numbering: `[REPORTED]`;
- a lemma, a parsing, a gloss or an entry it prints as REPORTED is `[REPORTED]`;
- a link it prints as INFERRED, and every reading YOU draw from usage or grammar, is `[INFERRED]`. A grammatical label
  of your own, not copied from the layer, stays `[INFERRED]`;
- what it prints as ASSUMED, UNRESOLVED or contested is written as that in words, with `[ASSUMED]` or `[UNAVAILABLE]`,
  or left out;
- where the two editions tag an identical form differently, give both tags, pick neither, and rest no edge on them.

Form. The tier stands alone in its brackets, and the file name goes in `provenance`, never in prose. These pass:
"The verb «ἐποιησάμην» (1:1) is tagged aorist middle indicative [REPORTED]." and "G1096 occurs 126 times in RP's Acts
[MEASURED]." These fail the part validator: "[REPORTED: lexical_layer.py]", "(REPORTED)", and the file named in a
sentence.

24:7 has no lexical data: RP prints its 13 words only in ACT24.csv, which has no parsed copy upstream, so the layer marks
each one UNRESOLVED. A row that leans on a word there says the data is missing `[UNAVAILABLE]`, and any parsing or sense
you give for it is your own `[INFERRED]`. The layer also has no key for one parse code each at 5:15 and 24:5.

Limits. The witnesses are still the text: splice every Greek string from them, never from the layer.
`lemma` may print the Hebrew word behind a Greek one: name it by its Strong's number only, never copy Hebrew into a row
(fact 6). Fact 7 says how a row may cite another New Testament book's use of a word.

'''
T = [
    ("  run directly. Every other pinned tool is READ ONLY.",
     "  run directly. You may also run `SP\\Acts\\lexical\\lexical_layer.py`, in place and not as a copy: its `verse` and\n"
     "  `lemma` commands only, as the original-language section below says.\n"
     "  Every other pinned tool is READ ONLY.", 1),
    ("   and any other book named by the strategy are metadata in prose, never evidence.\n",
     "   and any other book named by the strategy are metadata in prose, never evidence. **One exception (OW-45):** in\n"
     "   `device_notes` you may cite where another New Testament book uses the same Greek word, as the layer's `lemma`\n"
     "   command prints it, to show the word's sense. Write that book's name in full, with the verse, tiered `[REPORTED]`.\n"
     "   It never decides a seam, gives Acts a figure, or leans on how another book was chunked. The part validator may\n"
     "   warn \"not an Acts verse\" or \"(E-65)\" for such a citation: list the warning in your report and leave the\n"
     "   citation. It fails any 8:37 or 15:34, which it reads as Acts' two unprinted verses: when the other\n"
     "   book's verse has one of those numbers, name the passage in words instead.\n", 1),
    ("## TASK\n", SECTION + "## TASK\n", 1),
    ("   - **C15** a tradition is named only with its attribution; reception never decides a seam.\n",
     "   - **C15** a tradition is named only with its attribution; reception never decides a seam.\n"
     "   - **Open sentence ends** (the lean quality check): when a row's last WEB verse does not end with `.`, `?` or `!`\n"
     "     (closing quotation marks aside), say in `boundary_rationale`, with the word \"continuation\", that the sentence\n"
     "     runs on past C:V (name the verse; never write \"next row\", which the register check flags). The book's last\n"
     "     row is exempt.\n", 1),
    ("strong_or_hebrew_tags_used     [] (Acts' witnesses carry no Hebrew)\n",
     "strong_or_hebrew_tags_used     list of the Strong's numbers you looked up for this row, as the layer prints them;\n"
     "                               no Hebrew or Greek letters\n", 1),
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
]


def patch(p, reps, ok):
    b = p.read_bytes()
    if not ok(sha(b)) or b"\r" in b:
        raise SystemExit("REFUSED: %s is not at its pin or holds CR" % p.name)
    s = b.decode("utf-8")
    for old, new, n in reps:
        if s.count(old) != n:
            raise SystemExit("REFUSED: %r matches %d, expected %d" % (old[:60], s.count(old), n))
        s = s.replace(old, new)
    q = OUT / p.name
    with open(q, "xb") as fh:
        fh.write(s.encode("utf-8"))
    print(q.name, sha(b)[:12], "->", sha(q.read_bytes()))


OUT.mkdir(parents=True, exist_ok=True)
patch(WL / "BRIEF_W.template.md", T, lambda d: d == T_PIN)
patch(WL / "build_writer_launch.py", B, lambda d: d.startswith(B_PIN12))
compile((OUT / "build_writer_launch.py").read_bytes(), "build_writer_launch.py", "exec")
