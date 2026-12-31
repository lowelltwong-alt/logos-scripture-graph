"""Build one story writer's brief and launch message (Acts dispute entries, shares SW1..SW5), adapted from fix_pass/tools/build_fix_launch.py on the
writer builder's own parts. Lives in Acts/decision_trail/story_packets; the brief and message are written there, create-only.
usage: build_story_launch.py --lane SW1..SW5 [--dry-run [--show DIR]]"""
import json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; WL = HERE.parents[1] / "writer_lanes"; sys.path.insert(0, str(WL)); sys.dont_write_bytecode = True
import build_writer_launch as B                                                                          # noqa: E402
from build_launch import MESSAGE, write_once, sha, common, _grant, M8, worker_block                       # noqa: E402
lane = sys.argv[sys.argv.index("--lane") + 1]; assert lane in ("SW1", "SW2", "SW3", "SW4", "SW5"), lane; k = lane[2]
SP = B.SP; attempt = "acts_story_%s_a1" % lane; out = Path(B.SCR) / ("lane_%s" % lane); REL = "Acts/decision_trail/story_packets/"
WORK = "writing plain-language entries (reason, open points, what would change it, a short account) for the book's decision record from facts already gathered from the records, with a deterministic self-check"
g = _grant("writer"); eff = worker_block(M8)
ids = json.loads((SP / (REL + "SHARE_%s_ids.json" % k)).read_text(encoding="utf-8"))
PINS = [(REL + "SHARE_%s_facts.md" % k, "READ whole, FIRST", "the record fields of this share's entries"), (REL + "SHARE_%s_ids.json" % k, "READ by the checker", "this share's decision ids"),
        (REL + "check_stories_acts.py", "RUN on your deliverable before you finish", "the self-check"), ("campaign/decision_index/STANDARD_DRAFT.v1.md", "READ lines 1-60 only, if needed", "the entry form")] + B.PINS_RUNNER


def build(dry):
    grant, rng, authority = g
    pins = PINS + common(grant, rng); rows, uses = ["| File | sha256 |", "|---|---|"], ["", "How each pinned file is used:", ""]
    for rel, use, why in pins:
        b = (SP / rel).read_bytes()
        if b"\r" in b: raise SystemExit("REFUSED: %s holds CR bytes" % rel)
        rows.append("| `SP\\%s` | `%s` |" % (rel.replace("/", "\\"), sha(b))); uses.append("- `SP\\%s`: %s; %s." % (rel.replace("/", "\\"), use, why))
    body = (HERE / "BRIEF_SW.template.md").read_text(encoding="utf-8")
    for key, v in {"{{SHARE}}": k, "{{COUNT}}": str(len(ids)), "{{LANE}}": lane, "{{ATTEMPT}}": attempt, "{{EXECUTION}}": attempt + "#e1", "{{EFFICIENCY}}": eff, "{{OUT}}": str(out),
                   "{{SP}}": str(SP), "{{BUDGET}}": "40", "{{PINS}}": "\n".join(rows + uses)}.items():
        if key not in body: raise SystemExit("REFUSED: the template has no %s" % key)
        body = body.replace(key, v)
    if "{{" in body or "<!--" in body: raise SystemExit("REFUSED: unfilled placeholders or a section marker left")
    m2 = B.OTHER_BOOK.search(body)
    if m2: raise SystemExit("REFUSED: the brief names another book, %r (E-65)" % m2.group(0))
    data = body.encode("utf-8"); brief, mfile = HERE / ("BRIEF_%s.md" % lane), HERE / ("launch_message_%s.txt" % lane)
    msg = MESSAGE.format(work=WORK, authority=authority, brief=str(brief), sha=sha(data), efficiency=eff, out=str(out))
    res = {"lane": lane, "out": str(out), "entries": len(ids), "brief_sha256": sha(data), "brief_lines": body.count("\n"), "pins": len(pins), "message_sha256": sha(msg.encode("utf-8"))}
    if dry:
        if "--show" in sys.argv:
            d = Path(sys.argv[sys.argv.index("--show") + 1]); (d / brief.name).write_bytes(data); (d / mfile.name).write_bytes(msg.encode("utf-8"))
        return res
    for t in (brief, mfile):
        v = B.run("campaign/_inflight_pin_guard.py", "--book", "Acts", "--target", REL + t.name)
        if v.get("verdict") != "CLEAR": raise SystemExit("REFUSED: pin guard %s" % json.dumps(v)[:300])
    write_once(brief, data); write_once(mfile, msg.encode("utf-8"))
    res["pin_check"] = B.run("campaign/_brief_pin_check.py", "--brief", str(brief)).get("verdict"); res["launch_check"] = B.run("campaign/_launch_message_check.py", "--book", "Acts", "--message", str(mfile)).get("verdict")
    return res


r = build("--dry-run" in sys.argv); print(json.dumps(r)); sys.exit(0 if "--dry-run" in sys.argv or (r["pin_check"], r["launch_check"]) == ("MATCH", "MATCH") else 1)
