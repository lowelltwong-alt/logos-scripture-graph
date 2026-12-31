"""Port John's BRIEF_C1/C2 templates to Romans by count-asserted edits; writes rom_p0/lanes/BRIEF_C{1,2}.template.md."""
import hashlib, re
from pathlib import Path

SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
OUT = Path(__file__).resolve().parent / "lanes"

COMMON = [
    ("JOHN PHASE 0", "ROMANS PHASE 0", 1),
    ("`john_strategy_check_", "`rom_strategy_check_", 2),
    ("book strategy for John.", "book strategy for Romans.", 1),
    ("`book_strategy_John.a1.md`, with its plan `strategy_plan_John.a1.json`",
     "`book_strategy_Rom.a1.md`, with its plan `strategy_plan_Rom.a1.json`", 1),
]
C1 = COMMON + [
    ("every statement of fact the candidate makes about John", "", 0),
    ("Every statement of fact the candidate makes about John,", "Every statement of fact the candidate makes about Romans,", 1),
    ("You do not judge its reading of the Gospel's narrative and discourse.",
     "You do not judge its reading of the letter's argument.", 1),
    ("`_validate_strategy_john.py`", "`_validate_strategy_rom.py`", 1),
    ("all 879 WEB verses", "all 433 WEB verses", 1),
    ("     SBLGNT prints no 5:4, so `sbl:John.5.4` is a violation.",
     "     SBLGNT prints no 14:24-26, so `sbl:Rom.14.24` is a violation. 16:25 is not a verse on any face, so any token\n"
     "     naming it is a violation.", 1),
    ("`John_rp.txt` and `John_sbl.txt`", "`Rom_rp.txt` and `Rom_sbl.txt`", 1),
    ("`pmarks_John.json`", "`pmarks_Rom.json`", 2),
    ("   - Measure what the two witnesses do at 5:3b-4 and across 7:53-8:11. Check that the md states it truly. RP's alternate\n"
     "     PA text and the SBLGNT apparatus are not staged: flag any claim about either that the md tiers as MEASURED.\n",
     "   - Measure what the two witnesses and the WEB do at 14:23-26, at 16:20-24 and at the WEB's 16:25 marker. Check that\n"
     "     the md states it truly. The SBLGNT apparatus, other editions and the doxology's other placements are not staged:\n"
     "     flag any claim about them that the md tiers as MEASURED. The staged SBLGNT prints 16:24 inside a critical-sign\n"
     "     span and no doxology; flag any sentence that states, as measured, what the published edition reads instead.\n", 1),
    ("   - Check that the md states truly how rows treat each Hebrew or Aramaic word it names with its gloss. Slice each.\n",
     "   - Check that the md states truly how rows treat each scripture quotation and catena it names: its extent, and the\n"
     "     source the text itself names. Slice each.\n", 1),
    ("`john_device_inventory.json`", "`rom_device_inventory.json`", 1),
    ("   - Every claim about marks agrees with",
     "   - The candidate's report says the inventory's citation family misses 9 formula-opened quotations (4:18 9:9 9:25\n"
     "     10:6 10:8 11:4 13:9 15:10 15:11) and its question family 8 question forms (3:3 3:27 3:31 4:3 4:10 10:14 10:18\n"
     "     10:19). Re-measure both claims by script, verse by verse, and say which are true.\n"
     "   - Every claim about marks agrees with", 1),
    ("`john_measured`", "`rom_measured`", 1),
    ("`John_web_clean.txt`", "`Rom_web_clean.txt`", 1),
    ("`John_rp.txt`, or of `John_sbl.txt`", "`Rom_rp.txt`, or of `Rom_sbl.txt`", 1),
    ("readiness record's 10 prepared scrutiny targets", "readiness record's 9 prepared scrutiny targets", 1),
    ("device inventory's 7 `for_fable_end_review` items", "device inventory's 5 `for_fable_end_review` items", 1),
    ("the hardness file's John entry", "the hardness file's Romans entry", 1),
]
C2 = COMMON + [
    ("where the Gospel's units turn.", "where the letter's units turn.", 1),
    ("every place you judge a unit of the Gospel turns, on the WEB face. Numbering is at offset zero (SBLGNT prints\n"
     "  no 5:4), so write no dual.",
     "every place you judge a unit of the letter turns, on the WEB face. Numbering is at offset zero (SBLGNT prints\n"
     "  no 14:24-26, and 16:25 is not a verse), so write no dual.", 1),
    ("For\n  example, test the Gospel's own transition and time formulas against discourses that outrun them.",
     "For\n  example, test the letter's own question, appeal and doxology formulae against arguments that outrun them.", 1),
    ("Include where a speech ends and the narrator's\n  comment begins.",
     "Include where the interlocutor's voice ends and the\n  answer begins, and where a quotation or catena ends.", 1),
    ("Check how the md has writers decide where a speech ends.",
     "Check how the md has writers decide where an interlocutor's words or a quotation end.", 1),
    ("Read the hardness file's John entry, lines 210-241 only.",
     "Read the hardness file's Romans entry, lines 279-311 only.", 1),
    ("Examples are positions on 1:1c and 1:18,\n     on baptism at 3:5, on the Eucharist at 6:51-58, on the Filioque at 15:26, on Peter at 21:15-17, or on\n"
     "     the canonicity of 7:53-8:11.",
     "Examples are positions on justification by faith and\n     3:28, on 3:22 and 3:26, on 5:12, on the \"I\" of 7:7-25, on election in 9:6-29, on Israel at 11:26, on 13:1-7,\n"
     "     on 1:26-27, on the name at 16:7, or on the doxology's original position.", 1),
    ("among them RP's alternate PA text and the PA's other manuscript placements;",
     "among them the doxology's other placements and the 14-, 15- and 16-chapter forms;", 1),
    ("(the PA elsewhere; chapter 6 before 5)", "(the doxology at 16:25-27; chapter 16 as a separate letter)", 1),
    ("10. **Calendar onsets.**", "10. **Device onsets.**", 1),
    ("whether a calendar reference may open a unit", "whether a device (a diatribe question, an appeal or disclosure\n"
     "      formula, a vocative, an inferential transition) may open a unit", 1),
    ("the rule is drawn from the Gospel's own text;", "the rule is drawn from the letter's own text;", 1),
    ("`part_plan`, `calendar_onsets`;", "`part_plan`, `device_onsets`;", 1),
]
for name, edits in (("C1", C1), ("C2", C2)):
    src = SP / "John" / "phase0_lanes" / ("BRIEF_%s.template.md" % name)
    b = src.read_bytes()
    assert b.count(b"\r") == 0
    s = b.decode("utf-8")
    for old, new, n in edits:
        assert s.count(old) == n, (name, old[:70], s.count(old), n)
        if n:
            s = s.replace(old, new)
    left = [ln for ln in s.split("\n") if re.search(r"John|Gospel|5:4|7:53|8:11|\bPA\b|879|Hebrew|Aramaic|calendar", ln)]
    assert not left, (name, left)
    out = OUT / ("BRIEF_%s.template.md" % name)
    out.write_bytes(s.encode("utf-8"))
    print(name, hashlib.sha256(b).hexdigest()[:12], "->", hashlib.sha256(s.encode("utf-8")).hexdigest()[:12], len(s.split("\n")))
