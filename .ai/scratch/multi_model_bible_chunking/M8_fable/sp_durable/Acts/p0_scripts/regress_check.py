"""Regression of the launch-check change over every recorded launch message that still exists on disk. Read-only.

Loads the INSTALLED check (SP/campaign/_launch_message_check.py) and the CANDIDATE (a path given) as two modules, and
calls each one's check(SP, book, text) on every launch message named by a launch row in any SP/<Book>/*receipts*.jsonl
(the row's launch_message and book). Reports, per book, how many messages were compared and every message whose
verdict or gaps differ between the two, with both results. The candidate's helper modules (_brief_pin_check,
m8_execution_efficiency) must be byte-equal to the installed ones (asserted), so a difference can only come from the
check itself. usage: python -B regress_check.py CANDIDATE_PATH
"""
import hashlib
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

SP = Path(__file__).resolve().parents[2]
CAMP = SP / "campaign"
cand = Path(sys.argv[1]).resolve()
for helper in ("_brief_pin_check.py", "m8_execution_efficiency.py"):
    a, b = (CAMP / helper).read_bytes(), (cand.parent / helper).read_bytes()
    assert hashlib.sha256(a).digest() == hashlib.sha256(b).digest(), "helper differs: %s" % helper


def load(path, name, helper_dir):
    sys.path.insert(0, str(helper_dir))
    try:
        spec = importlib.util.spec_from_file_location(name, str(path))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
    finally:
        sys.path.remove(str(helper_dir))
    return mod


sys.dont_write_bytecode = True
old = load(CAMP / "_launch_message_check.py", "lmc_installed", CAMP)
new = load(cand, "lmc_candidate", cand.parent)
msgs = []
for rec in sorted(SP.glob("*/*receipts*.jsonl")):
    for line in rec.read_text(encoding="utf-8").splitlines():
        try:
            r = json.loads(line)
        except ValueError:
            continue
        if r.get("record_kind") == "launch" and r.get("launch_message") and r.get("book"):
            msgs.append((r["book"], r["launch_message"], rec.parent.name))
seen, per, diffs, missing = set(), Counter(), [], Counter()
for book, path, folder in msgs:
    if (book, path) in seen:
        continue
    seen.add((book, path))
    p = Path(path)
    if not p.is_file():
        missing[book] += 1
        continue
    text = p.read_text(encoding="utf-8")
    a, b = old.check(SP, book, text), new.check(SP, book, text)
    per[book] += 1
    ka, kb = sorted(map(str, a)), sorted(map(str, b))   # check() returns the gap list; check_launch is the shared helper's
    if ka != kb:
        diffs.append({"book": book, "message": path, "installed": ka, "candidate": kb})
print(json.dumps({"compared_per_book": dict(sorted(per.items())), "missing_on_disk_per_book": dict(sorted(missing.items())),
                  "differences": len(diffs), "examples": diffs[:6]}, ensure_ascii=False, indent=1)[:4000])
