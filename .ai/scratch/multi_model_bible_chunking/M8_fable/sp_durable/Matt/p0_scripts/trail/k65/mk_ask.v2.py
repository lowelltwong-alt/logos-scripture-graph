"""The one question to a record reader about its own thin grades (rulings R210 and R214: each of the other thin-grade readers is asked once more, all its decisions in one message):
the standard's neutral question word for word (check_minimum_trail.ASKED_AGAIN), with each entry as it now stands, as the lean viewer v5 prints it. One GRADE and REASON for each
decision. Writes ask_<READER>.txt and ask_<READER>.facts.json (what the later-answer record needs). Generalized from mk_ask_k65.py. Says "has been corrected since" only of an entry that
differs from the one in the record the reader read; stops if a decision isn't graded thin by this reader, or if one of its thin decisions is left out.
usage (from SP/..): mk_ask.py OUTDIR READER READ_DISPUTES NNN [NNN ...]   (create-only)"""
import hashlib, json, subprocess, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.path.insert(0, "sp_durable/campaign/decision_index")
import check_minimum_trail as C  # noqa: E402
O, R, read = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]); U = ["M8-Matt-" + x for x in sys.argv[4:]]; M = Path("sp_durable/Matt"); assert U and len(set(U)) == len(U)
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
rows = {json.loads(l)["decision_id"]: json.loads(l) for l in (M / "review/r1/rows_fixed.b8.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()}
ents = lambda p: {x["decision_id"]: x for x in json.loads(Path(p).read_text(encoding="utf-8"))["entries"] if x.get("decision_id")}  # noqa: E731
now, was = ents(M / "disputes.json"), ents(read); rp = M / ("decision_trail/readers/%s/record_check_%s.json" % (R, R)); first = json.loads(rp.read_text(encoding="utf-8"))
assert first["disputes_sha256"].split()[0] == sha(read), ("not the record this reader read", first["disputes_sha256"][:12])
G = {x["decision_id"]: x for x in first["decisions"]}; thin = [d for d, x in G.items() if x["grade"] == "thin"]; assert sorted(thin) == sorted(U), ("thin grades of this reader", thin)
v3 = lambda s: s.replace("Matt.", "").replace(".", ":")  # noqa: E731
B = []; A = []
for u in U:
    v = subprocess.run([sys.executable, "-B", str(M / "p0_scripts/trail/rc_view.v5.py"), "entry", u[-3:]], capture_output=True, text=True, encoding="utf-8"); assert not v.returncode and v.stdout.strip()
    ch = C.entry_digest(now[u]) != C.entry_digest(was[u]); B.append((u, v3(rows[u]["span"]), ch, v.stdout.rstrip("\n")))
    A.append({"decision_id": u, "span": rows[u]["span"], "entry_sha256": C.entry_digest(now[u])})
names = ", ".join("%s (%s)" % b[:2] for b in B); one = len(B) == 1; chg = [b[0] for b in B if b[2]]
note = ("The %s been corrected since." % ("entry has" if one else "entries have")) if len(chg) == len(B) else ("Some of these entries have been corrected since: %s." % ", ".join(chg)) if chg else "The %s not changed since." % ("entry has" if one else "entries have")
msg = ("Matthew record check: one question about %s you gave earlier. Do not open or run anything; answer in this one reply.\n\n"
       "In your record check you graded the reason of %s %s thin. %s Here %s now %s, exactly as the lean viewer prints %s (`rc_view.v5.py entry`):\n\n%s\n\n%s\n\nReply in exactly this form%s, and give no mark on the entry or the story:\n%s") % (
       "a grade" if one else "%d grades" % len(B), "decision" if one else "decisions", names, note, "it is as it" if one else "they are as they", "stands" if one else "stand", "it" if one else "them",
       "\n\n".join(b[3] if one else "===== %s (%s) =====\n%s" % (b[0], b[1], b[3]) for b in B), C.ASKED_AGAIN + ("" if one else " Answer for each decision on its own."),
       "" if one else ", once for each decision", "GRADE: real, thin or false\nREASON: your reason, in one paragraph\n" if one else "\n".join("DECISION: %s\nGRADE: real, thin or false\nREASON: your reason, in one paragraph\n" % b[0] for b in B))
f = O / ("ask_%s.txt" % R); f.open("x", encoding="utf-8", newline="\n").write(msg)
facts = {"run": first.get("run") or "matt_trailread_%s_a1#e1" % R, "first_report": "Matt/decision_trail/readers/%s/%s" % (R, rp.name), "first_report_sha256": sha(rp), "question": C.ASKED_AGAIN, "asked_about": A,
         "first": [{"decision_id": u, "grade": G[u]["grade"], "why": G[u]["grade_why"], "entry_changed_since": u in chg} for u in U], "message": {"path": f.name, "sha256": sha(f), "chars": len(msg)}, "disputes_sha256": sha(M / "disputes.json")}
(O / ("ask_%s.facts.json" % R)).open("x", encoding="utf-8", newline="\n").write(json.dumps(facts, ensure_ascii=False, indent=1) + "\n"); print(R, "decisions", len(U), "changed", len(chg), "chars", len(msg), "msg", facts["message"]["sha256"][:12])
