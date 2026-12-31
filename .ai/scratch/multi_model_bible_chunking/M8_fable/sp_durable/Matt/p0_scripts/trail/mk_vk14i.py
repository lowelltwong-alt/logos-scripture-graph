"""v_k14 ninth step, P13: each blind reader's position after it read the row adds the row's statements it found wrong (its claims_wrong list: field, the words, its reason) and the checks it found only partly borne out, in its own words.
None of the eight claims_wrong items stood in any entry (cflag2.py); readers K54 (089) and K57 (120) found two partly-borne-out checks left out. usage: mk_vk14i.py V_K14H OUT (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, old[:70]; t = t.replace(old, new)
rep('"evidence": " || ".join("Strongest rival: %s%s" % (x["strongest_rival"], " Note: " + x["note"] if x.get("note") else "") for x in X)})',
    '"evidence": " || ".join("Strongest rival: %s%s%s" % (x["strongest_rival"], " Note: " + x["note"] if x.get("note") else "", BADC(x)) for x in X)})')
L = t.split("\n"); i = next(n for n, l in enumerate(L) if l.startswith("RIF = "))
L[i + 1:i + 1] = ['HALF = re.compile(r"half borne out|not borne out|partly borne out|stronger than the row", re.I); BADC = lambda x: "".join(" It found this statement of the row wrong (%s): \\"%s\\"; %s" % (w_["field"], w_["text"], w_["why"]) for w_ in x.get("claims_wrong") or []) + "".join(" Its check: %s" % k_["claim"] for k_ in x.get("checked", []) if HALF.search(k_["claim"]))  # P13']
t = "\n".join(L); rep('mk_vk14g.py, mk_vk14h.py): P1-P12, P2 widened', 'mk_vk14g.py, mk_vk14h.py, mk_vk14i.py): P1-P13, P2 widened')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
