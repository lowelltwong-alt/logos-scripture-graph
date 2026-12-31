"""Apply the E1 triage fixes (the coordinating session's ruling: real faults fixed by script from the record's own words). Each fix names one
entry and one top-level field; its 'old' text must stand exactly once in that field, else nothing is written. Records each fix in the
entry's own 'fixed_after_confirm' list is NOT done (the record schema is unchanged); the fixes file is the record of what changed.
NOTE: disputes.json is built by gen_disputes_acts.py merge + merge_finish_acts.py; re-apply these fixes after any rebuild.
usage: apply_triage_fixes.py DISPUTES_IN.json FIXES.json OUT.json"""
import hashlib, json, sys
sys.stdout.reconfigure(encoding="utf-8")
ip, fp, op = sys.argv[1:4]
raw = open(ip, "rb").read(); D = json.loads(raw.decode("utf-8")); F = json.load(open(fp, encoding="utf-8"))
E = {e["decision_id"]: e for e in D["entries"]}
errs, done = [], []
for f in F:
    e = E.get(f["entry"])
    if e is None: errs.append(f"{f['entry']}: no entry"); continue
    t = e.get(f["field"])
    if not isinstance(t, str): errs.append(f"{f['entry']} {f['field']}: not a string"); continue
    n = t.count(f["old"])
    if n != 1: errs.append(f"{f['entry']} {f['field']}: old text found {n} times"); continue
    if f["new"] != "." and f["new"] in t: errs.append(f"{f['entry']} {f['field']}: new text already present"); continue
    e[f["field"]] = t.replace(f["old"], f["new"]); done.append(f"{f['entry'][-3:]} {f['field']}")
if errs:
    print(json.dumps({"written": False, "errors": errs}, ensure_ascii=False)); sys.exit(2)
out = json.dumps(D, ensure_ascii=False, indent=1) + "\n"
with open(op, "x", encoding="utf-8", newline="\n") as fh: fh.write(out)
print(json.dumps({"written": True, "in_sha256": hashlib.sha256(raw).hexdigest()[:12], "out_sha256": hashlib.sha256(out.encode("utf-8")).hexdigest()[:12], "fixed": done}, ensure_ascii=False))
