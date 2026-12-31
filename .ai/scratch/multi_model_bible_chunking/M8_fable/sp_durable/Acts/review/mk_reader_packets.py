"""Reading packets for the two blind full-read readers; both get the same bytes. For each writer part n:
  Pnn_rows.md  the part's rows, in order, every prose field whole. A row that ends on an open WEB sentence says so.
The text a reader divides first comes from mk_blind_texts.py, whose files are cut away from every edge of the rows. This tool wrote text files
with "(context)" marks until 2026-12-21; those marks stood at our own edges and gave them away, so it writes none now.
Deterministic; create-only; LF only; writes only OUTDIR/P*.md and OUTDIR/packets.json.
usage: mk_reader_packets.py SP ROWS.jsonl OUTDIR LEANDIR"""
import hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True
sp, rowsf, out, lean = (Path(x) for x in sys.argv[1:5]); bk = sp / "Acts"
sys.path[:0] = [str(bk / "tools"), str(lean)]
import acts_lib  # noqa: E402
import lean_quality_check as lqc  # noqa: E402
lqc.WEB_ZIP = sp.parents[4] / "data/raw/bible/eng-web/usfm/eng-web_usfm.zip"   # the copy of the checker that Acts saved looks beside itself
raw = rowsf.read_bytes(); rows = [json.loads(x) for x in raw.decode("utf-8").split("\n") if x.strip()]
W = acts_lib.load_witnesses(); web = sorted(set(W["web"]) | set(W["rp"]) | set(W["sbl"])); ix = {v: i for i, v in enumerate(web)}
NOTE = {(19, 41): "(SBLGNT prints these words at the end of its 19:40)", (24, 7): "(the World English Bible prints no such verse; no row needs to name it)"}
plan = json.loads((bk / "strategy_plan_Acts.json").read_text(encoding="utf-8"))
cv = lambda r: tuple(int(x) for x in r.replace(":", ".").split(".")[-2:])  # noqa: E731
span = lambda r: [cv(x) for x in r["span"].split("-")]  # noqa: E731
short = lambda r: "%d:%d-%d:%d" % (*span(r)[0], *span(r)[1])  # noqa: E731
ends = {o["span"] for o in lqc.check_rows("Acts", rows)["open_ends"]}
PROSE = [("boundary_rationale", "Why these edges"), ("boundary_evidence_refs", "Evidence"), ("strongest_rejected_alternative", "Rival set aside"),
         ("observed_substrate_signals", "Signals"), ("device_notes", "Notes"), ("counterevidence", "What speaks against these edges"), ("cross_reference", "Cross-references")]
SMALL = ["parent_collection", "unit_type", "secondary_unit_type", "notice_scope", "confidence", "literature_type_guess", "strong_or_hebrew_tags_used", "wj_or_red_letter_considered", "frontier_flag_considered"]
out.mkdir(parents=True, exist_ok=True); man = {"rows_file_sha256": hashlib.sha256(raw).hexdigest(), "rows": len(rows), "open_ends": sorted(ends), "packets": []}
seen = 0
# Every field of the rows is either shown or named here, so a field that another book's rows lack cannot drop out unseen (Acts, 2026-12-21: counterevidence did).
HIDDEN = {"decision_id", "writer_decision_id", "writer_attempt_id", "writer_part", "book", "model_id", "chunk_index_in_book", "span", "attribution", "provenance", "boundary_label_guess", "boundary_label", "non_authorizing", "review_status", "language"}
lost = sorted({k for r in rows for k in r} - HIDDEN - set(SMALL) - {k for k, _ in PROSE})
if lost: raise SystemExit("REFUSED: fields that would be shown to no reader: %s" % lost)


def fold(s, top=1500):
    """A long paragraph is broken at sentence ends, because the readers' file tool cuts a line at 2,000 characters. No character is lost: only spaces become line breaks."""
    if len(s) <= top: return s
    out, line = [], ""
    for p in re.split(r"(?<=[.;\]]) ", s):
        if line and len(line) + 1 + len(p) > top: out.append(line); line = p
        else: line = line + " " + p if line else p
    return "\n".join(out + [line])


def put(name, text):
    b = text.encode("utf-8"); assert b"\r" not in b
    with open(out / name, "xb") as fh: fh.write(b)
    return {"file": name, "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()}


for n, p in enumerate(plan["parts"], 1):
    a, b = cv(p["start"]), cv(p["end"]); mine = [r for r in rows if a <= span(r)[0] <= b]
    if not mine: continue
    if span(mine[0])[0] != a or span(mine[-1])[1] != b: raise SystemExit("REFUSED: rows do not fill part %s" % p["id"])
    seen += len(mine)
    r_ = ["# Packet %02d, rows: Acts %s-%s (%d rows)" % (n, p["start"], p["end"], len(mine)), "", "Greek quoted in the rows keeps each edition's own capital letters. Your text files print small letters, so a difference of case is no fault.", ""]
    for r in mine:
        r_.append("## %s  Acts %s" % (r["decision_id"], short(r)))
        if r["span"] in ends: r_.append("OPEN SENTENCE END: the WEB sentence runs on past this row. Give an open_end ruling.")
        for k in SMALL:
            v = r.get(k); r_.append("- %s: %s" % (k, ", ".join(map(str, v)) if isinstance(v, list) else v))
        for k, name in PROSE:
            v = r.get(k); r_ += ["", "**%s** (%s)" % (name, k)] + (["- %s" % fold(x) for x in v] if isinstance(v, list) else [fold(str(v))])
        r_.append("")
    man["packets"].append({"n": n, "part": p["id"], "range": "%s-%s" % (p["start"], p["end"]), "rows": len(mine), "rows_md": put("P%02d_rows.md" % n, "\n".join(r_) + "\n")})
if seen != len(rows): raise SystemExit("REFUSED: %d of %d rows placed" % (seen, len(rows)))
put("packets.json", json.dumps(man, ensure_ascii=False, indent=1) + "\n")
print(json.dumps({"packets": len(man["packets"]), "rows": seen, "open_ends": len(ends), "rows_bytes": sum(x["rows_md"]["bytes"] for x in man["packets"])}))
