"""A writer's own end-review question that no routed item carries (record finding K5-05, M8-Acts-085): its words are copied from the row by script.
usage (sp_durable): gen_routed_writer_question.py NNN[+PPP][,NNN...] OUT.jsonl   (PPP = the passage across the edge the question is about; it is listed too, R209 point 3)"""
import hashlib, json, re, sys
from pathlib import Path
RP = Path("Acts/fix_pass/applied/rows_after_fix_lanes.v3.jsonl"); raw = RP.read_bytes(); R = {r["decision_id"]: r for r in map(json.loads, raw.decode("utf-8").splitlines())}; out = []
for n in sys.argv[1].split(","):
    n, _, across = n.partition("+"); u = "M8-Acts-" + n; m = re.findall(r"Question for the end review: [^\[]+\[INFERRED\]", R[u]["device_notes"]); assert len(m) == 1, (u, m)
    v = R[u]["span"].split("-"); assert not any(u in json.loads(l)["decision_ids"] for f in Path("Acts/fable_end_review").glob("routed_items*.jsonl") for l in f.read_text(encoding="utf-8").splitlines())
    out.append({"id": "Acts-WRITER-" + n, "book": "Acts", "kind": "writer_end_review_question", "decision_ids": sorted([u] + (["M8-Acts-" + across] if across else [])), "verse": ".".join(v[0].split(".")[1:]).replace(".", ":"), "field": "device_notes", "what": "The writer's own question, word for word: " + m[0],
        "source": "sp_durable/%s sha256 %s %s device_notes" % (RP.as_posix(), hashlib.sha256(raw).hexdigest(), u), "why_added": "The entry said that a question about this passage was sent on to the end review, and no item carried it (record finding K5-05)." + (" The question bears on the edge between M8-Acts-%s and M8-Acts-%s, so it is listed under both (R209, point 3)." % tuple(sorted((n, across))) if across else "")})
with open(sys.argv[2], "x", encoding="utf-8", newline="\n") as fh:
    for o in out: fh.write(json.dumps(o, ensure_ascii=False) + "\n")
print(json.dumps(out, ensure_ascii=False)[:1500])
