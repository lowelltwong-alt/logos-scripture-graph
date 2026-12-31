"""Apply the three byte fixes of the coordinating session's ruling of 2026-12-22 07:08Z (Acts confirm flags I006, I113, I127) to ROWS; the Greek is taken from
the rows themselves, never typed (OW-43).
  1 M8-Acts-008 device_notes: delete ' and on «Q» (sbl:Acts.2.14)' where it directly repeats the '«Q» (sbl:Acts.2.14)' before it (the duplicate «⸀πάντες»).
  2 M8-Acts-113 device_notes: the sentence starting 'At 20:37 ' becomes the reviewed row's sentence starting 'At 20:37 SBLGNT turns two words round'.
  3 M8-Acts-120 device_notes: the sentence starting 'SBLGNT has one sign verse here, 21:37' becomes the reviewed row's sentence starting the same way.
A sentence runs from its start to the first ' [EXTRACTED]' after it, inclusive. Refuses unless each anchor or pattern occurs exactly once, each restored
sentence equals the reviewed one byte for byte, and no other field or row changes. Create-only.
usage, from sp_durable: fix_confirm_flags.py ROWS.jsonl OUT.jsonl"""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); REV = "Acts/review/r1/reviewed_rows.jsonl"; END = " [EXTRACTED]"
src, dst = sys.argv[1:3]; lines = Path(src).read_text(encoding="utf-8").split("\n")
idx = {json.loads(l)["decision_id"]: i for i, l in enumerate(lines) if l.strip()}
rev = {r["decision_id"]: r for r in map(json.loads, Path(REV).read_text(encoding="utf-8").splitlines()) if r}


def sent(v, start):
    if v.count(start) != 1: raise SystemExit("REFUSED: %r occurs %d times" % (start, v.count(start)))
    i = v.index(start); return v[i:v.index(END, i) + len(END)]


out, report = list(lines), []
for rid, kind, a, b in (("M8-Acts-008", "dup", None, None), ("M8-Acts-113", "restore", "At 20:37 ", "At 20:37 SBLGNT turns two words round"),
                        ("M8-Acts-120", "restore", "SBLGNT has one sign verse here, 21:37", "SBLGNT has one sign verse here, 21:37")):
    r = json.loads(lines[idx[rid]]); v = r["device_notes"]
    if kind == "dup":
        nv, n = re.subn(r"(«[^»]+» \(sbl:Acts\.2\.14\)) and on \1", r"\1", v)
        if n != 1: raise SystemExit("REFUSED: the duplicate in %s found %d times" % (rid, n))
        before, after = re.search(r"(«[^»]+» \(sbl:Acts\.2\.14\)) and on \1", v)[0], re.search(r"«[^»]+» \(sbl:Acts\.2\.14\)", nv[v.index("2:14"):])[0]
    else:
        before, after = sent(v, a), sent(rev[rid]["device_notes"], b); nv = v.replace(before, after)
        if nv.count(after) != 1 or before == after: raise SystemExit("REFUSED: %s restore did not land exactly once" % rid)
    m = dict(r); m["device_notes"] = nv
    if {k: x for k, x in m.items() if k != "device_notes"} != {k: x for k, x in r.items() if k != "device_notes"}: raise SystemExit("REFUSED: another field changed")
    out[idx[rid]] = json.dumps(m, ensure_ascii=False); report.append({"row": rid, "before": before, "after": after})
if [l for i, l in enumerate(out) if l != lines[i]].__len__() != 3: raise SystemExit("REFUSED: not exactly three rows changed")
with open(dst, "xb") as fh: fh.write("\n".join(out).encode("utf-8"))
print(json.dumps(report, ensure_ascii=False, indent=1))
