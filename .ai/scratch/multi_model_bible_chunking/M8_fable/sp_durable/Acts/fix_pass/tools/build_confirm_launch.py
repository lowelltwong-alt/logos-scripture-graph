"""Build one confirm share's brief and launch message (Acts, the fix round's own confirm; the coordinating session's rulings of 05:13Z and later), on the writer
builder's parts, as build_fix_launch.py does. Role in the shared launch check: confirm; model claude-sonnet-5-5 (OW-49: the confirm pass is a fresh Sonnet lane).
usage: build_confirm_launch.py --share CR1..CR4 [--execution N] [--views REL --template NAME] [--dry-run [--show DIR]]   (lives in Acts/fix_pass/tools; brief and message written in Acts/review, where append_review_row.py reads them; create-only)"""
import json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; REV = HERE.parents[1] / "review"; WL = HERE.parents[1] / "writer_lanes"; sys.path.insert(0, str(WL)); sys.dont_write_bytecode = True
import build_writer_launch as B                                                                          # noqa: E402
from build_launch import MESSAGE, write_once, sha, common, _grant, M8, worker_block                       # noqa: E402
import _launch_message_check as lmc                                                                      # noqa: E402
share = sys.argv[sys.argv.index("--share") + 1]; assert re.fullmatch(r"CR[1-4]", share), share
EX = int(sys.argv[sys.argv.index("--execution") + 1]) if "--execution" in sys.argv else 1; TAG = "" if EX == 1 else "_e%d" % EX
SP = B.SP; MODEL = lmc.SONNET; attempt = "acts_confirm_%s_a1" % share; out = Path(B.SCR) / ("lane_%s%s" % (share, TAG))
WORK = "checking listed changes to the candidate chunk rows of the book against the texts, accepting or flagging each with a reason"
VIEWS = sys.argv[sys.argv.index("--views") + 1] if "--views" in sys.argv else "fix_pass/confirm/v2"  # v2: a further sitting's views (fix_pass/confirm/f1)
TEMPLATE = sys.argv[sys.argv.index("--template") + 1] if "--template" in sys.argv else "BRIEF_CR.template.md"  # v2: BRIEF_CRF.template.md for a further sitting
VIEW, ITEMS, PLAN = ("Acts/%s/%s" % (VIEWS, f) for f in ("view_%s.md" % share, "items_%s.json" % share, "plan.json"))
grant = lmc.AUTHORITY["Acts"][0]; rng = lmc.ledger_range(M8, grant)  # not _grant(), which builds its paragraph for Opus
if rng is None: raise SystemExit("REFUSED: %s is absent from the ledger, or present more than once" % grant)
authority = lmc.authority_paragraph("Acts", M8, role="confirm", model=MODEL); eff = worker_block(M8)
its = json.loads((SP / ITEMS).read_text(encoding="utf-8")); plan = json.loads((SP / PLAN).read_text(encoding="utf-8"))
sh = [x for x in plan["shares"] if x["share"] == share][0]
import hashlib                                                                                           # noqa: E402
if hashlib.sha256((SP / VIEW).read_bytes()).hexdigest() != sh["view_sha256"]: raise SystemExit("REFUSED: the view is not at its plan digest")
PINS = [(VIEW, "READ whole, page by page, FIRST", "your share: the items, their context and the witness lines")] + common(grant, rng) + B.PINS_RUNNER


def build(dry):
    rows, uses = ["| File | sha256 |", "|---|---|"], ["", "How each pinned file is used:", ""]
    for rel, use, why in PINS:
        b = (SP / rel).read_bytes()
        if b"\r" in b: raise SystemExit("REFUSED: %s holds CR bytes" % rel)
        rows.append("| `SP\\%s` | `%s` |" % (rel.replace("/", "\\"), sha(b))); uses.append("- `SP\\%s`: %s; %s." % (rel.replace("/", "\\"), use, why))
    body = (HERE / TEMPLATE).read_text(encoding="utf-8")
    fill = {"{{SHARE}}": share, "{{ITEMS}}": str(len(its)), "{{NROWS}}": str(sh["n_rows"]), "{{CHANGED}}": str(plan["rows_changed"]), "{{ATTEMPT}}": attempt,
            "{{EXECUTION}}": attempt + "#e%d" % EX, "{{EFFICIENCY}}": eff, "{{OUT}}": str(out), "{{SP}}": str(SP), "{{PINS}}": "\n".join(rows + uses),
            "{{LINES}}": str((SP / VIEW).read_bytes().count(b"\n")), "{{ITEM_RANGE}}": ", ".join(x["item"] for x in its)}
    for k, v in fill.items():
        if k not in body: raise SystemExit("REFUSED: the template has no %s" % k)
        body = body.replace(k, v)
    if "{{" in body or body.count("LANE-MODEL: ") != 1: raise SystemExit("REFUSED: unfilled placeholders, or not one LANE-MODEL line")
    m2 = B.OTHER_BOOK.search(body)
    if m2: raise SystemExit("REFUSED: the brief names another book, %r (E-65)" % m2.group(0))
    data = body.encode("utf-8"); brief, mfile = REV / ("BRIEF_%s%s.md" % (share, TAG)), REV / ("launch_message_%s%s.txt" % (share, TAG))
    msg = MESSAGE.format(work=WORK, authority=authority, brief=str(brief), sha=sha(data), efficiency=eff, out=str(out))
    res = {"share": share, "out": str(out), "brief_sha256": sha(data), "brief_lines": body.count("\n"), "pins": len(PINS), "message_sha256": sha(msg.encode("utf-8"))}
    if dry:
        if "--show" in sys.argv:
            d = Path(sys.argv[sys.argv.index("--show") + 1]); (d / brief.name).write_bytes(data); (d / mfile.name).write_bytes(msg.encode("utf-8"))
        return res
    for t in (brief, mfile):
        v = B.run("campaign/_inflight_pin_guard.py", "--book", "Acts", "--target", "Acts/review/" + t.name)
        if v.get("verdict") != "CLEAR": raise SystemExit("REFUSED: pin guard %s" % json.dumps(v)[:300])
    write_once(brief, data); write_once(mfile, msg.encode("utf-8"))
    res["pin_check"] = B.run("campaign/_brief_pin_check.py", "--brief", str(brief)).get("verdict")
    res["launch_check"] = B.run("campaign/_launch_message_check.py", "--book", "Acts", "--message", str(mfile), "--lane-model", MODEL).get("verdict")
    return res


r = build("--dry-run" in sys.argv); print(json.dumps(r)); sys.exit(0 if "--dry-run" in sys.argv or (r["pin_check"], r["launch_check"]) == ("MATCH", "MATCH") else 1)
