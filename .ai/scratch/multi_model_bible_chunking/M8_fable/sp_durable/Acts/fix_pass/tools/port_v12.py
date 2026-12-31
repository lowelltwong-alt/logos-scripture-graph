"""mk_record_packet_acts_v7.py from v6: exact edits, each found once. usage: port_v12.py V6 OUT"""
import sys,hashlib
from pathlib import Path
b=Path(sys.argv[1]).read_bytes(); assert hashlib.sha256(b).hexdigest().startswith(sys.argv[3]); x=b.decode("utf-8")
def rep(a,z):
    global x
    assert x.count(a)==1,(x.count(a),a[:80]); x=x.replace(a,z)
rep('''    if q:
        x = RD[q][k]; assert p["evidence"] == (x["note"] or "Its strongest rival: " + x["strongest_rival"]), (k, who); DUP["reader evidence"] += 1
''','''    if q and p["evidence"] != (RD[q][k]["note"] or "Its strongest rival: " + RD[q][k]["strongest_rival"]): FULL.append((k, who)); q = None
    if q:
        x = RD[q][k]; DUP["reader evidence"] += 1
''')
rep('''        w = OLD[k]; assert p["view"] == "%s, confidence %s: %s" % (plain(w["span"]), w["confidence"], w["boundary_rationale"]) and p["evidence"] == "The best rival, as the writer put it: " + w["strongest_rejected_alternative"], (k, who)
''','''        w = OLD[k]
        if not (p["view"] == "%s, confidence %s: %s" % (plain(w["span"]), w["confidence"], w["boundary_rationale"]) and p["evidence"] == "The best rival, as the writer put it: " + w["strongest_rejected_alternative"]):
            FULL.append((k, who)); return "  - %s | view: %s | evidence: %s | source: %s" % (who, p["view"], p["evidence"], p["source"])
''')
rep('DUP = collections.Counter()\n','DUP = collections.Counter(); FULL = []\n')
rep('every.count("L") == 1','every.count("L") <= 1')
rep('print("positions named, not printed twice:", dict(DUP))','print("positions named, not printed twice:", dict(DUP)); print("positions printed in full, since their words differ from the owner\'s own row (corrected on a reader\'s finding, or shortened):", len(FULL), sorted({k[-3:] for k, _ in FULL}))')
x="# v7 (a position whose words were corrected since is printed in full instead of being refused, and the script lists it; a share list may leave out Q_last.md),\n# made by port_v12.py from mk_record_packet_acts_v6.py sha256 %s\n"%hashlib.sha256(b).hexdigest()+x
Path(sys.argv[2]).write_bytes(x.encode("utf-8")); print(hashlib.sha256(x.encode()).hexdigest()[:12])
