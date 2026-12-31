"""Adds --ruled FILE to Matthew's part validator: the discourse closures a judge ruled to stand as rows of their own. usage: patch_val.py OLD NEW"""
import sys
from pathlib import Path
s = Path(sys.argv[1]).read_text(encoding="utf-8")
E = [('  C8  synoptic metadata (ASSUMED, broader', '''      --ruled FILE (added 2026-12-21 for the fix pass; without it C1 and C7 are exactly as the writers had them): a
      ruling may let a discourse closure stand as a row of its own. FILE names each such closure; C1 then accepts a row
      that is exactly that closure and typed discourse_closure, and C7 refuses a row that still holds that closure with
      other verses. Every other cal_no_onset opening and every other closure is checked as before
  C8  synoptic metadata (ASSUMED, broader'''),
     ('    ap.add_argument("--book-index", nargs="?", const="")\n', '    ap.add_argument("--book-index", nargs="?", const="")\n    ap.add_argument("--ruled")\n'),
     ('    woe, diff = fam("woe_hymin_any"),', '''    ruled = set()
    if a.ruled:
        rj = json.loads(Path(a.ruled).read_text(encoding="utf-8"))
        ruled = {(cv(x["from"]), cv(x["to"])) for x in rj["closures_as_rows"]}
        if rj.get("schema") != "m8_matt_ruled_closures.v1" or not ruled or not ruled <= set(C7_CLOSURES) \\
                or not all(len(str(rj.get(k) or "")) > 20 for k in ("ruled_by", "ordered_by")):
            raise SystemExit("ERROR: --ruled names something other than whole C7 closures, or no ruling")
    woe, diff = fam("woe_hymin_any"),'''),
     ('            if vs[0] in cal:\n', '            if vs[0] in cal and not ((vs[0], vs[-1]) in ruled and ut == "discourse_closure"):\n'),
     ('            for cs, ce in C7_CLOSURES:\n                ', '''            for cs, ce in C7_CLOSURES:
                if (cs, ce) in ruled and set(vr(cs, ce)) & set(vs) and (vs[0], vs[-1]) != (cs, ce):
                    problems.append("%s: holds the discourse closure %d:%d-%d:%d with other verses; a ruling made it a row "
                                    "of its own (C7)" % (did, *cs, *ce))
                ''')]
for a, b in E:
    if s.count(a) != 1: raise SystemExit("REFUSED: %d of %r" % (s.count(a), a[:60]))
    s = s.replace(a, b)
Path(sys.argv[2]).write_bytes(s.encode("utf-8"))
