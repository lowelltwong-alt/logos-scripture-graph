"""Luke extra spec: port Romans' _test_ngram7_mask.py (81525cf0) as Luke/tools/_test_ngram7_mask_luke.py.

Orchestrator, 2026-12-09, on the M8 parent's clearance of Romans' ngram7 V1 for the adapter books (REPORTED). The
adapter's pass1 already maps the tools path, rom_lib and the inventory to Luke's. These SUBS:
  - point OLD at Luke's own pre-V1 copy, ngram7.py.pre_f6ebec70adde (kept by reinstall_readapt_luke.py);
  - take the real rows files as arguments after OUT_DIR (Luke has no writer rows before its writer wave);
  - with no rows files, record R1-R3 as NOT RUN (never a vacuous PASS) and skip the real runs;
  - carry NOT RUN into the printed summary and the JSON report.
KEEP: the opening line's "Rom V1" is lineage of the ruling under test.
"""
T = '_test_ngram7_mask_luke.py'
TOOLS = [T]
RENAME = {T: '_test_ngram7_mask.py'}
SUBS = {T: [
    ('REAL rows (the nine landed parts):\n',
     'REAL rows (Luke: the rows files given after OUT_DIR; with none, R1-R3 are NOT RUN and say so):\n', 1),
    ('usage: test_ngram7_mask.py OUT_DIR   (exit 0 = every check holds)\n',
     'usage: _test_ngram7_mask_luke.py OUT_DIR [ROWS.jsonl ...]   (exit 0 = every check that ran holds)\n', 1),
    ('NEW, OLD = TOOLS / "ngram7.py", TOOLS / "ngram7.py.pre_6d2dd1e9e919"\n',
     'NEW, OLD = TOOLS / "ngram7.py", TOOLS / "ngram7.py.pre_f6ebec70adde"   # Luke: its own pre-V1 copy\n', 1),
    ('def run(tool, files, dump):\n',
     'def run(tool, files, dump):\n'
     '    if not files:   # Luke: no rows files given; the real runs are NOT RUN\n'
     '        return {} if dump else {"status": "NOT RUN", "offending_7grams": []}\n', 1),
    ('def check(name, ok, detail):\n',
     'def check(name, ok, detail):\n'
     '    if NO_ROWS and name[:1] == "R":   # Luke: a real-row check with no rows is NOT RUN, never a vacuous PASS\n'
     '        NOT_RUN.append(name)\n'
     '        print("NOT RUN " + name + " (no Luke rows files given)")\n'
     '        return\n', 1),
    ('files = [SP / "Luke" / "writer" / ("W%d_rows.jsonl" % i) for i in range(1, 10)]\n',
     'files = [Path(p) for p in sys.argv[2:]]   # Luke: rows files are arguments; none exist before the writer wave\n'
     'NO_ROWS, NOT_RUN = not files, []\n', 1),
    ('json.dumps({"real": real, "checks": RES, "all_ok": ok}',
     'json.dumps({"real": real, "checks": RES, "not_run": NOT_RUN, "all_ok": ok}', 1),
    ('print("CHECKS", len(RES), "FAILED", sum(not r["ok"] for r in RES))\n',
     'print("CHECKS", len(RES), "FAILED", sum(not r["ok"] for r in RES), "NOT_RUN", len(NOT_RUN))\n', 1),
]}
KEEP = {T: [
    ("Does Rom V1's attribution-line masking",
     "true lineage: the test checks Romans' V1 ruling, which Luke adopted unchanged in code (2026-12-09)"),
]}
