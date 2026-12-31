"""Dry-render Acts lanes D and T2 through phase0_lanes/build_launch.py with the grant STUBBED, in a scratch box.

Nothing is written under SP: build_launch's HERE (templates in, brief out) and SCR (message out) are rebound to a
fresh box outside SP, the templates are copied there, and _grant() returns a stub (the real grant is not installed).
Checks: no unfilled placeholder; `#e1` exactly once; the brief pin check returns MATCH on the rendered brief (it reads
the real pinned files); every pin row digest equals the file on disk. usage: python -B dry_build_launch.py <box_outside_SP>
"""
import io
import json
import re
import shutil
import sys
from contextlib import redirect_stdout
from pathlib import Path

SP = Path(__file__).resolve().parents[2]
LANES_DIR = SP / "Acts" / "phase0_lanes"
BOX = Path(sys.argv[1]).resolve() / "dry_build"
assert SP not in BOX.parents, "the box must be outside SP"
if BOX.exists():
    shutil.rmtree(BOX)
(BOX / "lanes").mkdir(parents=True)
for t in LANES_DIR.glob("BRIEF_*.template.md"):
    shutil.copyfile(t, BOX / "lanes" / t.name)
sys.path.insert(0, str(LANES_DIR))
import build_launch as b  # noqa: E402

b.HERE = BOX / "lanes"
b.SCR = BOX / "scr"
REAL = "--real-grant" in sys.argv[2:]          # after the install: the real grant, and the launch check must MATCH
if not REAL:
    b._grant = lambda: ("OW-STUB", (1, 2), "AUTHORITY (OW-STUB; dry render only)")
results = []
for lane in ("D", "T2"):
    sys.argv = ["build_launch.py", "--lane", lane]
    buf = io.StringIO()
    with redirect_stdout(buf):
        b.main()
    rep = json.loads(buf.getvalue())
    body = Path(rep["brief"]).read_text(encoding="utf-8")
    rows = re.findall(r"^\| `SP\\\\?(.+?)` \| `([0-9a-f]{64})` \|$", body, re.M)
    bad = [r for r, h in rows if b.sha((SP / r.replace("\\", "/")).resolve().read_bytes()) != h]
    results += [("%s no placeholder" % lane, "{{" not in body),
                ("%s #e1 once" % lane, body.count("#e1") == 1),
                ("%s brief pin check MATCH" % lane, rep["brief_pin_check"] == "MATCH"),
                ("%s pin rows == pins (%d)" % (lane, rep["pins"]), len(rows) == rep["pins"]),
                ("%s every pin digest equals disk" % lane, not bad),
                ("%s brief and message outside SP" % lane, SP not in Path(rep["brief"]).parents
                 and SP not in Path(rep["message"]).parents),
                ("%s CR-free" % lane, b"\r" not in Path(rep["brief"]).read_bytes())]
    if REAL:
        results.append(("%s launch message check MATCH (real grant)" % lane, rep["launch_message_check"] == "MATCH"))
    print(lane, "brief", rep["brief_sha256"][:12], "pins", rep["pins"], "lines", body.count("\n"),
          "launch check (stub grant, expected not MATCH):", rep["launch_message_check"])
for n, ok in results:
    print("PASS" if ok else "FAIL", n)
print("%d/%d %s" % (sum(ok for _, ok in results), len(results), "GREEN" if all(ok for _, ok in results) else "RED"))
