#!/usr/bin/env python3
"""Build one John close-kit brief and launch message from BRIEF_CLOSE.template.md and a lane spec (TE-1, TE-4: data,
not a new generator).

Ported 2026-12-08 from 1Cor/review/build_delta_launch.py, close-kit branch only (a spec without a `task` key refuses).
The pins are MEASURED from disk. The key list comes from John/close/close_lanes.v1.json. It refuses: a brief that names
another book (E-65) unless the spec allows it, a brief that does not name the execution exactly once, a brief or message
that exists and differs (E-41, E-44), a pin listed twice, a token left unfilled, and a pin guard that is not CLEAR. It
then runs _brief_pin_check.py and _launch_message_check.py --book John.

usage: build_close_launch.py --spec lane_spec_<LANE>.json [--dry-run]
"""
import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
BK = HERE.parent
SP = BK.parent
sys.path.insert(0, str(BK / "writer_lanes"))
sys.path.insert(0, str(BK / "phase0_lanes"))
from build_launch import MESSAGE, write_once, sha, LEDGER, M8, worker_block  # noqa: E402
from build_writer_launch import OTHER_BOOK  # noqa: E402

SCR = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9"
           r"\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True)
    ap.add_argument("--dry-run", action="store_true", help="write the rendered brief to SCR/dry_review/ only")
    args = ap.parse_args()
    s = json.loads((HERE / args.spec).read_text(encoding="utf-8"))
    if "task" not in s or s.get("template") != "BRIEF_CLOSE.template.md":
        raise SystemExit("REFUSED: not a close-kit lane spec")
    lane, attempt = s["lane"], s["attempt"]
    out = SCR / s["out_dir"]
    rows = ["| input | sha256 |", "|---|---|"]
    uses = ["", "How you may use each input:", ""]
    for rel, use, what in s["pins"]:
        win = "SP\\" + rel.replace("/", "\\")
        rows.append("| `%s` | `%s` |" % (win, sha((SP / rel).read_bytes())))
        uses.append("- `%s`: %s. %s." % (win, use, what[0].upper() + what[1:]))
    if len({p[0] for p in s["pins"]}) != len(s["pins"]):
        raise SystemExit("REFUSED: a pin is listed twice")
    if s.get("unpinned_note"):
        uses += ["", s["unpinned_note"]]
    eff = worker_block(M8)
    keys = json.loads((BK / "close" / "close_lanes.v1.json").read_text(encoding="utf-8"))["lanes"][lane]["keys"]
    task = (SP / s["task"]).read_text(encoding="utf-8").rstrip("\n")
    for k, v in s.get("task_fill", {}).items():
        task = task.replace("{{%s}}" % k, v)
    fill = {"{{LANE}}": lane, "{{SP}}": str(SP), "{{OUT}}": str(out),
            "{{PINS}}": "\n".join(rows + uses), "{{ATTEMPT}}": attempt, "{{EXECUTION}}": attempt + "#e1",
            "{{DELIVERABLE}}": s["deliverable"], "{{EFFICIENCY}}": eff + "EFFICIENCY-OUT: %s\n" % out,
            "{{TITLE}}": s["title"], "{{TASK}}": task, "{{BUDGET}}": s["budget"],
            "{{KEYS}}": ", ".join("`%s`" % k for k in keys)}
    body = (HERE / s["template"]).read_text(encoding="utf-8")
    for k in ("{{TASK}}",) + tuple(x for x in fill if x != "{{TASK}}"):   # the task first: it carries {{OUT}}-free text
        body = body.replace(k, fill[k])
    left = re.findall(r"\{\{[A-Z_]+\}\}", body)
    if left:
        raise SystemExit("REFUSED: unfilled token %s" % left[0])
    if OTHER_BOOK.search(body) and not s.get("other_book_ok"):
        raise SystemExit("REFUSED: the brief names another book, %r (E-65)" % OTHER_BOOK.search(body).group(0))
    if body.count("execution `%s#e1`." % attempt) != 1 or body.count("#e1") != 1:
        raise SystemExit("REFUSED: the brief must name %s#e1 exactly once" % attempt)
    brief = HERE / ("BRIEF_%s.md" % lane)
    if args.dry_run:
        dry = SCR / "dry_review" / brief.name
        dry.parent.mkdir(parents=True, exist_ok=True)
        dry.write_bytes(body.encode("utf-8"))
        print(json.dumps({"dry_run": str(dry), "bytes": len(body.encode("utf-8")), "pins": len(s["pins"])}, indent=1))
        return 0
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    run = lambda *a: subprocess.run([sys.executable, "-B", *a], cwd=str(SP), capture_output=True, text=True,  # noqa: E731
                                    encoding="utf-8", env=env)
    g = run("campaign/_inflight_pin_guard.py", "--book", "John", "--target", "John/review/" + brief.name)
    if json.loads(g.stdout).get("verdict") != "CLEAR":
        raise SystemExit("REFUSED: the pin guard is not CLEAR on %s" % brief.name)
    write_once(brief, body.encode("utf-8"))
    bsha = sha(brief.read_bytes())
    msg = MESSAGE.format(ledger=str(LEDGER), brief=str(brief), sha=bsha, work=s["work"], efficiency=eff, out=str(out))
    mfile = SCR / "john_review_msgs" / ("launch_message_%s.txt" % lane)
    write_once(mfile, msg.encode("utf-8"))
    (out / "work" / "tmp").mkdir(parents=True, exist_ok=True)
    pc = run("campaign/_brief_pin_check.py", "--brief", str(brief))
    lm = run("campaign/_launch_message_check.py", "--book", "John", "--message", str(mfile))
    print(json.dumps({"lane": lane, "attempt": attempt, "brief": brief.name, "brief_bytes": brief.stat().st_size, "brief_sha256": bsha,
                      "pins": len(s["pins"]), "message": str(mfile), "message_sha256": sha(mfile.read_bytes()),
                      "brief_pin_check": json.loads(pc.stdout)["verdict"], "launch_message_check": json.loads(lm.stdout)["verdict"],
                      "launch_message_gaps": json.loads(lm.stdout)["gaps"]}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
