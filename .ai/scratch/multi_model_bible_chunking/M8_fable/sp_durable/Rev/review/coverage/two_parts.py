"""two_parts.py: writes change_table_part1_labels.md and change_table_part2_statements.md from the sorted table and the measurements."""
import collections, json, re, contextlib, io
from pathlib import Path
from split_table import A, B, W
with contextlib.redirect_stdout(io.StringIO()): from prove_part2 import out, R, sent
H = Path(__file__).resolve().parent; C = {i + 1: x for i, x in enumerate(json.loads((H / "trial_all3.json").read_text(encoding="utf-8"))["corrections"])}; esc = lambda s: s.replace("|", "\\|").replace("\n", " / ")
o = ["# Revelation, part 1: label-only changes", "", "%d of the 270 changes. With the tier words in brackets taken out, old and new are the same, character for character apart from spaces (split_table.py; asserted for each)." % len(A), "", "What is added: %s." % ", ".join("%s in %d" % (k, n) for k, n in collections.Counter(" and ".join((collections.Counter(re.findall(W, " ".join(x["new"]))) - collections.Counter(re.findall(W, " ".join(x["old"])))).elements()) for x in A).most_common()), "", "By field: %s." % ", ".join("%s %d" % z for z in collections.Counter(x["field"] for x in A).most_common()), "", "## Five examples", ""]
ex = [next(x for x in A if x["codes"] == [k]) for k in ("L", "D", "C")] + [next(x for x in A if x["codes"] == ["F2"] and x["field"] == "boundary_rationale"), next(x for x in A if "L" in x["codes"] and "D" in x["codes"])]
for x in ex: o += ["- **%s**, %s (%s)" % (x["verses"], x["field"], ", ".join(x["codes"])), "  - Old: " + " ".join(x["old"]), "  - New: " + " ".join(x["new"])]
o += ["", "## All of them, by row", ""] + ["- %s: %s" % (v, "; ".join("%s (%s)" % z for z in L)) for v, L in (lambda d: d.items())((lambda d: [d[x["verses"]].append((x["field"], ", ".join(x["codes"]))) for x in A] and d)(collections.OrderedDict((x["verses"], []) for x in A)))]
(H / "change_table_part1_labels.md").write_text("\n".join(o) + "\n", encoding="utf-8", newline="\n")
K = {"P": "conclusion from an RP pilcrow", "S": "denial about a mark or sign put in its bound form", "N": "near and far set right", "R": "'informs the onset' set apart as a conclusion", "L": "grammatical label", "G": "neighbouring sentence made to agree", "F2": "function word", "F3": "reworded for the second validator", "C": "conclusion word under a fact tier"}
kind = lambda x: "C" if any(re.match(r"C\d", c) for c in x["codes"]) else "N" if "N" in x["codes"] or "G" in x["codes"] else "P" if set(x["codes"]) & {"P", "S", "R"} else "L"
def proof(x):
    p = []
    for c in x["codes"]:
        if re.match(r"C\d", c): y = C[int(c[1:])]; p.append("%s: %s%s" % (c, y["reason"], " (from %s)" % ", ".join(map(str, y["from"])) if y.get("from") else ""))
    if set(x["codes"]) & {"P", "S", "R"}:
        L = sent(R[x["row_id"]][x["field"]]); z = [s for n in x["new"] for s in sent(n) if s in L and s not in " ".join(x["old"])]; i = L.index(z[0]) if z else 0
        p.append("RP pilcrows of this row in the source file: %s." % (", ".join(x["marks"]) or "none")); 
        if z and i and not x["old"]: p.append("Stands after: '%s'" % L[i - 1][-170:])
    q = [m for m in x["measured"] if not m.endswith("no verse named after it")]
    if q: p.append("Measured: " + "; ".join(dict.fromkeys(q)) + ".")
    if kind(x) == "N": p.append("The row's own span is %s." % x["verses"])
    if kind(x) == "L": p.append("Only a comma and the label differ.")
    return " ".join(p)
sec = [("C", "The 26 corrections"), ("N", "Near and far"), ("P", "What a row concludes from a paragraph mark"), ("L", "A comma and a label")]; n = collections.Counter(kind(x) for x in out); mism = [(x["verses"], c) for x in out for c in x["codes"] if re.match(r"C\d", c) and C[int(c[1:])]["row_id"] != x["row_id"]]; assert not mism, mism; seen = {int(c[1:]) for x in out for c in x["codes"] if re.match(r"C\d", c)}; print("corrections shown", len(seen), "of", len(C), sorted(set(C) - seen)); noproof = [x["verses"] for x in out if not proof(x)]
o = ["# Revelation, part 2: new or changed statements", "", "%d of the 270 changes, in four sections: %s. No span, unit type, parent or confidence changes." % (len(out), ", ".join("%s %d" % (t.lower() if i else t[0].lower() + t[1:], n[k]) for i, (k, t) in enumerate(sec))), "",
     "**What was measured, for all of them and not a sample**", "",
     "- Marks: the 65 verse-start pilcrows of pmarks_Rev.json are the 65 in the staged Byzantine source file (REV.csv, digest as recorded, 404 verses). Every verse that a new sentence names with a mark carries one; every sentence that says only 'this mark' stands after a sentence that names a verse with a mark.",
     "- Sides: every 'near' names a verse inside the row and every 'far' one outside it, in all prose and tags of the 95 rows. Seven hits of the pattern are not sides of the row's own edge (a rival's sides, or 'no far side to the onset').",
     "- Greek: no Greek word changes outside the corrections marked C. Quotations: checked byte for byte by the suite in all ten parts.",
     "- What the script cannot prove: that a mark 'agrees with' or 'fits' an edge. That is the row's reading, marked INFERRED, and rests on the warrant the row names.", "",
     "**One gap, for the end review:** the judge says the rows of 1:1-13:18 and 19:11-21:8 give a conclusion for every mark. They do not: at 2:8, 2:12, 2:18, 3:7 and 3:14 the row before the mark reports it and concludes nothing (the row after it does), and the same at 18:4 in 18:1-18:3; at 15:2 the row 15:1 uses the mark against its rival under EXTRACTED. Seven marks (marks_bytes.py).", "",
     "Letters in the last column: C + number, a correction of the 26; " + "; ".join("%s, %s" % z for z in K.items()) + ".", ""]
for k, t in sec:
    o += ["## %s (%d)" % (t, n[k]), "", "| Row | Field | Old | New | Source and measurement | Why |", "|---|---|---|---|---|---|"] + ["| %s | %s | %s | %s | %s | %s |" % (x["verses"], x["field"], esc(" ".join(x["old"])) or "(nothing)", esc(" ".join(x["new"])) or "(taken out)", esc(proof(x)), ", ".join(x["codes"])) for x in out if kind(x) == k] + [""]
(H / "change_table_part2_statements.md").write_text("\n".join(o), encoding="utf-8", newline="\n"); print(len(A), len(out), dict(n), "without a source:", noproof, "| characters", sum(map(len, o)))
