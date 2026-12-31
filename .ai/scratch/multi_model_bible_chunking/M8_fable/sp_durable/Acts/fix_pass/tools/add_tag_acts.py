"""Orchestrator fix: add one Strong's number to one row's strong_or_hebrew_tags_used (Acts, 2026-12-22). First use: G2705 to M8-Acts-113, by the
coordinating session's ruling of 04:53Z (device_notes names the kiss of 20:37 as G2705, the list lacked it; the confirm reader checks it).
Refuses unless: the row exists once; the list is sorted and lacks the tag; the word layer (Acts/lexical/acts_words.v1.jsonl, witness rp) has the tag at a
verse inside the row's span; the tag is named in the row's own text. Inserts in sorted place; no other byte of any row changes (checked). Create-only.
usage, from sp_durable: add_tag_acts.py ROWS.jsonl OUT.jsonl ROW_ID TAG"""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
src, dst, rid, tag = sys.argv[1:5]; lines = Path(src).read_text(encoding="utf-8").split("\n")
hits = [i for i, l in enumerate(lines) if l and json.loads(l).get("decision_id") == rid]
if len(hits) != 1: sys.exit("REFUSED: %s found %d times" % (rid, len(hits)))
r = json.loads(lines[hits[0]]); tags = r["strong_or_hebrew_tags_used"]
if tags != sorted(tags) or tag in tags: sys.exit("REFUSED: list not sorted, or it already holds %s" % tag)
a, b = r["span"].split("-"); lo = tuple(int(x) for x in a.split(".")[1:]); hi = tuple(int(x) for x in b.split(".")[1:])
at = sorted({w["ref"] for w in map(json.loads, Path("Acts/lexical/acts_words.v1.jsonl").read_text(encoding="utf-8").splitlines()) if w.get("witness") == "rp"
             and tag in ((w.get("strongs") or {}).get("value") or []) and lo <= tuple(int(x) for x in w["ref"].split(".")[1:]) <= hi})
if not at: sys.exit("REFUSED: the layer has %s at no RP verse of %s" % (tag, r["span"]))
other = {k: v for k, v in r.items() if k != "strong_or_hebrew_tags_used"}
if tag not in json.dumps(other, ensure_ascii=False): sys.exit("REFUSED: the row's text never names %s" % tag)
new = dict(r); new["strong_or_hebrew_tags_used"] = sorted(tags + [tag])
out = list(lines); out[hits[0]] = json.dumps(new, ensure_ascii=False)
if [l for i, l in enumerate(out) if i != hits[0]] != [l for i, l in enumerate(lines) if i != hits[0]]: sys.exit("REFUSED: another row changed")
with open(dst, "xb") as fh: fh.write("\n".join(out).encode("utf-8"))
print(json.dumps({"row": rid, "tag": tag, "layer_rp_verses_in_span": at, "old": tags, "new": new["strong_or_hebrew_tags_used"]}, ensure_ascii=False))
