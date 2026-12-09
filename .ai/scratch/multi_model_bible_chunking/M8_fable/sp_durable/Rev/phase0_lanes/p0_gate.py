#!/usr/bin/env python3
"""Run the E-62 prelaunch gate on one Revelation Phase 0 launch message, and print the prompt to send IN FULL.

Why (2026-12-09, TA2): the orchestrator ran the gate, printed only its GATE line and a 16-character digest prefix, then
typed the launch prompt from an earlier one and made up the rest of the brief digest. The lane hard-stopped on the
mismatch, as its brief requires. This wrapper makes the whole prompt the only thing the gate step prints, so the prompt
is copied, never composed:
  - it runs 1Cor/review/tools/prelaunch_gate.py --book Rev --message PATH (the gate stays the last check);
  - on FAIL it prints the gate's output and exits 1, printing no prompt;
  - on PASS it checks that the gate's prompt block equals the message file byte for byte, and that every BRIEF line's
    digest equals the brief file's sha256 on disk, then prints the clock (date -u form), the GATE line and the prompt
    between =====SEND===== and =====END SEND=====.
Run it as the LAST command before the Agent call and paste the text between the markers exactly.

Why the ref scan (2026-12-09, C1): the orchestrator ported BRIEF_C1 from Romans and a bullet survived that asked the
checker to re-measure Romans' claims at 4:18, 9:25, 15:10, 3:27, 10:19 and others, verses Revelation does not have, with
two stale Romans counts beside it. The checker caught it. So before printing a prompt, every brief it names is scanned:
each bare chapter:verse ref and each [web:|rp:|sbl:]Rev.C.V ref must name a real Revelation verse (sbl: on SBLGNT's
face; 12:18 and Rev.12.18 are the declared zone and always pass), unless ALLOW lists that exact ref for that brief as
deliberate (a Romans zone named as Romans', or a ref the brief tells a lane to refuse). Any other ref refuses the launch.

usage: p0_gate.py --message PATH
       p0_gate.py --scan-only BRIEF_PATH   (print the brief's unreal refs; exit 1 if any)
"""
import argparse
import hashlib
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
SP = Path(__file__).resolve().parent.parent.parent
GATE = SP / "1Cor" / "review" / "tools" / "prelaunch_gate.py"
BRIEF = re.compile(r"^BRIEF: (.+?) sha256 ([0-9a-f]{64})\s*$", re.M)
COLON_REF = re.compile(r"(?<![\d.:])(\d{1,2}):(\d{1,3})(?![\d:])")
REV_REF = re.compile(r"(?<![A-Za-z])((?:web|rp|sbl):)?Rev\.(\d{1,2})\.(\d{1,3})(?!\d)")
ALLOW = {
    "BRIEF_C1": {"sbl:Rev.12.19"},
    "BRIEF_T1": {"14:24", "16:25", "22:22", "Rev.22.22"},
    "BRIEF_T2": {"14:23", "14:24", "16:25", "Rev.22.22", "sbl:Rev.12.19"},
    "BRIEF_TA1": {"22:22"},
    "BRIEF_T1A1": {"14:24", "16:25", "22:22", "Rev.22.22"},
    "BRIEF_T1A2": {"14:24", "16:25", "22:22", "Rev.22.22"},
    "BRIEF_T1B": {"14:24", "16:25", "22:22", "Rev.22.22"},
    "BRIEF_T3A1": {"14:24", "16:25"},
    "BRIEF_FX": {"22:22"},
    "BRIEF_FXA1": {"22:22"},
    "BRIEF_FXA2": {"22:22"},
    "BRIEF_FXB": {"22:22"},
}


def _rev_lib():
    import importlib.util
    spec = importlib.util.spec_from_file_location("rev_lib_gate", SP / "Rev" / "tools" / "rev_lib.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.LAST_VERSE, mod.SBL_LAST_VERSE


def unreal_refs(brief):
    lv, slv = _rev_lib()
    stem = re.sub(r"_e\d+$", "", Path(brief).stem)
    allow = ALLOW.get(stem, set())
    bad = []
    for k, line in enumerate(Path(brief).read_text(encoding="utf-8").splitlines(), 1):
        for m in COLON_REF.finditer(line):
            c, v = int(m.group(1)), int(m.group(2))
            if (c, v) != (12, 18) and not (c in lv and 1 <= v <= lv[c]) and m.group(0) not in allow:
                bad.append((k, m.group(0)))
        for m in REV_REF.finditer(line):
            face, c, v = m.group(1), int(m.group(2)), int(m.group(3))
            table = slv if face == "sbl:" else lv
            if (c, v) != (12, 18) and not (c in table and 1 <= v <= table[c]) and \
                    m.group(0) not in allow and m.group(0)[len(face or ""):] not in allow:
                bad.append((k, m.group(0)))
    return bad


ap = argparse.ArgumentParser()
g = ap.add_mutually_exclusive_group(required=True)
g.add_argument("--message")
g.add_argument("--scan-only")
a = ap.parse_args()
if a.scan_only:
    bad = unreal_refs(a.scan_only)
    print({"brief": a.scan_only, "unreal_refs": len(bad), "refs": bad[:20]})
    sys.exit(1 if bad else 0)
msg = Path(a.message)
raw = msg.read_bytes()
if b"\r" in raw:
    raise SystemExit("REFUSED: the message file carries CR bytes")
p = subprocess.run([sys.executable, "-B", str(GATE), "--book", "Rev", "--message", str(msg)], cwd=str(SP),
                   capture_output=True, text=True, encoding="utf-8")
out = p.stdout
gate = [ln for ln in out.splitlines() if ln.startswith("GATE:")]
if p.returncode != 0 or not gate or not gate[0].startswith("GATE: PASS"):
    sys.stdout.write(out + p.stderr)
    raise SystemExit("REFUSED: the gate did not pass; no prompt is printed")
m = re.search(r"=====BEGIN PROMPT=====\n(.*?)\n?=====END PROMPT=====", out, re.S)
if not m:
    raise SystemExit("REFUSED: the gate printed no prompt block")
block = m.group(1)
if block.rstrip("\n") != raw.decode("utf-8").rstrip("\n"):
    raise SystemExit("REFUSED: the gate's prompt block differs from the message file")
briefs = BRIEF.findall(block)
if not briefs:
    raise SystemExit("REFUSED: the prompt names no brief")
for path, digest in briefs:
    if hashlib.sha256(Path(path).read_bytes()).hexdigest() != digest:
        raise SystemExit("REFUSED: brief digest in the prompt differs from the file on disk: %s" % path)
    bad = unreal_refs(path)
    if bad:
        raise SystemExit("REFUSED: the brief names refs that are no Revelation verse (not in ALLOW): %s %s"
                         % (Path(path).name, bad[:12]))
print(datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
print(gate[0])
print("=====SEND=====")
print(block.rstrip("\n"))
print("=====END SEND=====")
