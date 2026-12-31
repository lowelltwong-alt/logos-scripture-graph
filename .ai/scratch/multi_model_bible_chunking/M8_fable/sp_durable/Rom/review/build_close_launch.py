#!/usr/bin/env python3
"""Build one Romans close-kit brief and launch message from BRIEF_CLOSE.template.md and a lane spec (TE-1, TE-4: data,
not a new generator).

Romans port, 2026-12-14 (TE-1). The pins are MEASURED from disk. The key list comes from Rom/close/close_lanes.v1.json. It refuses: a brief that names
another book (E-65) unless the spec allows it, a brief that does not name the execution exactly once, a brief or message
that exists and differs (E-41, E-44), a pin listed twice, a token left unfilled, and a pin guard that is not CLEAR. It
then runs _brief_pin_check.py and _launch_message_check.py --book Rom.
A dry run writes the brief AND the message under SCR/dry_review and runs both checks on them; nothing goes to SP.

usage: build_close_launch.py --spec lane_spec_<LANE>.json [--dry-run] [--scr DIR]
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
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(BK / "phase0_lanes"))
from build_launch import MESSAGE, write_once, sha, LEDGER, M8, worker_block  # noqa: E402
import ast  # noqa: E402


def constant(name):
    """One constant of the installed review builder, read from its source: importing it would load the whole review tooling."""
    for n in ast.parse((HERE / "build_review_launch.py").read_text(encoding="utf-8")).body:
        if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", None) == name:
            return eval(compile(ast.Expression(n.value), name, "eval"), {"re": re})
    raise SystemExit("REFUSED: build_review_launch.py has no %s" % name)


OTHER_BOOK, OTHER_BOOK_ENGLISH = constant("OTHER_BOOK"), constant("OTHER_BOOK_ENGLISH")  # noqa: E402

SCR = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close")


def other_book(text):
    """The other-book name the brief carries, or None. A pinned path, a digest line and a quoted block are not the author's words."""
    own = "\n".join(x for x in text.split("\n") if not x.startswith(("| `", "- `", ">")))
    own = re.sub(r"`[^`\n]*`|\"[^\"\n]*\"", " ", own)
    return next((m.group(0) for m in OTHER_BOOK.finditer(own) if m.group(0) not in OTHER_BOOK_ENGLISH), None)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True)
    ap.add_argument("--dry-run", action="store_true", help="write the rendered brief to SCR/dry_review/ only")
    ap.add_argument("--scr", help="scratch root in place of SCR (proof runs only, with --dry-run)")
    args = ap.parse_args()
    if args.scr and not args.dry_run:
        raise SystemExit("REFUSED: --scr is for --dry-run only")
    scr = Path(args.scr) if args.scr else SCR
    s = json.loads((HERE / args.spec).read_text(encoding="utf-8"))
    if "task" not in s or s.get("template") != "BRIEF_CLOSE.template.md":
        raise SystemExit("REFUSED: not a close-kit lane spec")
    lane, attempt = s["lane"], s["attempt"]
    out = scr / s["out_dir"]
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
    if other_book(body) and not s.get("other_book_ok"):
        raise SystemExit("REFUSED: the brief names another book, %r (E-65)" % other_book(body))
    if body.count("execution `%s#e1`." % attempt) != 1 or body.count("#e1") != 1:
        raise SystemExit("REFUSED: the brief must name %s#e1 exactly once" % attempt)
    brief = HERE / ("BRIEF_%s.md" % lane)
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    run = lambda *a: subprocess.run([sys.executable, "-B", *a], cwd=str(SP), capture_output=True, text=True,  # noqa: E731
                                    encoding="utf-8", env=env)
    if args.dry_run:
        brief = scr / "dry_review" / brief.name
        brief.parent.mkdir(parents=True, exist_ok=True)
        brief.write_bytes(body.encode("utf-8"))
    else:
        g = run("campaign/_inflight_pin_guard.py", "--book", "Rom", "--target", "Rom/review/" + brief.name)
        if json.loads(g.stdout).get("verdict") != "CLEAR":
            raise SystemExit("REFUSED: the pin guard is not CLEAR on %s" % brief.name)
        write_once(brief, body.encode("utf-8"))
    bsha = sha(brief.read_bytes())
    msg = MESSAGE.format(ledger=str(LEDGER), brief=str(brief), sha=bsha, work=s["work"], efficiency=eff, out=str(out))
    mfile = (brief.parent if args.dry_run else HERE) / ("launch_message_%s.txt" % lane)
    if args.dry_run:
        mfile.write_bytes(msg.encode("utf-8"))
    else:
        write_once(mfile, msg.encode("utf-8"))
        (out / "work" / "tmp").mkdir(parents=True, exist_ok=True)
    pc = run("campaign/_brief_pin_check.py", "--brief", str(brief))
    lm = run("campaign/_launch_message_check.py", "--book", "Rom", "--message", str(mfile))
    print(json.dumps({"dry_run": args.dry_run, "lane": lane, "attempt": attempt, "brief": brief.name, "brief_bytes": brief.stat().st_size, "brief_sha256": bsha,
                      "pins": len(s["pins"]), "message": str(mfile), "message_sha256": sha(mfile.read_bytes()),
                      "brief_pin_check": json.loads(pc.stdout)["verdict"], "launch_message_check": json.loads(lm.stdout)["verdict"],
                      "launch_message_gaps": json.loads(lm.stdout)["gaps"]}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
