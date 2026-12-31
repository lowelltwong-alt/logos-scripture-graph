# PB W7: structure of the rows and of the four lens deliverables (summary only).
import json, os, collections

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W7\work"
out = []


def P(*a):
    out.append(" ".join(str(x) for x in a))


def shape(v, depth=0):
    if isinstance(v, dict):
        return "{" + ",".join(v.keys()) + "}"
    if isinstance(v, list):
        return "list[%d]" % len(v) + ((" of " + shape(v[0])) if v else "")
    if isinstance(v, str):
        return "str[%d]" % len(v)
    return repr(v)


rows = [json.loads(l) for l in open(os.path.join(WORK, "W7_rows.jsonl"), encoding="utf-8").read().split("\n") if l.strip()]
P("ROWS")
for r in rows:
    P(r["decision_id"], r["writer_decision_id"], r["span"], r["unit_type"], r["confidence"], r["parent_collection"],
      "rat", len(r["boundary_rationale"]), "sra", len(r["strongest_rejected_alternative"]), "dev", len(r["device_notes"]),
      "refs", len(r["boundary_evidence_refs"]), "sig", shape(r["observed_substrate_signals"]), "lang", shape(r["language"]),
      "lit", r["literature_type_guess"][:60])
P("row0 observed_substrate_signals:", json.dumps(rows[0]["observed_substrate_signals"], ensure_ascii=False)[:600])
P("row0 language:", json.dumps(rows[0]["language"], ensure_ascii=False)[:1500])
P("row0 refs:", json.dumps(rows[0]["boundary_evidence_refs"], ensure_ascii=False)[:600])

for lane in ["L1", "L1F", "L2", "L2O"]:
    d = json.load(open(os.path.join(SP, r"Rev\review\landed\lens_%s_W7.json" % lane), encoding="utf-8"))
    P("")
    P("LENS", lane)
    for k, v in d.items():
        P("  ", k, ":", shape(v) if not isinstance(v, (str, int, float, bool)) or (isinstance(v, str) and len(v) > 200) else repr(v))
    f = d.get("findings", [])
    ks = collections.Counter()
    for x in f:
        ks.update(x.keys())
    P("  finding keys:", dict(ks))
    for fld in ["severity", "kind", "category", "type", "class", "field", "verdict", "remedy", "row_id", "tier"]:
        c = collections.Counter(str(x.get(fld))[:40] for x in f if fld in x)
        if c:
            P("  by", fld, ":", dict(c))
    P("  finding text sizes:", [len(json.dumps(x, ensure_ascii=False)) for x in f])
    for k, v in d.items():
        if isinstance(v, list) and v and isinstance(v[0], dict) and k != "findings":
            ks = collections.Counter()
            for x in v:
                ks.update(x.keys())
            P("  list", k, "keys:", dict(ks))
            for fld in ["verdict", "status", "result", "rule", "row_id", "tier"]:
                c = collections.Counter(str(x.get(fld))[:40] for x in v if fld in x)
                if c:
                    P("    by", fld, ":", dict(c))
            P("    total chars:", len(json.dumps(v, ensure_ascii=False)))

open(os.path.join(WORK, "struct.txt"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("wrote struct.txt lines", len(out), "chars", sum(len(x) for x in out))
