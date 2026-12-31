"""outcome text of FC sitting 4 from its deliverable and measure file; tokens and calls from usage.py's output, given as arguments. usage: mk_outcome_s4.py DELIVERABLE MEASURE TOKENS CALLS OUT"""
import json, sys
D = json.load(open(sys.argv[1], encoding="utf-8")); M = json.load(open(sys.argv[2], encoding="utf-8")); L = D.get("verdicts") or D.get("items") or D
by = {}
for v in L: by.setdefault(v["verdict"], []).append(v["id"])
t = "COMPLETED - confirm lane FC sitting 4 (%d items of decision_trail/readers/fixconf/packets.s4.v1, %d part): %s; %s. Measured on landing against the part file: share %.1f%%, %s (p0_scripts/trail/fixconf/measure_fixconf.py). Real use %s tokens over %s calls (usage.py on its own transcript)." % (
    len(L), M["parts"], ", ".join("%d %s" % (len(by.get(k, [])), k) for k in ("true", "false", "incomplete", "cannot_tell")), "; ".join("%s %s" % (k, " ".join(by[k])) for k in ("false", "incomplete", "cannot_tell") if by.get(k)), 100 * M["share"], "accepted" if M["accepted"] else "REFUSED", format(int(sys.argv[3]), ","), sys.argv[4])
open(sys.argv[5], "x", encoding="utf-8", newline="\n").write(t + "\n"); print(t)
