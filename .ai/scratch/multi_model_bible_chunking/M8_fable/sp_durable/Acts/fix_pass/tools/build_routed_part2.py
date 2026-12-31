"""Acts routed items for the end-of-campaign review, part 2 (coordinating session's rulings): writes, create-only, OUTDIR/routed_items.ruling_and_readers.v1.jsonl:
  1 item for 21:40: the judge's path, as the coordinating session worded it, each fact checked against decision_trail/ruling/ruling.json (first division did not cut
    21:39/21:40 and listed it as unsure; the ruling's text names 24:10 and 26:1), with the ruling's fields copied byte for byte.
  1 item per break in decision_trail/readers/comparison.v1.json own_divisions/breaks_neither_drew (40) and breaks_both_drew_and_we_lack (5), the entry copied byte for
    byte; decision_ids from ROWS (the rows either side of an Acts break, or the row holding a break Acts lacks), with a note when the fix round moved a boundary there.
usage, from sp_durable: build_routed_part2.py ROWS.jsonl OUTDIR"""
import hashlib, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); rows_p, out = sys.argv[1:3]; RUL, CMP = "Acts/decision_trail/ruling/ruling.json", "Acts/decision_trail/readers/comparison.v1.json"
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
rows = [json.loads(l) for l in Path(rows_p).read_text(encoding="utf-8").splitlines() if l.strip()]
sp = lambda s: tuple(tuple(int(x) for x in re.match(r"Acts\.(\d+)\.(\d+)$", h).groups()) for h in s.split("-"))  # noqa: E731
spans = [(r["decision_id"], *sp(r["span"])) for r in rows]
cv = lambda t: tuple(int(x) for x in t.split(":"))  # noqa: E731
rb, cb = Path(RUL).read_bytes(), Path(CMP).read_bytes(); ru, co = json.loads(rb), json.loads(cb)
fd, rl = ru["first_division"], ru["ruling_before_the_rows"]["rulings"][0]
unsure = [e for e in fd["unsure"] if "21:39/21:40" in json.dumps(e, ensure_ascii=False)]
named = {k: [n for n in ("24:10", "26:1") if re.search(n + r"(?!\d)", rl[k])] for k in ("decided_by", "still_open")}
if ru["first_division_cuts_the_seam"].get("21:39/21:40") is not False or len(unsure) != 1 or rl["seam"] != "21:39/21:40" or not rl["cut"] or \
        set(named["decided_by"]) | set(named["still_open"]) != {"24:10", "26:1"} or ru["final_cuts"].get("21:39/21:40") is not True:
    raise SystemExit("REFUSED: the judge's record does not show the path as worded: %r" % named)
rsrc = {"file": "sp_durable/" + RUL, "sha256": sha(rb)}
items = [{"id": "Acts-RULING-21:40", "book": "Acts", "kind": "ruling_path", "decision_ids": ["M8-Acts-120", "M8-Acts-121"], "verse": "21:39/21:40",
          "what": "21:40 (cut at 21:39/21:40, medium_low; rows 120 and 121 stand). As it happened: the judge's own first division didn't cut there and marked the place "
                  "unsure; it moved only after setting 24:10 and 26:1 beside 21:40. (Coordinating session's wording, 2026-12-22; each fact checked against the judge's record.)",
          "judge_record": {"first_division_cuts_the_seam": False, "first_division_unsure_entry": unsure[0], "decided_by": rl["decided_by"], "still_open": rl["still_open"],
                           "confidence": rl["confidence"], "what_would_change_it": rl["what_would_change_it"], "after_the_rows_ruling_changes": ru["after_the_rows"]["ruling_changes"]},
          "source": rsrc, "routed_by": "coordinating session's ruling on the 21:40 judge ruling"}]
csrc = {"file": "sp_durable/" + CMP, "sha256": sha(cb)}
od = co["own_divisions"]
for key, lack in (("breaks_neither_drew", False), ("breaks_both_drew_and_we_lack", True)):
    for n, e in enumerate(od[key], 1):
        e = e if isinstance(e, dict) else {"at": e}  # breaks_both_drew_and_we_lack holds plain verse strings; the entry is still copied as given below
        at = cv(e["at"]); starts = [i for i, s in enumerate(spans) if s[1] == at]; hold = [s[0] for s in spans if s[1] <= at <= s[2]]
        if lack:
            ids, note = hold, ("Acts now cuts here after the fix round" if starts else None)
            what = "Both blind readers drew a break at %s, where Acts has none: the place lies inside %s." % (e["at"], ", ".join(ids))
        else:
            ids = [spans[starts[0] - 1][0], spans[starts[0]][0]] if starts and starts[0] > 0 else hold
            note = None if starts else "the fix round moved this boundary: Acts no longer cuts at %s" % e["at"]
            what = "Neither blind reader drew the break Acts makes at %s (between %s)." % (e["at"], " and ".join(ids))
        it = {"id": "Acts-READERS-%s-%02d" % ("BOTH_DREW_WE_LACK" if lack else "NEITHER_DREW", n), "book": "Acts", "kind": "reader_list_break", "decision_ids": ids,
              "verse": e["at"], "what": what, "reader_list_entry": od[key][n - 1], "source": dict(csrc, path="/own_divisions/%s/%d" % (key, n - 1)), "routed_by": "coordinating session: both reader lists go to the end review"}
        if note: it["note"] = note
        items.append(it)
o = Path(out); o.mkdir(parents=True, exist_ok=False)
with open(o / "routed_items.ruling_and_readers.v1.jsonl", "xb") as fh: fh.write(("\n".join(json.dumps(x, ensure_ascii=False) for x in items) + "\n").encode("utf-8"))
print(json.dumps({"items": len(items), "neither": len(od["breaks_neither_drew"]), "both_lack": len(od["breaks_both_drew_and_we_lack"]),
                  "notes": [x["id"] + ": " + x["note"] for x in items if x.get("note")], "named": named}, ensure_ascii=False))
