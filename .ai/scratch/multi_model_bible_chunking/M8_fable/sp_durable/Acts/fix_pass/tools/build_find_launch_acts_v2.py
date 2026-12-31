"""Build the brief and launch message of Acts' find test (T10; one fresh Sonnet lane), from Luke/review/build_find_launch.py, with Acts' launch conventions
(build_confirm_launch_d.py: pin guard, create-only, brief pin check, campaign launch check). The finder gets the index and its lookup script, nothing else.
The find test runs LAST, on the index in force after the grading pass and the index rebuild. Pins checked: show_decision.py and GLOSSARY.v1.md at the
digests the coordinating session fixed (a674147c4dfd, 541eb44f72cd); a different digest refuses.
usage: build_find_launch_acts.py --lane FT1 --index REL --rows REL --disputes REL [--dry-run [--show DIR]]   (REL from sp_durable)"""
import argparse, json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; REV = HERE.parents[1] / "review"; WL = HERE.parents[1] / "writer_lanes"; sys.path.insert(0, str(WL)); sys.dont_write_bytecode = True
import build_writer_launch as B                                                                          # noqa: E402
from build_launch import MESSAGE, write_once, sha, M8, worker_block                                      # noqa: E402
import _launch_message_check as lmc                                                                      # noqa: E402
ap = argparse.ArgumentParser(); [ap.add_argument("--" + f, required=True) for f in ("lane", "index", "rows", "disputes")]; ap.add_argument("--dry-run", action="store_true"); ap.add_argument("--show"); a = ap.parse_args()
SP = B.SP; MODEL = lmc.SONNET; out = Path(B.SCR) / ("lane_FIND_" + a.lane); FIXED = {"campaign/decision_index/show_decision.py": "a674147c4dfd", "campaign/decision_index/GLOSSARY.v1.md": "541eb44f72cd"}
rows = (SP / a.rows).read_bytes(); n = sum(1 for l in rows.split(b"\n") if l.strip()); ix = [json.loads(l) for l in (SP / a.index).read_bytes().decode("utf-8").split("\n") if l.strip()]
if len(ix) != n: raise SystemExit("REFUSED: the index holds %d passages and the rows %d" % (len(ix), n))
for f, h in FIXED.items():
    if not sha((SP / f).read_bytes()).startswith(h): raise SystemExit("REFUSED: %s is not at the fixed digest %s" % (f, h))
P = [("campaign/decision_index/show_decision.py", "RUN in place, with `--index` as shown above; do not open it as text"), (a.index, "the index, read through that script; do not print it whole. A script of your own may search it to check your quotes"),
     ("campaign/decision_index/GLOSSARY.v1.md", "READ as needed: the glossary of project words that the lookup script's output points to; opening it isn't a step"), ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", "READ whole: the continuation contract the efficiency block names")]
for f, _ in P:
    if b"\r" in (SP / f).read_bytes(): raise SystemExit("REFUSED: %s holds CR bytes" % f)
win = lambda f: "SP\\" + f.replace("/", "\\"); t = (HERE / "BRIEF_FIND_ACTS.template.md").read_text(encoding="utf-8")  # noqa: E731
for k, v in {"LANE": a.lane, "EXECUTION": "acts_find_%s_a1#e1" % a.lane, "MODEL": MODEL, "N_ROWS": str(n), "OUT": str(out), "SP": str(SP), "INDEX": win(a.index), "ROWS_SHA": sha(rows), "DISPUTES_SHA": sha((SP / a.disputes).read_bytes()),
             "PINS": "\n".join("| `%s` | `%s` |" % (win(f), sha((SP / f).read_bytes())) for f, _ in P), "USES": "\n".join("- `%s`: %s." % (win(f), u) for f, u in P)}.items(): t = t.replace("{{%s}}" % k, v)
if "{{" in t or t.count("LANE-MODEL: ") != 1: raise SystemExit("REFUSED: an unfilled placeholder, or not one LANE-MODEL line")
m2 = B.OTHER_BOOK.search(t)
if m2: raise SystemExit("REFUSED: the brief names another book, %r (E-65)" % m2.group(0))
eff = worker_block(M8); tag = "FIND_" + a.lane; brief, mfile = REV / ("BRIEF_%s.md" % tag), REV / ("launch_message_%s.txt" % tag); data = t.encode("utf-8")
msg = MESSAGE.format(authority=lmc.authority_paragraph("Acts", M8, role="reader", model=MODEL), brief=str(brief), sha=sha(data), work="finding out, from a saved index alone, why one candidate reading unit of the book was divided as it was", efficiency=eff, out=str(out))
res = {"lane": a.lane, "rows": n, "index_sha256": sha((SP / a.index).read_bytes()), "brief_sha256": sha(data), "message_sha256": sha(msg.encode("utf-8")), "out": str(out)}
if a.dry_run:
    if a.show: (Path(a.show) / brief.name).write_bytes(data); (Path(a.show) / mfile.name).write_bytes(msg.encode("utf-8"))
    print(json.dumps(res)); sys.exit(0)
for x in (brief, mfile):
    v = B.run("campaign/_inflight_pin_guard.py", "--book", "Acts", "--target", "Acts/review/" + x.name)
    if v.get("verdict") != "CLEAR": raise SystemExit("REFUSED: pin guard %s" % json.dumps(v)[:300])
write_once(brief, data); write_once(mfile, msg.encode("utf-8"))
res["pin_check"] = B.run("campaign/_brief_pin_check.py", "--brief", str(brief)).get("verdict")
res["launch_check"] = B.run("campaign/_launch_message_check.py", "--book", "Acts", "--message", str(mfile), "--lane-model", MODEL).get("verdict")
print(json.dumps(res)); sys.exit(0 if (res["pin_check"], res["launch_check"]) == ("MATCH", "MATCH") else 1)
