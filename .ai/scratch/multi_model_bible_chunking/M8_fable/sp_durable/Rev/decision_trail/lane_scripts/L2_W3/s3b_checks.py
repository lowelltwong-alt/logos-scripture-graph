# -*- coding: utf-8 -*-
"""Small pre-build checks. Writes nothing."""
import json, os, collections
from common import *
DI = json.load(open(os.path.join(SP, r"Rev\rev_device_inventory.json"), encoding="utf-8"))
CC = DI["citation_sweep_constants"]
fr = CC["family_role"]
print("family_role sample:", json.dumps(dict(list(fr.items())[:3]), ensure_ascii=False)[:300])
byrole = collections.defaultdict(list)
for k, v in fr.items(): byrole[v if isinstance(v, str) else json.dumps(v)[:40]].append(k)
for k, v in byrole.items(): print("ROLE", k, len(v), v)
print("sbl 5.10:10:", json.dumps(words["sbl:Rev.5.10:10"], ensure_ascii=False)[:1400])
print("rp 5.10:10 twin field:", words["rp:Rev.5.10:10"].get("twin"))
olds = [
 ("W3-001", "device_notes", "SBLGNT prints no sign in that verse"),
 ("W3-001", "device_notes", "(rp:Rev.4.2) (INFERRED). The creatures speak after"),
 ("W3-003", "device_notes", "Quote RP and argue from the third person. Departure, argued from the Greek:"),
 ("W3-002", "boundary_rationale", "and their verb is a narrative verb with a new subject"),
]
for r, f, o in olds: print("count", r, f, ROW[r][f].count(o), "|", o)
for r, sub in [("W3-001", "Rev.4.2 [QUOTE]"), ("W3-001", "Rev.4.9 [WARRANT-close:far]"), ("W3-001", "Rev.4.10 [QUOTE]"), ("W3-003", "Rev.5.7 [QUOTE]"), ("W3-003", "Rev.5.8 [QUOTE]"), ("W3-003", "Rev.5.9 [QUOTE]")]:
    hits = [i for i, e in enumerate(ROW[r]["boundary_evidence_refs"]) if sub in e]
    print("refs idx", r, sub, hits, [ROW[r]["boundary_evidence_refs"][i][-70:] for i in hits])
s = SBL[(4, 1)]; r = RP[(4, 1)]
print("sbl 4:1 tail tokens:", s.split()[-3:], "| rp tail:", r.split()[-3:])
# every verse-final char per witness in window (speech-end punctuation census)
for cv in [(4, 1), (4, 8), (4, 11), (5, 10), (5, 13), (5, 14)]:
    print("final", cv, repr(RP[cv][-1]), repr(SBL[cv][-1]))
