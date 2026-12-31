"""The admissions list for Revelation, parts 1 to 10: every statement by a review run or judge that it did not read, open or re-measure something, in the run's own words, sorted, and set against what was measured."""
import collections, json, re
from pathlib import Path
R = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\review"); L = R / "landed"; cov = {(o["lane"], o["part"]): o for o in json.loads((R / "coverage/read_coverage_rev.v1.json").read_text(encoding="utf-8"))}
CL = [("after a context compaction", r"context compaction|re-read all \d+ reasons"), ("a binding rules file not read", r"ruling keys|writer brief, the role-token|strategy_plan_Rev\.json was not opened|did not read the writer brief"), ("quotations not collated again", r"not re-collated"),
      ("a script of the writer's that it could not see", r"script (?:itself )?(?:was|is|the rows|that)|writer's (?:fix-up )?script|\w+\.py(?:,[^.]*)? (?:is|are) not (?:pinned|among)|scripts the rows name|could not read how|did not see the script|m_w8\.py|gen_w4_rows|measure\.py"),
      ("the check suite's flags taken as counts", r"flag"), ("the campaign ledger's ranges not opened", r"ledger ranges|[Ll]edger ranges"), ("a reviewer's measurement or remark not re-measured", r"not re-?measured?|did not re-?measure|was not measured here|did not recompute|did not test|not re-read"), ("another file or tool not opened or run", r"not (?:read|opened|run|pinned)|unseen|only at their first|gloss column only")]
out = []; quiet = []
for f in sorted(L.glob("*.json")):
    m = re.match(r"(?:lens|ruling)_(L1F|L1|L2O|L2|PB2|PB)_(W\d+)\.json$", f.name)
    if not m: continue
    d = json.loads(f.read_text(encoding="utf-8")); k = 0
    for i, u in enumerate(d.get("unresolved_uncertainty") or []):
        s = u if isinstance(u, str) else str(u.get("what") or json.dumps(u, ensure_ascii=False)); c = next((n for n, p in CL if re.search(p, s)), None)
        if c and re.search(r"\bnot\b|unseen|\bonly\b|counts|un(?:swept|read)|could", s): out.append({"run": "%s %s" % m.groups(), "kind": c, "words": s, "field": "unresolved_uncertainty[%d]" % i}); k += 1
    o = cov[(m[1], m[2])]; gaps = [g for g, bad in (("rows %.1f%% shown" % (100 * o["rows"]), o["rows"] < .99), ("step notes not all shown (%s)" % ", ".join("%s %.0f%%" % (x[7:], 100 * v) for x, v in o.items() if x.startswith("checks_") and v < .99), any(x.startswith("checks_") and v < .99 for x, v in o.items()))) if bad]
    if gaps: quiet.append({"run": "%s %s" % m.groups(), "measured": gaps, "said_so": any(re.search(r"step notes|rows_checked|not (?:read|printed|shown|open)\w* (?:the )?(?:rows|passages)|rows? .{0,30}not (?:read|printed) whole", x["words"]) for x in out if x["run"] == "%s %s" % m.groups())})
n = collections.Counter(x["kind"] for x in out); Path("admissions.v1.json").write_text(json.dumps({"made_by": "admissions_list.py", "searched": "every text of every field (admissions.py, 54 files, 169 matches read); listed here: the entries of unresolved_uncertainty", "counts": n, "admissions": out, "measured_gaps_and_whether_the_run_said_so": quiet}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
print(len(out), "admissions by", len({x["run"] for x in out}), "runs"); [print("  ", v, k) for k, v in n.most_common()]; print("measured gaps:"); [print("  ", q["run"], "|", "; ".join(q["measured"]), "| said so:", q["said_so"]) for q in quiet]
