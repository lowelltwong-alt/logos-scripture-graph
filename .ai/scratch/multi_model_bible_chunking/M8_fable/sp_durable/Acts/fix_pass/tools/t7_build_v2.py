"""Step c (T7): write decision_trail/acts_greek_parse_disagreements.v2.json from v1 (read-only), for the final rows. Each word gets rp and
sbl {word, parse, source} as check_minimum_trail.py T7 reads them, the row whose span holds it (t7_locate.py), and boundary_rests_on_it
from the reasons file (one per word, in v1 order, verse asserted). v1 is left as it is. Create-only.
usage (from sp_durable): t7_build_v2.py PARSE_V1.json LOCATE.json REASONS.json ROWS.jsonl OUT.json"""
import hashlib, json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
pp, lp, rsp, rp, op = sys.argv[1:6]
raw1 = open(pp, "rb").read(); P = json.loads(raw1.decode("utf-8")); Lc = json.load(open(lp, encoding="utf-8")); RS = json.load(open(rsp, encoding="utf-8"))
rows = open(rp, "rb").read()
assert len(P["entries"]) == len(Lc) == len(RS) == P["count"], (len(P["entries"]), len(Lc), len(RS), P["count"])
pairs = []
for x, y, z in zip(P["entries"], Lc, RS):
    assert x["verse"] == y["verse"] == z["verse"], (x["verse"], y["verse"], z["verse"])
    assert re.match(r"NO: |YES: ", z["reason"]), z
    pairs.append({"verse": x["verse"],
                  "rp": {"word": x["rp_word"], "parse": x["rp_parse"], "source": x["rp_source"]},
                  "sbl": {"word": x["sbl_word"], "parse": x["sbl_parse"], "source": x["sbl_source"]},
                  "same_letters": x["same_letters"], "differs_in": x["differs_in"], "strongs": x.get("strongs", []),
                  "row": {"decision_id": y["decision_id"], "span": y["span"], "position": y["position"],
                          "fields_quoting_the_word": [h["field"] for h in y["row_hits"]]},
                  "boundary_rests_on_it": z["reason"]})
doc = {"schema": "acts_greek_parse_disagreements.v2", "book": "Acts",
       "made_by": "Acts/fix_pass/tools/t7_build_v2.py, with t7_locate.py (row, position, fields quoting the word by script) and the reasons file Acts/decision_trail/t7_reasons.v1.json",
       "from": {"file": "Acts/decision_trail/acts_greek_parse_disagreements.v1.json", "sha256": hashlib.sha256(raw1).hexdigest(), "made_by": P["made_by"]},
       "words_sha256": P["words_sha256"], "rows_file": "Acts/fix_pass/applied/rows_after_fix_lanes.v3.jsonl", "rows_sha256": hashlib.sha256(rows).hexdigest(),
       "sources_compared": "Robinson-Pierpont parsed text (set A, ACT.csv) and MorphGNT SBLGNT (set B, 65-Ac-morphgnt.txt), word by word through the layer's twin pairs",
       "compared": P["compared"], "count": len(pairs),
       "licence": "SBLGNT parse codes are MorphGNT data, CC BY-SA; the full credit goes in Acts' NOTES.md at close (the coordinating session's morphgnt_credit_draft.md)",
       "pairs": pairs}
with open(op, "x", encoding="utf-8", newline="\n") as fh: fh.write(json.dumps(doc, ensure_ascii=False, indent=1) + "\n")
print(json.dumps({"pairs": len(pairs), "yes": sum(1 for p in pairs if p["boundary_rests_on_it"].startswith("YES")), "rows_sha256": doc["rows_sha256"][:12]}))
