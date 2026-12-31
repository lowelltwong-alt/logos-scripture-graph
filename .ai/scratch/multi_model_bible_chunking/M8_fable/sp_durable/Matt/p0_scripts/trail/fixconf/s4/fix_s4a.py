"""mk_fc_s4.v2.py from mk_fc_s4.py: for A items, each position gives only its sentences that name a rival or say what one loses on (whole sentences, by pattern), not the whole view and evidence. usage: fix_s4a.py IN OUT"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
old = '''w += ["entry position %d (%s): view: %s | evidence: %s" % (k, p.get("who", ""), cut(p.get("view") or "", 1800), cut(p.get("evidence") or "", 1800)) for k, p in enumerate(E[d]["positions"])]; note += "; witness adds the entry's positions"'''
new = '''w += ["entry position %d (%s), its sentences naming a rival or what one loses on: %s" % (k, p.get("who", ""), cut(" ".join(s for s in re.split(r"(?<=[.;])\\s+", (p.get("view") or "") + " " + (p.get("evidence") or "")) if re.search(r"[Rr]ival|\\blos[et]s?\\b|defeated|rejected|declin", s)), 2400)) for k, p in enumerate(E[d]["positions"])]; note += "; witness adds the entry's positions: their sentences naming a rival or what one loses on"'''
assert t.count(old) == 1; t = t.replace(old, new).replace("- A (THIN items): NOW unchanged; witness = packets.v1 witness + every position of the installed entry (who, view, evidence)", "- A (THIN items): NOW unchanged; witness = packets.v1 witness + each position of the installed entry, its sentences naming a rival or what one loses on (v2, fix_s4a.py)")
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
