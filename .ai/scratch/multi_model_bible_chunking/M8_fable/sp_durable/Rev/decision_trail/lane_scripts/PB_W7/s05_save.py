# PB W7: save one row's judged records (a fragment) to items.jsonl and move the cursor.
import json, os, sys

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W7\work"
ITEMS = os.path.join(WORK, "items.jsonl")
CURSOR = os.path.join(WORK, "cursor.json")
DISP = {"correction", "fixup_order", "dismissed", "for_fable_end_review"}


def main():
    name = sys.argv[1]
    frag = json.load(open(os.path.join(WORK, name), encoding="utf-8"))
    rid = frag["row_id"]
    want = {}
    for ln in ["L1", "L1F", "L2", "L2O"]:
        d = json.load(open(os.path.join(SP, r"Rev\review\landed\lens_%s_W7.json" % ln), encoding="utf-8"))
        for f in d["findings"]:
            if f["row_id"] == rid:
                want[f["id"]] = ln
    got = {}
    keys = {c["key"] for c in frag.get("corrections", [])}
    problems = []
    for r in frag["rulings"]:
        fid = r["finding_id"]
        if fid in got:
            problems.append("duplicate ruling " + fid)
        got[fid] = r
        if not fid.startswith("PB-") and want.get(fid) != r["lane"]:
            problems.append("lane/row mismatch " + fid)
        if r["disposition"] not in DISP:
            problems.append("bad disposition " + fid)
        if r["disposition"] == "correction" and r.get("ref") not in keys:
            problems.append("correction ref missing " + fid)
        if r["disposition"] == "for_fable_end_review" and not (r.get("what") and r.get("why")):
            problems.append("end-review what/why missing " + fid)
        if len(r.get("reason", "")) < 120:
            problems.append("thin reason " + fid)
    for fid in want:
        if fid not in got:
            problems.append("NOT RULED " + fid)
    for c in frag.get("corrections", []):
        for fid in c["from_findings"]:
            if fid not in got:
                problems.append("correction names unruled finding " + fid)
    if problems:
        print("REFUSED:", "; ".join(problems))
        sys.exit(2)
    saved_ids = set()
    lines = []
    if os.path.exists(ITEMS):
        for l in open(ITEMS, encoding="utf-8").read().split("\n"):
            if l.strip():
                x = json.loads(l)
                if x.get("row_fragment") == name:
                    continue  # a re-save replaces this fragment's lines
                lines.append(l)
                if x.get("kind") == "ruling":
                    saved_ids.add(x["record"]["finding_id"])
    for kind in ["rulings", "corrections", "layer_rulings", "end_review", "verification", "unresolved_uncertainty", "seam_decisions"]:
        v = frag.get(kind, [])
        if isinstance(v, dict):
            v = [{"key": k, "value": x} for k, x in v.items()]
        for rec in v:
            lines.append(json.dumps({"kind": kind[:-1] if kind.endswith("s") else kind, "row_fragment": name, "record": rec}, ensure_ascii=False))
            if kind == "rulings":
                saved_ids.add(rec["finding_id"])
    with open(ITEMS, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    with open(CURSOR, "w", encoding="utf-8", newline="\n") as f:
        json.dump({"next": frag["next"], "saved": len(saved_ids)}, f)
    print("saved", name, "rulings", len(frag["rulings"]), "corrections", len(frag.get("corrections", [])),
          "total rulings saved", len(saved_ids), "next", frag["next"])


if __name__ == "__main__":
    main()
