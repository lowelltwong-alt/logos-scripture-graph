"""mk_fc_s4.v7.py from v6: neutral item headers. No 'shown again in sitting 4', no 'a correction found from item X', 'witness includes' for 'witness adds': a sitting's reader is not told
that an earlier sitting looked at an item (packets.v1 rule: blind, no earlier finding). usage: fix_s4v7.py IN OUT"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new, n=1):
    global t; assert t.count(old) == n, (old[:60], t.count(old)); t = t.replace(old, new)
rep('"where": "story %s (a correction found from item %s, shown in sitting 4)" % (z["field"], i[:-1])', '"where": "story %s (corrections.v14)" % z["field"]')
rep('note = "shown again in sitting 4"', 'note = ""')
rep('"where": x["where"] + " (" + note + ")"', '"where": x["where"] + (" (" + note.lstrip("; ") + ")" if note else "")')
rep("witness adds", "witness includes", t.count("witness adds"))
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
