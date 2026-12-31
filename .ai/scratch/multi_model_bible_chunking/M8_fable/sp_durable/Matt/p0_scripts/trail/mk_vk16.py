"""gen_disputes.v_k16.py from v_k15: exact replacements, each old text standing exactly once. usage: mk_vk16.py V_K15 OUT
Why: a later batch of the fix pass (batch 9, one number in passage 093) makes a new rows file and new joined lists. v_k15 wrote the new names
into the sources of all 193 entries, although nothing they cite had changed. With --kept-rows, --kept-list and --kept-log, v_k16 goes on naming the
earlier files for every passage whose row line is byte-identical in both rows files and whose change-list items are identical in both lists and logs.
Without the three options its output is v_k15's."""
import sys
from pathlib import Path
src, out = Path(sys.argv[1]), Path(sys.argv[2]); s = src.read_bytes().decode("utf-8")
if out.exists(): sys.exit("REFUSED: the output is there already")
ED = [
 ('"""v_k15 (mk_vk15.py): ', '"""v_k16 (mk_vk16.py): v_k15, but where a later batch left a row line and its change-list items byte-identical, the sources go on naming the earlier files (--kept-rows, --kept-list, --kept-log).\nv_k15 (mk_vk15.py): '),
 ('a = ap.parse_args()\n', 'ap.add_argument("--kept-rows"); ap.add_argument("--kept-list"); ap.add_argument("--kept-log"); a = ap.parse_args()\n'
  'if len({bool(x) for x in (a.kept_rows, a.kept_list, a.kept_log)}) != 1: sys.exit("REFUSED: --kept-rows, --kept-list and --kept-log go together")\n'),
 ('"file": [Path(a.fix_list).as_posix(), Path(a.fix_log).as_posix()]', '"file": [Path(p).as_posix() for p in ((a.kept_list, a.kept_log) if same_items(e["decision_id"], its) else (a.fix_list, a.fix_log))]'),
 ('"file": [Path(a.rows).as_posix()]', '"file": [Path(a.kept_rows if same_line(e["decision_id"]) else a.rows).as_posix()]'),
]
for old, new in ED:
    if s.count(old) != 1: sys.exit("REFUSED: stands %d times: %s" % (s.count(old), old[:80]))
for old, new in ED: s = s.replace(old, new)
mark = "seq = sorted(rows, key=lambda x: rows[x][\"chunk_index_in_book\"]);"
if s.count(mark) != 1: sys.exit("REFUSED: the place for the kept files stands %d times" % s.count(mark))
s = s.replace(mark, '''# v_k16: which rows and change-list items are the same in the earlier files, byte for byte (rows) or value for value (items, numbers included)
LINES = lambda p: {json.loads(x)["decision_id"]: x for x in Path(p).read_bytes().decode("utf-8").split("\\n") if x.strip()}  # noqa: E731
KR, NR = (LINES(a.kept_rows), LINES(a.rows)) if a.kept_rows else ({}, {})
KI, KG = ({x["n"]: x for x in J(p)["items"]} if p else {} for p in (a.kept_list, a.kept_log)); SAID = {"row": [], "items": []}
def same_line(d):
    ok = bool(KR) and KR.get(d) == NR[d]
    if KR and not ok: SAID["row"].append(d)
    return ok
def same_items(d, its):
    ok = bool(KI) and all(KI.get(i["n"]) == i and KG.get(i["n"]) == FL[i["n"]] for i in its)
    if KI and not ok: SAID["items"].append(d)
    return ok
''' + mark)
end = "if a.facts:\n    for e in E: e[\"story_length\"]"
if s.count(end) != 1: sys.exit("REFUSED: the place for the printed line stands %d times" % s.count(end))
s = s.replace(end, 'if a.kept_rows: print("earlier files kept in the sources, except: rows", SAID["row"], "change-list items", SAID["items"])\n' + end)
out.write_bytes(s.encode("utf-8")); print("written", out.name, len(s.encode("utf-8")))
