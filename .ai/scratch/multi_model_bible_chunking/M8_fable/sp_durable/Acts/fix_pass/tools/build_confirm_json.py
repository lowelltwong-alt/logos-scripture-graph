"""Acts confirm records, after Heb's form (decision_trail/readers/C3/confirm_C3.json + review/confirm.json). Writes, create-only, into OUTDIR:
  readers/CR/confirm_<sitting>.json, one per sitting (CR1..CR4 e1; CR1_e2, CR3_e2): rows = one per item, each with decision_id, span (final rows), item, field,
    verdict_as_written, sentence and reason byte for byte from the landed verdicts.jsonl, and verdict ("right" for ACCEPT or TRUE, "fault" for FLAG); left_behind;
    source = the landed file's path and sha256. The readers checked changed fields with neighbours as context and were not asked about boundaries, so no row
    carries "edges" (edges_asked false).
  review/confirm.json: the joined record (joined_by), with every sitting record's path and sha256, and left_behind: the five flags, three fixed and accepted at e2
    (settled true), two routed to the end review by the coordinating session's ruling of 2026-12-22T07:08Z (settled false).
usage, from sp_durable: build_confirm_json.py ROWS_V2.jsonl ROWS_V3.jsonl OUTDIR"""
import hashlib, json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); v2p, v3p, out = sys.argv[1:4]; L = "Acts/fix_pass/confirm/landing/"
rd = lambda p: {r["decision_id"]: r for r in map(json.loads, Path(p).read_text(encoding="utf-8").splitlines()) if r}  # noqa: E731
v2, v3 = rd(v2p), rd(v3p); span = {k: r["span"] for k, r in v3.items()}
if {k: r["span"] for k, r in v2.items()} != span: raise SystemExit("REFUSED: v2 and v3 spans differ")
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
v3sha = sha(Path(v3p).read_bytes())
SITTINGS = [("CR1", "acts_confirm_CR1_a1#e1"), ("CR2", "acts_confirm_CR2_a1#e1"), ("CR3", "acts_confirm_CR3_a1#e1"), ("CR4", "acts_confirm_CR4_a1#e1"),
            ("CR1_e2", "acts_confirm_CR1_a1#e2"), ("CR3_e2", "acts_confirm_CR3_a1#e2")]
o = Path(out); (o / "readers" / "CR").mkdir(parents=True, exist_ok=False); (o / "review").mkdir()
srcs, flags, counts = [], {}, {}
for name, ex in SITTINGS:
    f = L + name + "/verdicts.jsonl"; b = Path(f).read_bytes(); vs = [json.loads(x) for x in b.decode("utf-8").splitlines() if x.strip()]
    rows = []
    for v in vs:
        if v["verdict"] not in ("ACCEPT", "TRUE", "FLAG"): raise SystemExit("REFUSED: verdict %r" % v["verdict"])
        rows.append({"decision_id": v["row"], "span": span[v["row"]], "item": v["item"], "field": v["field"], "verdict": "fault" if v["verdict"] == "FLAG" else "right",
                     "verdict_as_written": v["verdict"], "sentence": v["sentence"], "reason": v["reason"]})
        counts[v["verdict"]] = counts.get(v["verdict"], 0) + 1
        if v["verdict"] == "FLAG": flags[v["item"]] = (name, v)
    rec = {"schema": "m8_acts_confirm_sitting.v1", "book": "Acts", "lane": name, "execution_id": ex, "reviewer_model": "claude-sonnet-5-5", "rows_sha256": v3sha,
           "edges_asked": False, "rows": rows, "left_behind": [{"item": r["item"], "decision_id": r["decision_id"], "field": r["field"], "what": r["reason"]} for r in rows if r["verdict"] == "fault"],
           "source": {"file": "sp_durable/" + f, "sha256": sha(b)}}
    rb = (json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8"); rp = o / "readers" / "CR" / ("confirm_%s.json" % name)
    with open(rp, "xb") as fh: fh.write(rb)
    srcs.append({"lane": name, "execution_id": ex, "file": "Acts/decision_trail/readers/CR/confirm_%s.json" % name, "sha256": sha(rb), "items": len(rows)})
FIX = {"I006": "CR1_e2/I171", "I113": "CR3_e2/I172", "I127": "CR3_e2/I173"}; ROUTE = {"I069": "Acts-CONFIRM-I069", "I053": "Acts-CONFIRM-I053"}
if set(flags) != set(FIX) | set(ROUTE): raise SystemExit("REFUSED: flags are %r" % sorted(flags))
left = [{"item": i, "decision_id": v["row"], "field": v["field"], "found_by": n, "what": v["reason"], "settled": i in FIX,
         **({"settled_by": "orchestrator fix (OW-40 byte-error route), accepted at " + FIX[i]} if i in FIX else
            {"routed_to": "Acts/fable_end_review/routed_items.confirm.v1.jsonl " + ROUTE[i], "ruling": "coordinating session, 2026-12-22T07:08Z: left as it is; wording to the end review"})}
        for i, (n, v) in sorted(flags.items())]
joined = {"schema": "m8_acts_confirm_joined.v1", "book": "Acts", "reviewer_model": "claude-sonnet-5-5", "joined_by": "orchestrator (claude-opus-5-5), by script fix_pass/tools/build_confirm_json.py",
          "rows_sha256": v3sha, "checked_decision_ids": sorted({r for _, (n, v) in flags.items() for r in [v["row"]]} | {json.loads(x)["row"] for n, _ in SITTINGS for x in Path(L + n + "/verdicts.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()}),
          "pass_means": "The confirm lane checked every changed field of the fix round (and the orchestrator's three byte fixes) against RP, SBLGNT and WEB, with neighbours as context; it was not asked about boundaries.",
          "counts_as_written": counts, "edges_asked": False, "sources": srcs, "left_behind": left}
with open(o / "review" / "confirm.json", "xb") as fh: fh.write((json.dumps(joined, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print(json.dumps({"sittings": len(srcs), "items": sum(s["items"] for s in srcs), "counts": counts, "left_behind": [(x["item"], x["settled"]) for x in left],
                  "checked": len(joined["checked_decision_ids"])}))
