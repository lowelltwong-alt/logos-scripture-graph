"""Own clause-tier audit: every clause (split as the validator splits) of the required prose fields with 4+ words
and no bare tier word, ignoring splits that fall inside a double-quoted Greek/English quotation and the attribution."""
import json, re, sys
TIER = re.compile(r"\((MEASURED|EXTRACTED|TRANSCRIBED|REPORTED|INFERRED|ASSUMED|UNAVAILABLE)\)")
ATTR = "Greek witnesses: Robinson-Pierpont Byzantine Textform (Unlicense), primary; SBLGNT (CC BY 4.0), secondary"
for line in open(sys.argv[1], encoding="utf-8"):
    r = json.loads(line)
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        t = r[f].replace(ATTR, "")
        # mask quoted segments so punctuation inside a quotation does not split a clause
        t = re.sub(r'"[^"]*"', lambda m: '"' + "Q" * 3 + '"', t)
        for cl in re.split(r"(?<=[.;])\s+|\n", t):
            if len(cl.split()) >= 4 and not TIER.search(cl):
                print(r["decision_id"], f, "|", cl[:150])
