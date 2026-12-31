"""gen_disputes.v_k17.py from v_k16: exact replacements, each old text standing exactly as often as said. usage: mk_vk17.py V_K16 OUT
Why: batch 10 (two references in one field of passage 150) makes a third rows file. v_k16 can go on naming ONE set of earlier files; the record in force
names two (b8 for 192 passages, b9 for 093). With v_k17 --kept-rows, --kept-list and --kept-log may be given several times, oldest first: a passage goes on naming
the oldest set in which its row line, or its change-list items, are the same byte for byte as today.
It also reads the end-review files the record was made from. After the record was made, 14 lines of routed_items.addendum_3.jsonl were marked settled and
addendum_9 was added (R279); neither changes a passage, and the record was left as it was. --end-review-file NAME=PATH reads PATH in place of NAME, and
--end-review-without NAME leaves a file out. The options' use is printed. Without the new options its output is v_k16's."""
import sys
from pathlib import Path
src, out = Path(sys.argv[1]), Path(sys.argv[2]); s = src.read_bytes().decode("utf-8")
if out.exists(): sys.exit("REFUSED: the output is there already")
ED = [
 ('"""v_k16 (mk_vk16.py): ', '"""v_k17 (mk_vk17.py): v_k16, with several sets of earlier files (oldest first) and with the end-review files the record was made from.\nv_k16 (mk_vk16.py): ', 1),
 ('ap.add_argument("--kept-rows"); ap.add_argument("--kept-list"); ap.add_argument("--kept-log"); a = ap.parse_args()\n',
  'ap.add_argument("--kept-rows", action="append", default=[]); ap.add_argument("--kept-list", action="append", default=[]); ap.add_argument("--kept-log", action="append", default=[]); ap.add_argument("--end-review-file", action="append", default=[]); ap.add_argument("--end-review-without", action="append", default=[]); a = ap.parse_args()\n', 1),
 ('if len({bool(x) for x in (a.kept_rows, a.kept_list, a.kept_log)}) != 1:', 'if len({len(x) for x in (a.kept_rows, a.kept_list, a.kept_log)}) != 1:', 1),
 ('--kept-rows, --kept-list and --kept-log go together")\n', '--kept-rows, --kept-list and --kept-log go together")\nERF = dict(x.split("=", 1) for x in a.end_review_file); ER = lambda n_: Path(ERF.get(n_, B / "fable_end_review" / n_))  # v_k17\n', 1),
 ('if ".pre_" not in q.name)  # P5\n', 'if ".pre_" not in q.name and q.name not in a.end_review_without)  # P5\nif set(ERF) - set(RIF) or set(a.end_review_without) & set(RIF) or not all((B / "fable_end_review" / x).exists() for x in a.end_review_without): sys.exit("REFUSED: --end-review-file or --end-review-without names a file that is not read here")\n', 1),
 ('L(B / "fable_end_review" / "routed_items.addendum_3.jsonl")', 'L(ER("routed_items.addendum_3.jsonl"))', 1),
 ('L(B / "fable_end_review" / f_)', 'L(ER(f_))', 1), ('L(B / "fable_end_review" / p)', 'L(ER(p))', 1), ('sha(B / "fable_end_review" / p)', 'sha(ER(p))', 1),
 ('KR, NR = (LINES(a.kept_rows), LINES(a.rows)) if a.kept_rows else ({}, {})\nKI, KG = ({x["n"]: x for x in J(p)["items"]} if p else {} for p in (a.kept_list, a.kept_log)); SAID = {"row": [], "items": []}\n',
  'NR = LINES(a.rows) if a.kept_rows else {}; KS = [(p, LINES(p)) for p in a.kept_rows]; IT = lambda p: {x["n"]: x for x in J(p)["items"]}\nKI = [(p, q, IT(p), IT(q)) for p, q in zip(a.kept_list, a.kept_log)]; SAID = {"row": {}, "items": {}}\n', 1),
 ('def same_line(d):\n    ok = bool(KR) and KR.get(d) == NR[d]\n    if KR and not ok: SAID["row"].append(d)\n    return ok\n',
  'def row_file(d):\n    p = next((p for p, K in KS if K.get(d) == NR[d]), a.rows)\n    if KS and p != KS[0][0]: SAID["row"][d] = Path(p).name\n    return p\n', 1),
 ('def same_items(d, its):\n    ok = bool(KI) and all(KI.get(i["n"]) == i and KG.get(i["n"]) == FL[i["n"]] for i in its)\n    if KI and not ok: SAID["items"].append(d)\n    return ok\n',
  'def item_files(d, its):\n    r = next(((p, q) for p, q, K, G in KI if all(K.get(i["n"]) == i and G.get(i["n"]) == FL[i["n"]] for i in its)), (a.fix_list, a.fix_log))\n    if KI and r[0] != KI[0][0]: SAID["items"][d] = Path(r[0]).name\n    return r\n', 1),
 ('((a.kept_list, a.kept_log) if same_items(e["decision_id"], its) else (a.fix_list, a.fix_log))', 'item_files(e["decision_id"], its)', 1),
 ('a.kept_rows if same_line(e["decision_id"]) else a.rows', 'row_file(e["decision_id"])', 1),
 ('print("earlier files kept in the sources, except: rows", SAID["row"], "change-list items", SAID["items"])\n', 'print("oldest earlier files kept in the sources, except: rows", SAID["row"], "change-list items", SAID["items"])\nif ERF or a.end_review_without: print("end-review files read elsewhere:", ERF, "left out:", a.end_review_without)\n', 1),
]
for old, new, n in ED:
    if s.count(old) != n: sys.exit("REFUSED: stands %d times, not %d: %s" % (s.count(old), n, old[:90]))
for old, new, n in ED: s = s.replace(old, new)
for gone in ("same_line", "same_items", "KG"):
    if gone in s: sys.exit("REFUSED: still there: " + gone)
if s.count('B / "fable_end_review" /') != 2: sys.exit("REFUSED: the end-review folder is read in %d places, 2 expected" % s.count('B / "fable_end_review" /'))
out.write_bytes(s.encode("utf-8")); print("written", out.name, len(s.encode("utf-8")))
