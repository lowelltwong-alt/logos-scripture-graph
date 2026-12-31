"""Third point for Acts/lexical/MANIFEST.CORRECTIONS.v1.json: "Comparative" on parse codes ending in -K. Reads the installed words
file; writes the new corrections file and a receipt addendum into OUT_DIR. usage: third_correction.py SP OUT_DIR"""
import hashlib, json, sys, unicodedata
from pathlib import Path
sp, out = Path(sys.argv[1]), Path(sys.argv[2]); L = sp / "Acts/lexical"; sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
rows = [json.loads(x) for x in (L / "acts_words.v1.jsonl").read_text(encoding="utf-8").splitlines()]
k = [r for r in rows if r["witness"] == "rp" and str(r["parse_code"]["value"]).endswith("-K")]
lab = [r for r in k if (r["parse_decoded"].get("value") or {}).get("extra") == "Comparative"]
other = [r for r in k if r not in lab]
bare = lambda t: "".join(c for c in unicodedata.normalize("NFD", t.lower()) if c.isalpha())  # noqa: E731
fused = [r for r in lab if unicodedata.normalize("NFD", r["token"].lower()).startswith("κα\u0313")]
if len(lab) != 18 or len(fused) != 18 or not all(r["parse_decoded"]["src"] == "C:TEGMC" for r in lab): sys.exit("REFUSED: %d labelled, %d fused" % (len(lab), len(fused)))
b0 = (L / "MANIFEST.CORRECTIONS.v1.json").read_bytes(); d = json.loads(b0.decode("utf-8"))
if len(d["corrections"]) != 2: sys.exit("REFUSED: %d corrections already" % len(d["corrections"]))
d["corrections"].append({
    "field": "parse_decoded in acts_words.v1.jsonl, and what `verse` prints for it (a label in the data, not a sentence of the manifest)",
    "printed": "extra=Comparative on 18 RP words of Acts whose parse code ends in -K [MEASURED]",
    "true_for_acts": "None of the 18 is a comparative. Each is a word fused with the word for \"and\": every one begins with the joined form κἀ- [MEASURED]; that -K marks this joining is [INFERRED], because the maker's own key to the codes is not staged.",
    "where_the_error_comes_from": "STEPBible's table TEGMC, which the layer copies as it stands and marks REPORTED. The same table reads -K as \"+Conjunction\" on demonstrative pronouns, which supports the correction. The staged file is not changed.",
    "words": [{"ref": r["ref"], "word": r["token"].strip(",.·;"), "code": r["parse_code"]["value"]} for r in lab],
    "other_words_with_a_code_ending_in_-K": [{"ref": r["ref"], "word": r["token"].strip(",.·;"), "code": r["parse_code"]["value"], "decoded_as": (r["parse_decoded"].get("value") or {}).get("part_of_speech")} for r in other],
    "found_by": "lane LX2, observation; asked for here by the M8 orchestrator, 2026-12-21"})
d["why"] = d["why"].replace("these two statements are not true for Acts", "the first two statements below are not true for Acts; the third is a wrong label in the data")
if "third" not in d["why"]: sys.exit("REFUSED: why")
b1 = (json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8"); (out / "MANIFEST.CORRECTIONS.v1.json").write_bytes(b1)
rec = (L / "INSTALL_RECEIPT.v1.json").read_bytes(); j = json.loads(rec.decode("utf-8"))
if j["files"]["MANIFEST.CORRECTIONS.v1.json"]["sha256"] != sha(b0): sys.exit("REFUSED: the receipt names another corrections file")
add = {"schema": "m8_acts_lexical_install_receipt_addendum.v1", "adds_to": "INSTALL_RECEIPT.v1.json", "receipt_sha256": sha(rec),
       "changed": {"file": "MANIFEST.CORRECTIONS.v1.json", "sha256_in_the_receipt": sha(b0), "sha256_now": sha(b1), "what": "a third correction: the label Comparative on 18 RP words"},
       "unchanged": "the tool, the manifest and the two word files", "asked_by": "the M8 orchestrator's message of 2026-12-21 (REPORTED)"}
(out / "INSTALL_RECEIPT.v1.addendum_1.json").write_bytes((json.dumps(add, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print(json.dumps({"labelled": len(lab), "other_-K": len(other), "refs": [r["ref"][5:] for r in lab]}))
