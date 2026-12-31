"""v4: adds the role of the reader of the later answers (R279). v3 (mk_v3.py): a reader asked once more has its first report's model and its later answer's model measured apart (R243 point 4). v2 (mk_gen_worker_runs_v2.py): adds the role of the confirm lane FC. Every worker run of Matthew, from the three receipt files: role, model, the saved instructions and launch message with their digests (trail standard T8), the model each run's own record names, and what a reader was shown.
Refused if a brief or a launch message is not, byte for byte, the one the launch row recorded, if a run has not landed (unless --skip-running), or if a run's record names another model than it was ordered on.
The orchestrating session is not a worker run and is not listed. usage: gen_worker_runs.py SP RECORDS MESSAGES_DIR OUT.jsonl [--skip-running]   (MESSAGES_DIR: where launch messages stand that were launched from outside the project)"""
import collections, hashlib, json, re, sys
from pathlib import Path
SP, REC, MSG, OUT = map(Path, sys.argv[1:5]); B = SP / "Matt"; T = B / "decision_trail"; sha = lambda b: hashlib.sha256(b).hexdigest(); out = []  # noqa: E731
ROLE = [(r"_writer_W\d", "writer"), (r"_reader_S", "blind reader (Sonnet), one sitting"), (r"_reader_F", "blind reader (Fable), one sitting"), (r"_judge_", "judge (Fable) on the places where the two blind readers disagreed"), (r"_confirm_C\d", "confirm reader (Sonnet), one sitting"), (r"_trail_T\d", "story writer"), (r"_trailread_", "reader of the decision record"), (r"_find_", "find test"), (r"_later_answers_", "reader of the later answers: does the changed break answer the question asked (R279)"), (r"_fixconf_", "confirm reader (Sonnet) of the changed parts of the record, one sitting"),
        (r"_fix_a", "fixer"), (r"device_inventory", "inventory of devices"), (r"toolport|toolkit_t4|writer_tooling|lexical_", "tools"), (r"_strategy_a", "strategy author"), (r"strategy_check", "strategy checker"), (r"toolkit_review", "tool reviewer")]
SH = json.loads((T / "readers/reading_shares.v1.json").read_text(encoding="utf-8")); PV = json.loads((T / "readers/RS/partial_read_verdicts.v1.json").read_text(encoding="utf-8"))["rows"]


LATER = {o["run"]: (p, o) for p in sorted((T / "readers").glob("K*/later_answer_K*.json")) for o in [json.loads(p.read_text(encoding="utf-8"))]}


def models(aid, before=None, after=None):
    c = collections.Counter(); p = REC / ("agent-%s.jsonl" % aid)
    if not p.exists(): return None
    for l in p.open(encoding="utf-8"):
        if '"assistant"' not in l: continue
        try: x = json.loads(l); g = x.get("message") or {}
        except ValueError: continue
        if g.get("role") == "assistant" and g.get("model") and g["model"] != "<synthetic>" and (not before or x["timestamp"][:19] < before[:19]) and (not after or x["timestamp"][:19] >= after[:19]): c[g["model"]] += 1
    return ", ".join(sorted(c)) or None


for f in ("phase0", "writer", "review"):
    R = [json.loads(l) for l in (B / ("matt_%s_attempt_receipts.jsonl" % f)).read_text(encoding="utf-8").split("\n") if l.strip()]
    for r in (x for x in R if x["record_kind"] == "launch"):
        e = r["execution_id"]; die = lambda m: sys.exit("gen_worker_runs: REFUSED: %s: %s" % (e, m)); land = [x for x in R if x["record_kind"] == "completion" and x["amends_execution_id"] == e]  # noqa: E731
        if not land:
            if "--skip-running" in sys.argv: continue
            die("it has not landed")
        role = [n for p, n in ROLE if re.search(p, e)]; brief = r["brief"].replace("\\", "/").split("sp_durable/")[-1]; m = Path(r["launch_message"]); m = m if "sp_durable" in str(m) else MSG / m.name; bb, mb = (SP / brief).read_bytes(), m.read_bytes()
        if len(role) != 1: die("role %s" % role)
        if sha(bb) != r["brief_sha256"]: die("the brief is not the one launched")
        if sha(mb) != r["launch_message_sha256"]: die("the launch message is not the one sent")
        rel = "Matt/decision_trail/launch_messages/" + m.name if "sp_durable" not in str(m) else m.resolve().relative_to(SP.resolve()).as_posix(); la = LATER.get(e); md = models(r["agent_id"], before=la and la[1]["asked_at"])
        if md and md != r["model"]: die("ordered on %s, its record names %s" % (r["model"], md))
        o = {"run": e, "role": role[0], "model_ordered": r["model"], "model_measured": md, "model_note": "read from the run's own record" if md else "as launched; its record was not found", "instructions": {"path": "sp_durable/" + brief, "sha256": sha(bb)}, "launch_message": {"path": "sp_durable/" + rel, "sha256": sha(mb)}, "agent_id": r["agent_id"], "launched_at": r.get("launched_at") or r.get("recorded_at"), "outcome": re.split(r"[ :;]", str(land[-1].get("outcome")))[0], "landings": len(land)}
        if la: o["later_answer"] = {"path": "sp_durable/" + la[0].relative_to(SP).as_posix(), "sha256": sha(la[0].read_bytes()), "asked_at": la[1]["asked_at"], "answered_at": la[1]["answered_at"], "model_measured": models(r["agent_id"], after=la[1]["asked_at"])}
        q = re.search(r"_reader_([SF]\d)_", e)
        if q: s = SH[q[1]]; o["least_share_shown"] = min([s["rows_share_shown"]] + [x["share_shown"] for x in s["texts"].values()]); n = [x["decision_id"] for x in PV if x["sitting"] == q[1]]
        if q and n: o["partial_read_note"] = "It judged %d of its rows first after seeing only a part of them (least share %.3f), read the rest and judged them again; only the later verdict counts. Both stand in decision_trail/readers/RS/partial_read_verdicts.v1.json." % (len(n), min(x["share_of_the_row_shown_at_first_verdict"] for x in PV if x["sitting"] == q[1]))
        c = re.search(r"_confirm_(C\d)_", e); d = B / "review/r1/confirm" / c[1] / "reading_shares.v1.json" if c else None
        if d and d.exists(): o["least_share_shown"] = json.loads(d.read_text(encoding="utf-8"))["least_share_shown"]
        if role[0] == "story writer":  # the decisions and passages it wrote, from the facts packet its instructions name
            m = re.search(r"story_packets[\\/](packet_\d+)[\\/](T\d_ids\.json)", bb.decode("utf-8")); F = json.loads((T / "story_packets" / m[1] / m[2]).read_text(encoding="utf-8"))
            o["decisions"] = {"packet": "sp_durable/Matt/decision_trail/story_packets/%s/%s" % (m[1], m[2]), "count": len(F), "passages": ["%s %s" % (k, v["span"].replace("Matt.", "")) for k, v in F.items()]}
        out.append(o)
t = "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in out)
if re.search(r"AppData|scratchpad", t): sys.exit("REFUSED: a path into a temporary folder")
with open(OUT, "xb") as fh: fh.write(t.encode("utf-8"))
if set(LATER) - {o["run"] for o in out if o.get("later_answer")}: sys.exit("REFUSED: a later answer whose run is not on the list")
print(len(out), "runs;", collections.Counter(x["model_ordered"] for x in out), "record found for", sum(bool(x["model_measured"]) for x in out))
