"""Reading packets for the two blind full-read readers; both get the same bytes. For each writer part n:
  Pnn_text.md  the part's verses in RP, SBLGNT and the WEB, two verses of context before and three after, and NOTHING of
               the rows: the reader marks seams here first.
  Pnn_rows.md  the part's rows, in order, every prose field whole. A row that ends on an open WEB sentence says so, flagged or not.
Deterministic; create-only; LF only; writes only OUTDIR/P*.md and OUTDIR/packets.json.
usage: mk_reader_packets.py SP ROWS.jsonl OUTDIR LEANDIR"""
import hashlib, json, sys
from pathlib import Path
sys.dont_write_bytecode = True
sp, rowsf, out, lean = (Path(x) for x in sys.argv[1:5]); bk = sp / "Matt"
sys.path[:0] = [str(bk / "tools"), str(lean)]
import matt_lib  # noqa: E402
import lean_quality_check as lqc  # noqa: E402
raw = rowsf.read_bytes(); rows = [json.loads(x) for x in raw.decode("utf-8").split("\n") if x.strip()]
W = matt_lib.load_witnesses(); web = sorted(W["web"]); ix = {v: i for i, v in enumerate(web)}
plan = json.loads((bk / "strategy_plan_Matt.json").read_text(encoding="utf-8"))
cv = lambda r: tuple(int(x) for x in r.replace(":", ".").split(".")[-2:])  # noqa: E731
span = lambda r: [cv(x) for x in r["span"].split("-")]  # noqa: E731
short = lambda r: "%d:%d-%d:%d" % (*span(r)[0], *span(r)[1])  # noqa: E731
# the checker drops a row that says it is a continuation; the readers must still see it (Matt 5:1-2), so the flag and the prose are taken away first
ends = {o["span"] for o in lqc.check_rows("Matt", [dict({k: v for k, v in r.items() if k != "continuation"}, boundary_rationale="", device_notes="") for r in rows])["open_ends"]}
PROSE = [("boundary_rationale", "Why these edges"), ("boundary_evidence_refs", "Evidence"), ("strongest_rejected_alternative", "Rival set aside"),
         ("observed_substrate_signals", "Signals"), ("device_notes", "Notes")]
SMALL = ["parent_collection", "unit_type", "confidence", "literature_type_guess", "strong_or_hebrew_tags_used", "wj_or_red_letter_considered", "frontier_flag_considered"]
out.mkdir(parents=True, exist_ok=True); man = {"rows_file_sha256": hashlib.sha256(raw).hexdigest(), "rows": len(rows), "open_ends": sorted(ends), "packets": []}
seen = 0


def put(name, text):
    b = text.encode("utf-8"); assert b"\r" not in b
    with open(out / name, "xb") as fh: fh.write(b)
    return {"file": name, "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()}


for n, p in enumerate(plan["parts"], 1):
    a, b = cv(p["start"]), cv(p["end"]); mine = [r for r in rows if a <= span(r)[0] <= b]
    if not mine: continue
    if span(mine[0])[0] != a or span(mine[-1])[1] != b: raise SystemExit("REFUSED: rows do not fill part %s" % p["id"])
    seen += len(mine); i, j = ix[a], ix[b]
    t = ["# Packet %02d, text: Matt %s-%s" % (n, p["start"], p["end"]), "", "RP = Robinson-Pierpont; SBL = SBLGNT; WEB = World English Bible. Verses marked (context) lie outside this packet.", ""]
    for v in web[max(0, i - 2):j + 4]:
        t.append("## %d:%d%s" % (*v, "" if a <= v <= b else " (context)"))
        for k, name in (("rp", "RP"), ("sbl", "SBL"), ("web", "WEB")):
            t.append("%s: %s" % (name, " ".join(W[k][v].split()) if v in W[k] else "(this edition does not print the verse)"))
        t.append("")
    r_ = ["# Packet %02d, rows: Matt %s-%s (%d rows)" % (n, p["start"], p["end"], len(mine)), ""]
    for r in mine:
        r_.append("## %s  Matt %s" % (r["decision_id"], short(r)))
        if r["span"] in ends: r_.append("OPEN SENTENCE END: the WEB sentence runs on past this row. Give an open_end ruling.")
        for k in SMALL:
            v = r.get(k); r_.append("- %s: %s" % (k, ", ".join(map(str, v)) if isinstance(v, list) else v))
        for k, name in PROSE:
            v = r.get(k); r_ += ["", "**%s** (%s)" % (name, k)] + (["- %s" % x for x in v] if isinstance(v, list) else [str(v)])
        r_.append("")
    man["packets"].append({"n": n, "part": p["id"], "range": "%s-%s" % (p["start"], p["end"]), "rows": len(mine), "text": put("P%02d_text.md" % n, "\n".join(t) + "\n"), "rows_md": put("P%02d_rows.md" % n, "\n".join(r_) + "\n")})
if seen != len(rows): raise SystemExit("REFUSED: %d of %d rows placed" % (seen, len(rows)))
put("packets.json", json.dumps(man, ensure_ascii=False, indent=1) + "\n")
print(json.dumps({"packets": len(man["packets"]), "rows": seen, "open_ends": len(ends), "text_bytes": sum(x["text"]["bytes"] for x in man["packets"]), "rows_bytes": sum(x["rows_md"]["bytes"] for x in man["packets"])}))
