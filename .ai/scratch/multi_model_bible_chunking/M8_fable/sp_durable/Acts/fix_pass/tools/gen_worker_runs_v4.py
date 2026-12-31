"""Step d (T8), version 2: write Acts/decision_trail/worker_runs.v<n>.jsonl from Acts' three attempt-receipt files, one row per launch (#e2 executions
included), by script only. Every digest is copied from the receipt and asserted against the bytes of the saved file it points to:
- a launch message the receipt recorded in scratch points to its saved copy in Acts/phase0_records/<run>/ (same digest);
- SW4 execution 1's brief and message, replaced after launch, point to the .pre_<digest> copies holding the launched bytes.
model_measured counts the model named in the worker's own reply records (assistant messages, once per message id) of its run record under
AGENTDIR: a figure-only read, never the text. Create-only.
Version 2 adds the roles of the record readers and of the find test; version 3 those of the prose readers and of the outside wording check; version 4 those of the notes reader and of confirm reader CR5. Nothing else
differs from gen_worker_runs.py.
usage (from sp_durable): gen_worker_runs.py M8 AGENTDIR OUT.jsonl MEASURED_UTC RECEIPTS.jsonl ..."""
import collections, hashlib, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
m8, ad, op, when, files = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5:]
ROLE = [(r"READER_S(\d)", "blind reader, Sonnet lane, part %s of Acts' rows (lean process step 4; OW-19 two blind lanes)"),
        (r"READER_F(\d)", "blind reader, Fable lane, part %s of Acts' rows (lean process step 4; OW-19 two blind lanes)"),
        (r"RULING$", "judge of the one contested seam (the ruling before the rows)"),
        (r"NOTES_(N\d+)(_e\d+)?$", "reader of the closing notes %s: checks the draft against the records it was given; grades nothing"),
        (r"(CR5)$", "confirm reader %s: checks every statement and both edges of the two unchanged neighbours 035 and 083"),
        (r"CR(\d)(_e2)?$", "confirm reader of the fix round's changes, share %s (lean process step 5)"),
        (r"CD([1-4])(_e2)?$", "confirm reader of the disputes record, share D%s (the coordinating session's ruling, 2026-12-22)"),
        (r"CD5$", "confirm reader of the disputes record: the one follow-up sitting on the flagged and listed fields (ruling of 2026-12-22)"),
        (r"CD6$", "confirm reader of the disputes record: the fields changed after the follow-up (ruling of 2026-12-22)"),
        (r"RECORD_(K\d+)(_e\d+)?$", "reader of the decision record, share %s: grades the reasons, then checks the entries and stories against the records"),
        (r"RECORD_(P\d+)(_e\d+)?$", "pilot reader of the decision record, share %s: grades the reasons, then checks the entries and stories against the records"),
        (r"PROSE_(V\d+)(_e\d+)?$", "prose reader of the decision record, share %s: reads the finished sentences after the corrections; grades nothing"),
        (r"EDIT_(E\d+)(_e\d+)?$", "outside wording check %s: reads only the texts changed after the prose readers; grades nothing"),
        (r"FIND_(FT?\d+)(_e\d+)?$", "find test %s: finds one of the hardest decisions with the index and its lookup script alone")]


def rel(p):
    s = str(p).replace("\\", "/"); i = s.find("/M8_fable/")
    return s[i + len("/M8_fable/"):] if i >= 0 else s


def saved(run, kind, recorded, digest):
    """The project path holding the launched bytes."""
    cands = []
    if "AppData" in str(recorded):
        cands.append(m8 / "sp_durable" / "Acts" / "phase0_records" / run.replace("#", "_") / Path(str(recorded).replace("\\", "/")).name)
    else:
        q = m8 / rel(recorded) if not rel(recorded).startswith("sp_durable") else m8 / rel(recorded)
        cands += [q, q.with_name(q.name + ".pre_" + digest[:12])]
    for c in cands:
        if c.is_file() and hashlib.sha256(c.read_bytes()).hexdigest() == digest: return c.relative_to(m8).as_posix()
    raise SystemExit("REFUSED: no saved file holds %s %s of %s at %s" % (kind, digest[:12], run, cands))


def measured(agent_id):
    p = ad / ("agent-%s.jsonl" % agent_id); seen, c = set(), collections.Counter()
    for ln in open(p, encoding="utf-8"):
        if not ln.strip(): continue               # a blank line in a run record; any other unreadable line still stops the script
        o = json.loads(ln); m = o.get("message") or {}
        if o.get("type") == "assistant" and m.get("model") and m.get("id") not in seen: seen.add(m.get("id")); c[m["model"]] += 1
    return c


out = []
for f in files:
    rows = [json.loads(l) for l in open(f, encoding="utf-8") if l.strip()]
    comp = {r["amends_execution_id"]: r for r in rows if r.get("record_kind") == "completion"}
    for r in rows:
        if r.get("record_kind") != "launch": continue
        run = r["execution_id"]; role = r.get("role")
        if not role:
            for pat, txt in ROLE:
                m = re.match(pat, r["lane"])
                if m: role = txt % m.group(1) if "%s" in txt else txt; break
        assert role, ("no role", run)
        c = measured(r["agent_id"]); n = sum(c.values())
        o = {"run": run, "role": role, "lane": r["lane"], "agent_id": r["agent_id"], "launched_at": r["launched_at"],
             "result": (comp.get(run, {}).get("outcome") or "NOT LANDED").split(" - ")[0],
             "model_ordered": r["model"], "model_measured": sorted(c),
             "model_evidence": "MEASURED %s: the model named in the worker's own reply records, %s of %d (fix_pass/tools/gen_worker_runs_v4.py, figure-only)" % (when, ", ".join("%s %d" % kv for kv in sorted(c.items())), n),
             "instructions": {"path": saved(run, "brief", r["brief"], r["brief_sha256"]), "sha256": r["brief_sha256"]},
             "launch_message": {"path": saved(run, "launch_message", r["launch_message"], r["launch_message_sha256"]), "sha256": r["launch_message_sha256"]},
             "receipt": "sp_durable/" + f.replace("\\", "/")}
        out.append(o)
with open(op, "x", encoding="utf-8", newline="\n") as fh: fh.write("".join(json.dumps(o, ensure_ascii=False) + "\n" for o in out))
odd = [(o["run"], o["model_ordered"], o["model_measured"]) for o in out if o["model_measured"] != [o["model_ordered"]]]
print(json.dumps({"runs": len(out), "measured_differs_from_ordered": odd, "pre_copies": [o["run"] for o in out if ".pre_" in o["instructions"]["path"] + o["launch_message"]["path"]],
                  "phase0_copies": sum(1 for o in out if "phase0_records" in o["launch_message"]["path"])}))
