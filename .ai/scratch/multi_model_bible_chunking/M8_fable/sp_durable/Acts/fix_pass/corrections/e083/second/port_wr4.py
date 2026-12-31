"""Version 4 of the worker-list maker: version 3 plus the roles of the notes reader and of confirm reader CR5. Exact replacements only.
usage (from sp_durable): port_wr4.py GEN_V3.py OUT.py"""
import sys
s = open(sys.argv[1], encoding="utf-8", newline="").read(); assert "\r" not in s


def sub(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:60]); s = s.replace(a, b)


sub("version 3 those of the prose readers and of the outside wording check.",
    "version 3 those of the prose readers and of the outside wording check; version 4 those of the notes reader and of confirm reader CR5.")
old = '''        (r"CR(\\d)(_e2)?$", "confirm reader of the fix round's changes'''
new = ('''        (r"NOTES_(N\\d+)(_e\\d+)?$", "reader of the closing notes %s: checks the draft against the records it was given; grades nothing"),\n'''
       '''        (r"(CR5)$", "confirm reader %s: checks every statement and both edges of the two unchanged neighbours 035 and 083"),\n''')
sub(old, new + old)
sub("fix_pass/tools/gen_worker_runs_v3.py", "fix_pass/tools/gen_worker_runs_v4.py")
open(sys.argv[2], "w", encoding="utf-8", newline="\n").write(s)
