"""Append OW-48 to the M8 ledger and install the new launch check, in one guarded run, then verify. Every gate is
asserted in code; any refusal stops the run before the next write.

  1. The in-flight pin guard must answer CLEAR for EVERY live book (Rev, Rom, Heb, Matt, Acts, Mark, Luke) on BOTH
     targets (the ledger and campaign/_launch_message_check.py).
  2. Re-scan: the ledger is at --ledger-before; it has no '## OWNER DIRECTIVE OW-48 (' heading; its highest OW heading
     is below 48 and no OW-48 heading exists anywhere in it.
  3. Append the entry file with campaign/_guarded_md_append.py (expect-before pinned).
  4. Replace the check with campaign/_replace_inplace.py --book Acts (expect-before pinned; .pre_<sha12> kept). If this
     step refuses, the ledger append stands (append-only) and the run reports it; the check is unchanged.
  5. Verify: the installed check's sha256 equals --check-after; its selftest passes; ledger_range finds exactly one
     OW-48 entry whose text equals the entry file; authority_paragraph('Acts'|'Mark'|'Luke') builds; OW-36 books keep
     their grant.
--dry runs gates 1-2 and the two tools' own --dry modes only.
usage: python -B install_ow48.py --entry FILE --source FILE --ledger-before SHA --check-before SHA --check-after SHA [--dry]
"""
import argparse
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
from pathlib import Path

SP = Path(__file__).resolve().parents[2]
M8 = SP.parent
LEDGER = M8 / "ERROR_PATTERN_LEDGER.v1.md"
CHECK = SP / "campaign" / "_launch_message_check.py"
BOOKS = ["Rev", "Rom", "Heb", "Matt", "Acts", "Mark", "Luke"]
TARGETS = ["../ERROR_PATTERN_LEDGER.v1.md", "campaign/_launch_message_check.py"]
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
env = dict(os.environ, PYTHONUTF8="1")
ap = argparse.ArgumentParser()
for k in ("--entry", "--source", "--ledger-before", "--check-before", "--check-after"):
    ap.add_argument(k, required=True)
ap.add_argument("--dry", action="store_true")
a = ap.parse_args()


def run(*args):
    r = subprocess.run([sys.executable, "-B", *args], cwd=str(SP), capture_output=True, text=True, encoding="utf-8",
                       env=env)
    return r.returncode, r.stdout, r.stderr


report = {"mode": "dry" if a.dry else "install"}
# 1. guard, every book, both targets
pins = []
for t in TARGETS:
    for b in BOOKS:
        rc, out, err = run("campaign/_inflight_pin_guard.py", "--book", b, "--target", t)
        v = json.loads(out)
        if v.get("verdict") != "CLEAR":
            pins.append([b, t, v.get("verdict"), v.get("in_flight")])
report["guard"] = "CLEAR x%d" % (len(TARGETS) * len(BOOKS)) if not pins else pins
if pins:
    print(json.dumps(report, ensure_ascii=False, indent=1))
    raise SystemExit("REFUSED at gate 1: not CLEAR for every book")
# 2. re-scan
led = LEDGER.read_bytes()
assert sha(led) == a.ledger_before, "ledger is at %s, not --ledger-before" % sha(led)
text = led.decode("utf-8")
ow_heads = [int(m.group(1)) for ln in text.splitlines() if ln.startswith("## ")
            for m in re.finditer(r"\bOW-(\d+)\b", ln)]
assert "## OWNER DIRECTIVE OW-48 (" not in text and 48 not in ow_heads and max(ow_heads) < 48, "OW-48 not free"
entry = Path(a.entry).read_bytes().decode("utf-8")
assert entry.startswith("## OWNER DIRECTIVE OW-48 (") and "\r" not in entry
src = Path(a.source).read_bytes()
assert sha(src) == a.check_after, "source is at %s, not --check-after" % sha(src)
assert sha(CHECK.read_bytes()) == a.check_before, "the check is not at --check-before"
report["rescan"] = {"max_ow_heading": max(ow_heads), "ow48_free": True}
# 3. append  4. replace (or their dry modes)
dry = ["--dry"] if a.dry else []
rc, out, err = run("campaign/_guarded_md_append.py", "--target", str(LEDGER), "--expect-before", a.ledger_before,
                   "--text", a.entry, *dry)
report["append"] = {"rc": rc, "out_tail": out.strip()[-300:], "err": err.strip()[-300:]}
if rc != 0:
    print(json.dumps(report, ensure_ascii=False, indent=1))
    raise SystemExit("REFUSED at step 3 (append); nothing written")
if not a.dry:
    report["ledger_after"] = sha(LEDGER.read_bytes())
rc, out, err = run("campaign/_replace_inplace.py", "--book", "Acts", "--target", "campaign/_launch_message_check.py",
                   "--source", a.source, "--expect-before", a.check_before, *dry)
report["replace"] = {"rc": rc, "out": out.strip()[-400:], "err": err.strip()[-300:]}
if rc != 0:
    print(json.dumps(report, ensure_ascii=False, indent=1))
    raise SystemExit("STOPPED at step 4 (replace refused)%s" % ("" if a.dry else "; the OW-48 append stands"))
if a.dry:
    print(json.dumps(report, ensure_ascii=False, indent=1))
    raise SystemExit(0)
# 5. verify
inst = CHECK.read_bytes()
v = {"check_sha256": sha(inst), "check_is_candidate": sha(inst) == a.check_after}
rc, out, err = run("campaign/_launch_message_check.py", "--selftest")
v["selftest"] = out.strip()[-120:]
spec = importlib.util.spec_from_file_location("lmc_installed_now", str(CHECK))
mod = importlib.util.module_from_spec(spec)
sys.path.insert(0, str(SP / "campaign"))
sys.dont_write_bytecode = True
spec.loader.exec_module(mod)
rng = mod.ledger_range(M8, "OW-48")
lines = LEDGER.read_text(encoding="utf-8").splitlines()
v["ow48_lines"] = rng
v["ow48_text_equals_entry"] = rng is not None and "\n".join(lines[rng[0] - 1:rng[1]]) == entry.strip("\n")
v["paragraph_builds"] = {b: ("lines %d-%d" % rng) in mod.authority_paragraph(b, M8) for b in ("Acts", "Mark", "Luke")}
v["grants"] = {b: mod.AUTHORITY[b][0] for b in ("Rom", "Rev", "Heb", "Matt", "Acts", "Mark", "Luke")}
report["verify"] = v
ok = (v["check_is_candidate"] and '"PASS"' in v["selftest"] and v["ow48_text_equals_entry"]
      and all(v["paragraph_builds"].values())
      and all(v["grants"][b] == "OW-36" for b in ("Rom", "Rev", "Heb", "Matt"))
      and all(v["grants"][b] == "OW-48" for b in ("Acts", "Mark", "Luke")))
report["verdict"] = "INSTALLED_AND_VERIFIED" if ok else "INSTALLED_VERIFY_FAILED"
print(json.dumps(report, ensure_ascii=False, indent=1))
raise SystemExit(0 if ok else 1)
