"""The kit of Matthew's one blind confirm lane after the third writing (K5, Sonnet): rc_view.v2.py, BRIEF_K5.template.md and build_k5_launch.py, made from the record-check kit by exact
replacements (b6 rows, b1-b6 lists, words v2; part 1 = units against both Greek texts; part 2 = decisions). usage: mk_k5_kit.py SP OUTDIR (create-only)"""
import sys
from pathlib import Path
SP, O = Path(sys.argv[1]), Path(sys.argv[2]); O.mkdir(exist_ok=True); M = SP / "Matt"
def rep(t, old, new, n=1):
    assert t.count(old) == n, (t.count(old), old[:80]); return t.replace(old, new)
v = (M / "p0_scripts/trail/rc_view.py").read_text(encoding="utf-8")
v = rep(v, '"rows_fixed.b5.jsonl"', '"rows_fixed.b6.jsonl"'); v = rep(v, '"FIX_LIST.b1-b5.json"', '"FIX_LIST.b1-b6.json"'); v = rep(v, '"FIX_LOG.b1-b5.json"', '"FIX_LOG.b1-b6.json"'); v = rep(v, '"greek_disagreements.v1.json"', '"greek_disagreements.v2.json"')
(O / "rc_view.v2.py").open("x", encoding="utf-8", newline="\n").write(v)
t = (M / "review/BRIEF_TRAILREAD.template.md").read_text(encoding="utf-8"); n = t.count("rc_view.py"); t = t.replace("rc_view.py", "rc_view.v2.py"); assert n > 5
t = rep(t, "## What you check: {{N_DEC}} decisions, in this order\n", """## Part 1: {{N_UNITS}} units against both Greek texts (do this first)

{{UNITS}}

For each of these units run `rc_view.v2.py text ID` and `rc_view.v2.py reasons ID`. Check every statement the unit makes about the text, in every field (its reasons, its evidence,
its rival, its notes on devices and on language), against RP, SBLGNT and the WEB: who speaks, to whom, which words stand where, what each edition prints. Report each unit in
`units_checked`, and every statement the texts do not bear in `row_statements_false`, with the words of the text that show it. Part 1 does not grade the unit and does not read
its entry or story; part 2 does that where the unit is listed there.

## Part 2: {{N_DEC}} decisions, in this order
""")
t = rep(t, ' "words": [{"n": 1,', ' "units_checked": [{"decision_id": "...", "statements_checked": 0, "false": 0, "note": "<what you checked it against>"}],\n "words": [{"n": 1,')
t = rep(t, '"row_statements_false": ["..."], "boundary_wrong"', '"units_checked": 0, "row_statements_false": ["..."], "boundary_wrong"')
t = rep(t, "- One object in `decisions` for each of the {{N_DEC}} decisions, in the order given.", "- One object in `units_checked` for each of the {{N_UNITS}} units of part 1, and one object in `decisions` for each of the {{N_DEC}} decisions of part 2, in the order given.")
(O / "BRIEF_K5.template.md").open("x", encoding="utf-8", newline="\n").write(t)
b = (M / "review/build_trailread_launch.py").read_text(encoding="utf-8")
b = rep(b, 'choices=["K1", "K2", "K3", "K4"]', 'choices=["K5"]'); b = rep(b, 'record_check_shares.v1.json', 'record_check_shares.v2.json')
b = rep(b, "rows_fixed.b5.jsonl", "rows_fixed.b6.jsonl", 2); b = rep(b, "FIX_LIST.b1-b5.json", "FIX_LIST.b1-b6.json"); b = rep(b, "FIX_LOG.b1-b5.json", "FIX_LOG.b1-b6.json")
b = rep(b, "greek_disagreements.v1.json", "greek_disagreements.v2.json", b.count("greek_disagreements.v1.json")); b = rep(b, '"Matt/p0_scripts/trail/rc_view.py"', '"Matt/p0_scripts/trail/rc_view.v2.py"')
b = rep(b, '"BRIEF_TRAILREAD.template.md"', '"BRIEF_K5.template.md"')
b = rep(b, 'str(sum(len(s["hard"]) for s in sh["shares"].values()))', 'str(len(json.loads((SP / "Matt/disputes.json").read_text(encoding="utf-8"))["entries"])), "{{N_UNITS}}": str(len(me["units"])), "{{UNITS}}": "\\n".join("%d. %s (%s)" % (i, d, sp(d)) for i, d in enumerate(me["units"], 1))')
b = rep(b, '"""Build the brief and launch message of one lane of Matthew\'s record check', '"""K5 (made by mk_k5_kit.py from build_trailread_launch.py): the one blind confirm lane after the third writing. Build the brief and launch message of one lane of Matthew\'s record check')
(O / "build_k5_launch.py").open("x", encoding="utf-8", newline="\n").write(b); print("ok", n)
