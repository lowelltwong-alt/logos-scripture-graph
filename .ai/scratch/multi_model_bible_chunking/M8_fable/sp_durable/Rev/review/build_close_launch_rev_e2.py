#!/usr/bin/env python3
"""Build one Revelation close-kit brief and launch message from BRIEF_CLOSE.template.md and a lane spec (TE-1, TE-4).

Ported 2026-12-22 by CK1 (rev_close_kit_build_ck1_a1#e1) from Rom/review/build_close_launch.py, by reading. What differs:
  * EACH LANE'S OWN MODEL (OW-42, OW-44). The model, the Agent-tool model word, the role text and the message's model sentence
    come from Rev/close/lane_params.v1.json `lane_models`, never from a constant. The brief carries `LANE-MODEL: <id>` once; the
    message's sentence must name that id exactly once ("this lane runs on <id>"); the launch-message check runs with
    --lane-model <id>, so a brief, a message and a launch call that disagree are refused.
  * The message text and the Revelation model sentences are read, never imported, from Rev/phase0_lanes/build_launch.py
    (MESSAGE, OPUS_LINE, FABLE_BOSS_LINE, FABLE_CHECK_LINE, OPUS_CHECK_LINE): copied from the tool, not composed (OW-43 a).
    Importing that module would load the whole Phase 0 harness. A Fable sentence that says "runs on Fable" takes the model
    id by one exact replacement the parameters name, and the result is checked.
  * The other-book check carries its own list of book names (Revelation's review builder is not imported).
It refuses: a spec that is not a close-kit spec; a lane with no lane_models entry; a model sentence that does not name the
lane's model exactly once; a brief that names another book (E-65) unless the spec allows it; a brief that does not name the
execution exactly once; a pin listed twice; a token left unfilled; a brief or message that exists and differs (E-41, E-44); a
pin guard that is not CLEAR. It then runs _brief_pin_check.py and _launch_message_check.py --book Rev --lane-model <id>.
A dry run writes the brief AND the message under SCR/dry_review and runs both checks on them; nothing goes to SP.

This copy (2026-12-22, the orchestrator) differs from build_close_launch_rev.py 0d73ca6d3fd1, which frozen records pin and which stays
as it is, in one thing: the spec may name the execution (`execution`, #e1 to #e9), so that a run that stopped before its work can be
launched again under the next one (R209, lane B of a5). A spec without the key gives the same brief as before.

usage: build_close_launch_rev_e2.py --spec lane_spec_<LANE>.json [--dry-run] [--scr DIR]
"""
import argparse
import ast
import hashlib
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
M8 = SP.parent
LEDGER = M8 / "ERROR_PATTERN_LEDGER.v1.md"
sys.path.insert(0, str(SP / "campaign"))
from m8_execution_efficiency import worker_block  # noqa: E402  the efficiency launch contract
SCR = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_close")
LANE_RX = re.compile(r"[Tt]his lane runs on (claude-[a-z0-9-]*[a-z0-9])")
# Every other book of the canon, by campaign id and by English name, case-sensitive. "Mark", "Acts", "Job", "Ruth", "Kings" and
# "Psalm" are hits with their capital, so a sentence about a mark is not a book. "Numbers" and "Judges" are matched by id only (Num, Judg).
OTHER_BOOK = re.compile(r"\b(?:Gen|Exod|Lev|Num|Deut|Josh|Judg|1Sam|2Sam|1Kgs|2Kgs|1Chr|2Chr|Ezra|Neh|Esth|Ps|Prov|Eccl|Song|Isa|Jer|Lam|"
                        r"Ezek|Dan|Hos|Joel|Amos|Obad|Jonah|Mic|Nah|Hab|Zeph|Hag|Zech|Mal|Matt|Luke|John|Rom|1Cor|2Cor|Gal|Eph|Phil|Col|"
                        r"1Thess|2Thess|1Tim|2Tim|Titus|Phlm|Heb|Jas|1Pet|2Pet|1John|2John|3John|Jude|Genesis|Exodus|Leviticus|"
                        r"Deuteronomy|Joshua|Samuel|Chronicles|Nehemiah|Esther|Psalms|Proverbs|Ecclesiastes|Isaiah|Jeremiah|"
                        r"Lamentations|Ezekiel|Daniel|Hosea|Obadiah|Micah|Nahum|Habakkuk|Zephaniah|Haggai|Zechariah|Malachi|Matthew|"
                        r"Romans|Corinthians|Galatians|Ephesians|Philippians|Colossians|Thessalonians|Timothy|Philemon|Hebrews|James|"
                        r"Peter|Ruth|Job|Mark|Acts|Kings|Psalm)\b")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def write_once(p, data):
    if p.exists() and p.read_bytes() != data:
        raise SystemExit("REFUSED: %s exists and differs" % p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data)


def constant(rel, name):
    """One string constant of an installed Revelation tool, read from its source (ast), never by importing the tool."""
    for n in ast.parse((SP / rel).read_text(encoding="utf-8")).body:
        if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", None) == name:
            v = ast.literal_eval(n.value)
            if isinstance(v, str):
                return v
    raise SystemExit("REFUSED: %s holds no string constant %s" % (rel, name))


def model_line(entry):
    """The message's model sentence for one lane, from lane_params, checked to name the lane's model exactly once."""
    ml = entry.get("model_line") or {}
    if "text" in ml:
        line = ml["text"]
    else:
        line = constant(ml["from"], ml["constant"])
        if ml.get("fill"):
            old, new = ml["fill"]
            if line.count(old) != 1:
                raise SystemExit("REFUSED: %s does not hold %r exactly once" % (ml["constant"], old))
            line = line.replace(old, new)
    named = LANE_RX.findall(line)
    if named != [entry["model"]]:
        raise SystemExit("REFUSED: the model sentence names %r, the lane runs on %s" % (named, entry["model"]))
    return line


def other_book(text):
    """The other-book name the brief carries, or None. A pinned path, a digest line and a quoted block are not the author's words."""
    own = "\n".join(x for x in text.split("\n") if not x.startswith(("| `", "- `", ">")))
    own = re.sub(r"`[^`\n]*`|\"[^\"\n]*\"", " ", own)
    m = OTHER_BOOK.search(own)
    return m.group(0) if m else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True)
    ap.add_argument("--dry-run", action="store_true", help="write the rendered brief and message to SCR/dry_review/ only")
    ap.add_argument("--scr", help="scratch root in place of SCR (proof runs only, with --dry-run)")
    args = ap.parse_args()
    if args.scr and not args.dry_run:
        raise SystemExit("REFUSED: --scr is for --dry-run only")
    scr = Path(args.scr) if args.scr else SCR
    s = json.loads((HERE / args.spec).read_text(encoding="utf-8"))
    if "task" not in s or s.get("template") != "BRIEF_CLOSE.template.md":
        raise SystemExit("REFUSED: not a close-kit lane spec")
    lane, attempt = s["lane"], s["attempt"]
    ex = s.get("execution", "#e1")   # a run that stopped before its work is launched again under the next execution
    if not re.fullmatch(r"#e[1-9]", ex):
        raise SystemExit("REFUSED: the spec's execution is not #e1 to #e9")
    lp = json.loads((BK / "close" / "lane_params.v1.json").read_text(encoding="utf-8"))
    entry = (lp.get("lane_models") or {}).get(lane)
    if not entry or not entry.get("model") or not entry.get("agent_model") or not entry.get("role_text"):
        raise SystemExit("REFUSED: %s has no model, agent_model and role_text in Rev/close/lane_params.v1.json lane_models" % lane)
    model, line = entry["model"], model_line(entry)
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
    fill = {"{{LANE}}": lane, "{{SP}}": str(SP), "{{OUT}}": str(out), "{{MODEL}}": model, "{{MODEL_ROLE}}": entry["role_text"],
            "{{PINS}}": "\n".join(rows + uses), "{{ATTEMPT}}": attempt, "{{EXECUTION}}": attempt + ex,
            "{{DELIVERABLE}}": s["deliverable"], "{{EFFICIENCY}}": eff + "EFFICIENCY-OUT: %s\n" % out,
            "{{TITLE}}": s["title"], "{{TASK}}": task, "{{BUDGET}}": s["budget"],
            "{{KEYS}}": ", ".join("`%s`" % k for k in keys)}
    body = (HERE / s["template"]).read_text(encoding="utf-8")
    for k in ("{{TASK}}",) + tuple(x for x in fill if x != "{{TASK}}"):   # the task first: it carries {{OUT}}-free text
        body = body.replace(k, fill[k])
    left = re.findall(r"\{\{[A-Z_0-9]+\}\}", body)
    if left:
        raise SystemExit("REFUSED: unfilled token %s" % left[0])
    if other_book(body) and not s.get("other_book_ok"):
        raise SystemExit("REFUSED: the brief names another book, %r (E-65)" % other_book(body))
    if body.count("execution `%s%s`." % (attempt, ex)) != 1 or len(re.findall(r"#e\d", body)) != 1:
        raise SystemExit("REFUSED: the brief must name %s%s exactly once, and no other execution" % (attempt, ex))
    if re.findall(r"^LANE-MODEL: (\S+)[ \t]*$", body, re.M) != [model]:
        raise SystemExit("REFUSED: the brief must hold exactly one 'LANE-MODEL: %s' line" % model)
    brief = HERE / ("BRIEF_%s.md" % lane)
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    run = lambda *a: subprocess.run([sys.executable, "-B", *a], cwd=str(SP), capture_output=True, text=True,  # noqa: E731
                                    encoding="utf-8", env=env)
    if args.dry_run:
        brief = scr / "dry_review" / brief.name
        brief.parent.mkdir(parents=True, exist_ok=True)
        brief.write_bytes(body.encode("utf-8"))
    else:
        g = run("campaign/_inflight_pin_guard.py", "--book", "Rev", "--target", "Rev/review/" + brief.name)
        if json.loads(g.stdout).get("verdict") != "CLEAR":
            raise SystemExit("REFUSED: the pin guard is not CLEAR on %s" % brief.name)
        write_once(brief, body.encode("utf-8"))
    bsha = sha(brief.read_bytes())
    msg = constant("Rev/phase0_lanes/build_launch.py", "MESSAGE").format(
        ledger=str(LEDGER), brief=str(brief), sha=bsha, work=s["work"], efficiency=eff, out=str(out), model_line=line)
    if LANE_RX.findall(msg) != [model]:
        raise SystemExit("REFUSED: the message must name the lane's model %s exactly once" % model)
    mfile = (brief.parent if args.dry_run else HERE) / ("launch_message_%s.txt" % lane)
    if args.dry_run:
        mfile.write_bytes(msg.encode("utf-8"))
    else:
        write_once(mfile, msg.encode("utf-8"))
        (out / "work" / "tmp").mkdir(parents=True, exist_ok=True)
    pc = run("campaign/_brief_pin_check.py", "--brief", str(brief))
    lm = run("campaign/_launch_message_check.py", "--book", "Rev", "--message", str(mfile), "--lane-model", model)
    print(json.dumps({"dry_run": args.dry_run, "lane": lane, "attempt": attempt, "model": model, "agent_model": entry["agent_model"],
                      "brief": brief.name, "brief_bytes": brief.stat().st_size, "brief_sha256": bsha, "pins": len(s["pins"]),
                      "message": str(mfile), "message_sha256": sha(mfile.read_bytes()),
                      "brief_pin_check": json.loads(pc.stdout)["verdict"], "launch_message_check": json.loads(lm.stdout)["verdict"],
                      "launch_message_gaps": json.loads(lm.stdout)["gaps"]}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
