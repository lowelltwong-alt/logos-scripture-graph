"""mk_fc_s4.v6.py from v5: the routed items shown as witness leave out the confirm lane FC's own earlier findings (addendum_5: FCTHIN-*, FCROW-*), so a sitting stays blind to earlier
sittings' verdicts, as packets.v1 was. usage: fix_s4v6.py IN OUT"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, old[:60]; t = t.replace(old, new)
rep('''for r in RT if any(str(z).endswith(d) for z in r.get("decision_ids", []))]''', '''for r in RT if any(str(z).endswith(d) for z in r.get("decision_ids", [])) and not r["id"].startswith(("FCTHIN-", "FCROW-"))]''')
rep("+ routed items naming the passage (id and from)", "+ routed items naming the passage (id and from; not the FC lane's own earlier findings, FCTHIN-*/FCROW-*, v6)")
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
