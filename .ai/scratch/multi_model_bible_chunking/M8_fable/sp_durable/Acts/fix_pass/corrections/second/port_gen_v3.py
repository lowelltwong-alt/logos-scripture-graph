"""Makes gen_reader_test_acts_v3.py from v2: a reader whose later answer ran on another model than its report is checked part by part. The report's model must be the one its first reading measured, and the run's measured
models must be exactly the first reading's and the later answer's, as the filed later answer states them. Nothing else changes. Usage: port_gen_v3.py V2.py V3.py (create-only)"""
import sys
s = open(sys.argv[1], encoding="utf-8", newline="").read()
old = '    if w["model_measured"] != [d["reviewer_model"]]: bad.append("%s: the report names %s, measured %s" % (k, d["reviewer_model"], w["model_measured"]))\n'
new = '''    lm = [load(x["file"])["models"] for x in (cfg.get("later_answers") or {}).values() if load(x["file"])["run"] == w["run"]]      # a later answer may have run on a newer model than the report
    if any(m["first_reading"] != [d["reviewer_model"]] for m in lm): bad.append("%s: its later answer names another model for the first reading" % k)
    if w["model_measured"] != sorted({d["reviewer_model"]} | {y for m in lm for y in m["later_answer"]}): bad.append("%s: the report names %s, its later answer %s, measured %s" % (k, d["reviewer_model"], [m["later_answer"] for m in lm], w["model_measured"]))
'''
assert s.count(old) == 1 and "\r" not in s
open(sys.argv[2], "x", encoding="utf-8", newline="").write(s.replace(old, new)); print("written")
