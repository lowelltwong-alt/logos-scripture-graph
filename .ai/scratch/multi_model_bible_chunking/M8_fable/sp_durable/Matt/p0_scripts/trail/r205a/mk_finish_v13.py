"""finish_v13.py from finish_v12.py: 'short' (the whole short fields) lives in gaps.v6's namespace, which judge_v10 keeps as ns['ns']; v12 looked for it one level up and stopped.
usage: mk_finish_v13.py V12.py OUT.py (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
a = 'CM, ELEM, TOK, tok_ok, full_tok, punct, SUF, PRE, SMALL, FRB, short = (ns[k] for k in ("CM", "ELEM", "TOK", "tok_ok", "full_tok", "punct", "SUF", "PRE", "SMALL", "FRB", "short"))'
assert t.count(a) == 1
t = t.replace(a, 'CM, ELEM, TOK, tok_ok, full_tok, punct, SUF, PRE, SMALL, FRB = (ns[k] for k in ("CM", "ELEM", "TOK", "tok_ok", "full_tok", "punct", "SUF", "PRE", "SMALL", "FRB")); short = ns["ns"]["short"]')
t = '"""v13 (mk_finish_v13.py): short fields from ns[\'ns\']. ' + t[3:]
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
