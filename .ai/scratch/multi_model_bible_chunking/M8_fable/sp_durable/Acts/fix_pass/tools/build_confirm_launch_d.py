"""Build one share's brief and launch message for the confirm pass of Acts' disputes record (the coordinating session's ruling (a)+(b) of
2026-12-22), on the parts build_confirm_launch.py uses. Lane CD1..CD4; role confirm; model claude-sonnet-5-5 (OW-49).
usage: build_confirm_launch_d.py --share D1..D4 --views REL [--execution N] [--dry-run [--show DIR]]
  REL is the views folder under sp_durable/Acts (plan.json, view_Dn.md, items_Dn.json). Lives in Acts/fix_pass/tools; brief and message
  are written create-only in Acts/review, where append_review_row.py reads them, after the pin guard says CLEAR for each."""
import hashlib, json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; REV = HERE.parents[1] / "review"; WL = HERE.parents[1] / "writer_lanes"; sys.path.insert(0, str(WL)); sys.dont_write_bytecode = True
import build_writer_launch as B                                                                          # noqa: E402
from build_launch import MESSAGE, write_once, sha, common, M8, worker_block                              # noqa: E402
import _launch_message_check as lmc                                                                      # noqa: E402
share = sys.argv[sys.argv.index("--share") + 1]; assert re.fullmatch(r"D[1-6]", share), share   # D5: the follow-up sitting; D6: the sitting on the fields changed after it (rulings of 2026-12-22)
EX = int(sys.argv[sys.argv.index("--execution") + 1]) if "--execution" in sys.argv else 1; TAG = "" if EX == 1 else "_e%d" % EX
lane = "C" + share; SP = B.SP; MODEL = lmc.SONNET; attempt = "acts_confirm_%s_a1" % lane; out = Path(B.SCR) / ("lane_%s%s" % (lane, TAG))
WORK = "checking what story writers wrote about the decisions on the book's candidate chunk rows against the decision record, accepting or flagging each with a reason"
VIEWS = sys.argv[sys.argv.index("--views") + 1]; TEMPLATE = "BRIEF_CRDF.template.md" if share in ("D5", "D6") else "BRIEF_CRD.template.md"
VIEW, ITEMS, PLAN = ("Acts/%s/%s" % (VIEWS, f) for f in ("view_%s.md" % share, "items_%s.json" % share, "plan.json"))
grant = lmc.AUTHORITY["Acts"][0]; rng = lmc.ledger_range(M8, grant)
if rng is None: raise SystemExit("REFUSED: %s is absent from the ledger, or present more than once" % grant)
authority = lmc.authority_paragraph("Acts", M8, role="confirm", model=MODEL); eff = worker_block(M8)
its = json.loads((SP / ITEMS).read_text(encoding="utf-8")); plan = json.loads((SP / PLAN).read_text(encoding="utf-8"))
sh = [x for x in plan["shares"] if x["share"] == share][0]; vb = (SP / VIEW).read_bytes()
if hashlib.sha256(vb).hexdigest() != sh["sha256"] or len(its) != sh["items"]: raise SystemExit("REFUSED: the view or its items are not as the plan says")
writer_fields = "" if share in ("D5", "D6") else (" For entries that keep a `would_change_it`, the writer's rival and counterevidence in the row's own words." if b"the writer's rival (row field" in vb else "") + \
                (" Under each reader's position, that reader's position evidence in full: its own notes, rivals and remarks." if b"(position evidence): " in vb else "")
PINS = [(VIEW, "READ whole, page by page, FIRST", "your share: the written fields and each entry's record"),
        (ITEMS, "READ whole", "the written fields of your share, in the order your deliverable keeps")] + common(grant, rng)


def build(dry):
    rows, uses = ["| File | sha256 |", "|---|---|"], ["", "How each pinned file is used:", ""]
    for rel, use, why in PINS:
        b = (SP / rel).read_bytes()
        if b"\r" in b: raise SystemExit("REFUSED: %s holds CR bytes" % rel)
        rows.append("| `SP\\%s` | `%s` |" % (rel.replace("/", "\\"), sha(b))); uses.append("- `SP\\%s`: %s; %s." % (rel.replace("/", "\\"), use, why))
    body = (HERE / TEMPLATE).read_text(encoding="utf-8")
    fill = {"{{SHARE}}": share, "{{ITEMS}}": str(len(its)), "{{ENTRIES}}": str(sh["entries"]), "{{FIRST}}": sh["first"], "{{LAST}}": sh["last"],
            "{{ATTEMPT}}": attempt, "{{EXECUTION}}": attempt + "#e%d" % EX, "{{EFFICIENCY}}": eff, "{{OUT}}": str(out), "{{SP}}": str(SP),
            "{{PINS}}": "\n".join(rows + uses), "{{VIEW}}": VIEW.replace("/", "\\"), "{{ITEMS_FILE}}": ITEMS.replace("/", "\\"),
            "{{LINES}}": str(vb.count(b"\n")), "{{WRITER_FIELDS}}": writer_fields}
    for k, v in fill.items():
        if k not in body: raise SystemExit("REFUSED: the template has no %s" % k)
        body = body.replace(k, v)
    if "{{" in body or body.count("LANE-MODEL: ") != 1: raise SystemExit("REFUSED: unfilled placeholders, or not one LANE-MODEL line")
    m2 = B.OTHER_BOOK.search(body)
    if m2: raise SystemExit("REFUSED: the brief names another book, %r (E-65)" % m2.group(0))
    data = body.encode("utf-8"); brief, mfile = REV / ("BRIEF_%s%s.md" % (lane, TAG)), REV / ("launch_message_%s%s.txt" % (lane, TAG))
    msg = MESSAGE.format(work=WORK, authority=authority, brief=str(brief), sha=sha(data), efficiency=eff, out=str(out))
    res = {"share": share, "lane": lane + TAG, "out": str(out), "brief_sha256": sha(data), "brief_lines": body.count("\n"), "pins": len(PINS), "message_sha256": sha(msg.encode("utf-8"))}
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
