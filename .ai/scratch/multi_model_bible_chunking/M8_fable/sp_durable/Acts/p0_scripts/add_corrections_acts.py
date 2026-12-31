"""Append three corrections to Acts' toolkit_corrections.v1.json (applied by gen_toolkit_acts.py, each exactly once): the
original-language layer in place of "No morphology layer is staged"; the tag rule in the ngram7 row; a row for its test.
A text append inside the "corrections" list: nothing else in the file changes. usage: add_corrections_acts.py SP OUT_FILE"""
import hashlib, json, sys
from pathlib import Path
p = Path(sys.argv[1]) / "Acts/toolkit_review/toolkit_corrections.v1.json"
b = p.read_bytes(); s = b.decode("utf-8")
NEW = [
 {"id": "LEX-1",
  "find": "- **No morphology layer is staged.** A grammatical claim (case, tense, mood) is the author's reading, not a measured\n  fact of these files; say so where it carries a boundary.",
  "replace": "- **The original-language layer is installed at `SP/Acts/lexical` (owner directive OW-45).** Its `verse` and `lemma`\n  commands only print: each word's lemma, parsing, gloss and occurrences, with a tier beside each. A parsing copied from\n  it is [REPORTED], with `lexical_layer.py` in `provenance`; an entry keyed `K_AS_LEMMA_UNNUMBERED` has reported text and\n  an inferred attachment. RP's 24:7 has no word data there. A grammatical claim (case, tense, mood) of the author's own is\n  a reading [INFERRED], not a measured fact of these files; say so where it carries a boundary. Never run the layer's\n  `build` or `--selftest`.",
  "records": ["Acts/lexical/INSTALL_RECEIPT.v1.json"]},
 {"id": "TAG-1",
  "find": "It strips every formula key of the device inventory that contains \"_\"",
  "replace": "In `strong_or_hebrew_tags_used` a list item that is wholly one Strong's number (G or H and 1 to 5 digits) ends a segment and is never counted as prose (ledger E-109). It strips every formula key of the device inventory that contains \"_\"",
  "records": ["Acts/p0_scripts/port_ngram7_tags_acts.py"]},
 {"id": "TAG-2",
  "find": "| `_adapt_tools_acts_spec_ngm.py` | data only",
  "replace": "| `_test_ngram7_tags_acts.py PRE_IMAGE CURRENT WORKDIR [ROWS.jsonl]` | the test of ngram7.py's rule on Strong's numbers: it runs an earlier copy and the current tool side by side on made-up rows and writes one case file at a time under WORKDIR, removed after each run |\n| `_adapt_tools_acts_spec_ngm.py` | data only",
  "records": ["Acts/p0_scripts/port_ngram7_tags_acts.py"]},
]
if any(c["id"] in {n["id"] for n in NEW} for c in json.loads(s)["corrections"]): raise SystemExit("REFUSED: already there")
anchor = '\n  }\n ],\n "notes": ['
if s.count(anchor) != 1: raise SystemExit("REFUSED: anchor matches %d" % s.count(anchor))
add = "".join(",\n" + "\n".join("  " + x for x in json.dumps(n, ensure_ascii=False, indent=1).split("\n")) for n in NEW)
t = s.replace(anchor, "\n  }" + add + '\n ],\n "notes": [')
old, new = json.loads(s), json.loads(t)
if new["corrections"][:len(old["corrections"])] != old["corrections"] or {k: v for k, v in new.items() if k != "corrections"} != {k: v for k, v in old.items() if k != "corrections"} or new["corrections"][-3:] != NEW:
    raise SystemExit("REFUSED: more than the append changed")
Path(sys.argv[2]).write_bytes(t.encode("utf-8")); print(hashlib.sha256(b).hexdigest(), "->", hashlib.sha256(t.encode("utf-8")).hexdigest())
