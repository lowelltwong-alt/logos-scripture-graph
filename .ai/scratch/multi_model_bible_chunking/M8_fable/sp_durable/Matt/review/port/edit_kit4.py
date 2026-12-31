"""Step 7: say what the parse list compares; pin the shared Greek helper where matt_lib really loads it from."""
from pathlib import Path
H = Path(__file__).resolve().parent
def edit(name, pairs):
    p = H / name; t = p.read_text(encoding="utf-8")
    for old, new in pairs:
        if t.count(old) != 1: raise SystemExit("REFUSED: %s: %d of: %s" % (name, t.count(old), old[:90]))
        t = t.replace(old, new)
    p.write_bytes(t.encode("utf-8")); print("edited", name)
edit("word_lookup.py", [
    ("every word the two editions parse differently, with both parsings\n", "the words the two editions parse differently in case, gender, number, person or mood,\n                                                     with both parsings; tense and voice are not compared\n"),
    ('words in %d verses. Cite both', 'words in %d verses, compared in case, gender, number, person and mood (tense and voice are not compared). Cite both')])
edit("BRIEF_READER.template.md", [
    ("`... parsed` lists every word the two editions parse differently, with both parsings: run it once, and where a row leans on such a\nword, say so in `end_review`.",
     "`... parsed` lists the words the two editions parse differently in case, gender, number, person or mood, with both parsings (tense and voice are\nnot compared): run it once, and where a row leans on such a word, say so in `end_review`.")])
edit("build_reader_launch.py", [
    ('("Matt/tools/greek_lib.py", "used by matt_lib", "Greek helpers")', '("../greek_substrate/tools/greek_lib.py", "used by matt_lib; do not open", "Greek helpers")'),
    ('    p = [x for x in p if (SP / x[0]).is_file() or x[0] != "Matt/tools/greek_lib.py"]\n', '')])
