# -*- coding: utf-8 -*-
# PB W8: compact digest of every lens finding (id, row, field, kind, first evidence, exact-correction diff) to work\digest.txt
import json

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W8"
out = []
n = 0
for L in ["L1", "L1F", "L2", "L2O"]:
    d = json.loads(open(SP + r"\Rev\review\landed\lens_%s_W8.json" % L, "rb").read().decode("utf-8"))
    for f in d["findings"]:
        n += 1
        ev = f.get("evidence") or []
        if isinstance(ev, str):
            ev = [ev]
        out.append("## %s | %s | %s | %s | %s | keys=%s" % (f.get("id"), f.get("row_id"), f.get("field"), f.get("kind"), f.get("tier"), ",".join(k for k in f.keys() if k not in ("id", "row_id", "field", "kind", "tier", "evidence", "exact_correction"))))
        for e in ev[:2]:
            out.append("   ev: " + str(e)[:230])
        if len(ev) > 2:
            out.append("   ev-last: " + str(ev[-1])[:230])
        ec = f.get("exact_correction")
        if not ec:
            out.append("   EC: none")
        else:
            o, nw = ec.get("old"), ec.get("new")
            if isinstance(o, list) and isinstance(nw, list):
                diffs = [(a, b) for a, b in zip(o, nw) if a != b]
                out.append("   EC[%s] list %d->%d: %s" % (ec.get("field"), len(o), len(nw), " || ".join("%s => %s" % (a[:150], b[:260]) for a, b in diffs)))
            else:
                out.append("   EC[%s] old: %s" % (ec.get("field"), str(o)[:200]))
                out.append("        new: %s" % str(nw)[:420])
txt = "\n".join(out) + "\n"
open(OUT + r"\work\digest.txt", "w", encoding="utf-8", newline="\n").write(txt)
rows = [json.loads(l) for l in open(OUT + r"\work\W8_rows.jsonl", "r", encoding="utf-8", newline="\n").read().split("\n") if l.strip()]
R = {r["decision_id"]: r for r in rows}
o2 = []
o2.append("W8-011 device_notes: " + R["W8-011"]["device_notes"])
o2.append("W8-011 boundary_rationale: " + R["W8-011"]["boundary_rationale"])
o2.append("W8-008 SRA: " + R["W8-008"]["strongest_rejected_alternative"])
o2.append("W8-012 device_notes: " + R["W8-012"]["device_notes"])
o2.append("row keys: " + ",".join(rows[0].keys()))
open(OUT + r"\work\rowtext.txt", "w", encoding="utf-8", newline="\n").write("\n".join(o2) + "\n")
print("findings", n, "digest chars", len(txt), "lines", len(out))
