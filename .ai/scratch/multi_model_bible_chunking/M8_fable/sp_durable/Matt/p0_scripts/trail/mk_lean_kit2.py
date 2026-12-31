"""The kit of the lean record readers K6-K29 (the orchestrating session's ruling, option 2, and its go of 2026-12-22: shares of about 8 decisions, fewest calls), by exact replacements:
review/BRIEF_LEAN.template.md from review/BRIEF_K5.template.md, review/build_lean_launch.py from review/build_k5_launch.py. usage: mk_lean_kit2.py SP OUTDIR (create-only)"""
import sys
from pathlib import Path
SP, O = Path(sys.argv[1]), Path(sys.argv[2]); O.mkdir(exist_ok=True); R = SP / "Matt/review"
def port(src, dst, pairs):
    t = (R / src).read_text(encoding="utf-8")
    for old, new, n in pairs:
        assert t.count(old) == n, (src, t.count(old), old[:70]); t = t.replace(old, new)
    (O / dst).open("x", encoding="utf-8", newline="\n").write(t); return t
p1s = "## Part 1: {{N_UNITS}} units against both Greek texts (do this first)\n"; p1e = "its entry or story; part 2 does that where the unit is listed there.\n\n"
t = (R / "BRIEF_K5.template.md").read_text(encoding="utf-8"); i, j = t.index(p1s), t.index(p1e) + len(p1e); PART1 = t[i:j]
HOW = """## How you read (the orchestrating session's ruling; a script measures it when you land)

1. First, in one call, save your whole share as the lean viewer prints it:
   `python -B {{SP}}\\Matt\\p0_scripts\\trail\\dump_share.py {{LANE}} {{OUT}}\\work\\views`
   It writes, for each of your decisions in order, all seven parts (text, reasons, readers, changes, endreview, entry, story), each under a header line
   `===== M8-Matt-NNN : part =====`, into as few files as fit the Read tool (at most 40,000 characters each), and prints the list of files.
2. Read each of those files whole, once, with the Read tool, from its first line to its last. Do not skip a range and do not read only part of a file.
   The steps A to C below name the parts by the viewer's commands; you find each part in your files under its header.
3. Do not filter, cut, sample or shorten what the viewer prints: no head, tail, cut, sed, grep or awk on it, no pipe after it, no script of your own that runs the viewer and
   keeps part of what it prints, no "first and last verses only". The viewer already leaves out the fields a grade does not turn on (by the orchestrating session's ruling:
   book, model_id, chunk_index*, review_status, language, parent_collection, writer_*, non_authorizing*, strong_or_hebrew_tags_used and wj_or*), and it breaks a line longer than
   1,000 characters into lines that begin "    ... ", so that nothing is cut when you read it.
4. When you land, a script runs the same viewer on the same record and counts, for each of your decisions, every line of 25 characters or more of the seven parts in what your
   tool results showed you. A share under 99% is refused whole and goes to another reader; nothing is patched by hand. Earlier readers of this record were refused because
   they cut the viewer's output to save room. Your share is sized to fit whole: read all of it.
5. Use as few tool calls as you can: the dump once, each file once, the record files only where a claim needs checking, and your deliverable in as few writes as you can
   (once at the end is best). `search` is for checking a claim that something is absent; it prints snippets and does not count as reading a part.

"""
port("BRIEF_K5.template.md", "BRIEF_LEAN.template.md", [(PART1, HOW, 1), ("rc_view.v2.py", "rc_view.v3.py", 10), ("## Part 2: {{N_DEC}} decisions, in this order", "## Your {{N_DEC}} decisions, in this order", 1),
     ("Save your deliverable after every five decisions, so a stop loses little.", "Write your deliverable in as few writes as you can; save it midway only if your context runs low.", 1),
     (' "units_checked": [{"decision_id": "...", "statements_checked": 0, "false": 0, "note": "<what you checked it against>"}],\n', "", 1),
     ("- One object in `units_checked` for each of the {{N_UNITS}} units of part 1, and one object in `decisions` for each of the {{N_DEC}} decisions of part 2, in the order given.", "- One object in `decisions` for each of the {{N_DEC}} decisions, in the order given.", 1)])
port("build_k5_launch.py", "build_lean_launch.py", [
     ('"""K5 (made by mk_k5_kit.py from build_trailread_launch.py): the one blind confirm lane after the third writing.', '"""The lean record readers K6-K29 (made by mk_lean_kit2.py from build_k5_launch.py; the orchestrating session\'s ruling, option 2, and its go of 2026-12-22): whole reads of the final record through the lean viewer, one share of about 8 decisions each.', 1),
     ('choices=["K5"]', 'choices=["K%d" % n for n in range(6, 30)]', 1), ('default=450', 'default=40', 1),
     ('SH = "Matt/decision_trail/readers/record_check_shares.v2.json"; sh = json.loads((SP / SH).read_text(encoding="utf-8")); me = sh["shares"][a.lane]',
      'SH = "Matt/decision_trail/readers/lean_reading_plan.v1.json"; sh = json.loads((SP / SH).read_text(encoding="utf-8")); me = next(x for x in sh["shares"] if x["lane"] == a.lane); me = {"hard": me["decisions"], "sample": [], "units": [], "words": [], "missing_search": False}', 1),
     ('("Matt/p0_scripts/trail/rc_view.v2.py", "the viewer you run")', '("Matt/p0_scripts/trail/rc_view.v3.py", "the lean viewer"), ("Matt/p0_scripts/trail/dump_share.py", "the tool that saves your share whole: run it once, as the brief says")', 1),
     ('body = (HERE / "BRIEF_K5.template.md")', 'body = (HERE / "BRIEF_LEAN.template.md")', 1)])
print("ok")
