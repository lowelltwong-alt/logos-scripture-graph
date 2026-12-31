"""marks_bytes.py: (1) the 65 verse-start pilcrows of pmarks_Rev.json against the pilcrow characters of the staged RP source file; (2) every new pilcrow sentence that names no verse: the verse its context names; (3) every mark of every row (first verse, inside, verse after): is it reported, and does an INFERRED sentence about it stand in the row."""
import csv, io, json, re
from prove_part2 import M, R, ST, V, c, marks, out, sent, sp
from pathlib import Path
M8 = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable"); s = M["sources"]["rp_csv"]; f = next(p for p in (M8 / s["path"], M8 / "sp_durable" / s["path"], M8 / "sp_durable/Rev" / s["path"]) if p.is_file()); import hashlib
raw = f.read_bytes(); print("source", f.name, "digest as recorded:", hashlib.sha256(raw).hexdigest() == s["sha256"]); t = raw.decode("utf-8-sig"); B = set(); n = 0
for row in csv.reader(io.StringIO(t)):
    if len(row) >= 3 and row[0].strip().isdigit():
        n += 1
        if row[2].lstrip().startswith("\u00b6"): B.add((int(row[0]), int(row[1])))
print("verses read", n, "| verse-start pilcrows in the bytes", len(B), "| same as the file the rows cite:", B == ST)
MW = re.compile(r"\bmarks?\b|pilcrow|paragraph|\bbreaks?\b|layout", re.I)
print("--- sentences with no verse named: the sentence before")
for x in out:
    if "P" in x["codes"]:
        L = sent(R[x["row_id"]][x["field"]])
        for y in x["new"]:
            for z in sent(y):
                if z in L and MW.search(z) and not re.search(r"\d+:\d+", z) and z not in " ".join(x["old"]):
                    i = L.index(z); k = [w for w in re.findall(r"\d+:\d+", L[i - 1])]; ms = {q.split(" ")[0] for q in x["marks"]}; hit = [w for w in k if w in ms]; print("  ", x["verses"], "|", "OK " + ",".join(hit) if hit and re.search("pilcrow|paragraph|mark", L[i - 1]) else "LOOK", "|", L[i - 1][-150:], "||", z[:110])
miss = []
for d, r in R.items():
    L = sent(r["boundary_rationale"]) + sent(r["strongest_rejected_alternative"]) + sent(r["device_notes"])
    for w, t in marks(d):
        rep = [i for i, z in enumerate(L) if MW.search(z) and re.search(r"(?<!\d)%s(?!\d)" % c(t), z)]; con = [i for i in rep for j in range(i, min(i + 3, len(L))) if "INFERRED" in L[j] and MW.search(L[j])]
        if not con: miss.append((r["span"].replace("Rev.", ""), w, c(t), "reported" if rep else "NOT REPORTED in prose", [L[i][:170] for i in rep][:2]))
print("--- marks of rows with no INFERRED sentence about them beside the report:", len(miss)); [print("  ", m) for m in miss]
