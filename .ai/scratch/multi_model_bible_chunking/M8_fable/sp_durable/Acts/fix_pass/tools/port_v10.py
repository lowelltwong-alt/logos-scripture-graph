"""Makes mk_record_packet_acts_v6.py from v5: --own-part may name several passages joined by "+" (one part holds them, in row order), and it may also
name the next passage of the fixed sampling rule, so one more ordinary passage is graded. usage (from sp_durable): port_v10.py OUT.py   (create-only)"""
import hashlib, sys
from pathlib import Path
src = Path("Acts/fix_pass/tools/mk_record_packet_acts_v5.py"); b = src.read_bytes(); t = b.decode("utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, (t.count(old), old[:80]); t = t.replace(old, new)
rep("default=[]); a = ap.parse_args()\n", "default=[]); a = ap.parse_args()\nOWN = [x.split(\"+\") for x in a.own_part]; a.own_part = [k for x in OWN for k in x]; assert len(set(a.own_part)) == len(a.own_part)\n")
rep(" and all(k in E for k in a.own_part), (len(R), len(E))", " and all(k in BY for k in a.own_part), (len(R), len(E))")
rep("hashlib.sha256((D[\"rows_sha256\"] + k).encode()).hexdigest())[:n_s]\n", "hashlib.sha256((D[\"rows_sha256\"] + k).encode()).hexdigest())\nmore = [k for k in a.own_part if k not in E]; assert more == sample[n_s:n_s + len(more)], (\"an own part without an entry must be the next passage of the fixed rule\", more, sample[n_s:n_s + 2]); sample = sample[:n_s + len(more)]\n")
rep("+ [[k] for k in a.own_part]; idx = {r[\"decision_id\"]: i for i, r in enumerate(R)}\n", "+ [list(x) for x in OWN]; idx = {r[\"decision_id\"]: i for i, r in enumerate(R)}\n[c_.sort(key=idx.get) for c_ in CH[len(CH) - len(OWN):]]\n")
t = ("# v6 (--own-part may join passages with \"+\", and may name the next passage of the fixed sampling rule: one more ordinary passage is graded, and no part is\n"
     "# renumbered), made by port_v10.py from mk_record_packet_acts_v5.py sha256 %s\n" % hashlib.sha256(b).hexdigest()) + t
compile(t, "v6", "exec"); Path(sys.argv[1]).open("x", encoding="utf-8", newline="\n").write(t); print("ok", hashlib.sha256(t.encode()).hexdigest()[:12])
