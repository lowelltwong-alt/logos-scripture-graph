"""mk_wbc_followup.py: the follow-up packet of the class ruling: F1 abstentions, F2 function words in prose, F3 the writer-part validator."""
import json, re, subprocess, hashlib
from pathlib import Path
H = Path(__file__).resolve().parent; S = H.parent; J = [json.loads(l) for l in (S / "lane_WBC/work/t_patched.jsonl").read_text(encoding="utf-8").splitlines()]; ids = {}; OUT = S / "wb/WBC_f"; OUT.mkdir(exist_ok=True)
v = lambda x: x.replace("Rev.", "").replace(".", ":").replace("-", " to ", 1) if x.count("-") == 1 else x
def reg(p, n, row, field, s): k = "%s%03d" % (p, n); ids[k] = {"row_id": row, "field": field, "sentence": s}; return k
rx = re.compile(r"concluded|takes no evidence|rests no seam|No weight|argues nothing|concludes nothing|conclude nothing|no conclusion|says nothing|takes nothing|draws nothing|moves? no seam|move no seam", re.I); F1 = []
for r in J:
    for f in ("boundary_rationale", "device_notes", "strongest_rejected_alternative"):
        P = re.split(r"(?<=[.])\s", r[f])
        for i, x in enumerate(P):
            if rx.search(x) and "INFERRED" in x and x.count("INFERRED") == 1 and not re.search(r"EXTRACTED|REPORTED|MEASURED|UNAVAILABLE", x) and len(x) < 260: F1.append((r, f, x, P[i - 1] if i else ""))
a = ["# F1. Statements that a row draws no conclusion, in two forms", "", "Your class R rule: such a statement 'needs no tier word of its own and may stand in the sentence that reports the fact'. In the book as you changed it, 20 stand in the report's sentence (you kept them) and the %d below (two of them made by the earlier job) stand as sentences of their own under INFERRED. The sentence before each is given for context." % len(F1), ""]
for n, (r, f, x, p) in enumerate(F1, 1): a.append("- **%s** %s, %s. Before it: %s\n  Statement: %s" % (reg("T", n, r["decision_id"], f, x), v(r["span"]), f, p[:300], x))
b = ["# F2. Function words in prose, outside your class D list", "", "Class D reached the WARRANT entries only. These are the other sentences of the changed book with a tier word, without INFERRED, and with a function word (ends, closes, opens, begins, resumes, turns and the like), whole. Part 1 holds those where the function word stands near the name of a unit (speech, song, series, scene, row and the like); part 2 holds the rest. The split was made by a word list and proves nothing about any sentence.", ""]
D = json.loads((H / "prose_D_split.json").read_text(encoding="utf-8")); n = 0
for t, L in (("Part 1", D["A"]), ("Part 2", D["B"])):
    b += ["## %s, %d sentences" % (t, len(L)), ""]; last = None
    for x in L:
        n += 1
        if x["span"] != last: b += ["", "**%s** (%s)" % (v(x["span"]), x["row"])]; last = x["span"]
        b.append("- %s %s: %s" % (reg("U", n, x["row"], x["field"], x["sentence"]), {"boundary_rationale": "br", "device_notes": "dn", "strongest_rejected_alternative": "sra"}.get(x["field"], x["field"].replace("boundary_evidence_refs", "refs")), x["sentence"]))
for name, t in (("F1_abstentions.md", a), ("F2_prose.md", b)):
    q = ("\n".join(t) + "\n").encode("utf-8"); (OUT / name).write_bytes(q); print(name, len(q.decode()), hashlib.sha256(q).hexdigest()[:12])
(OUT / "followup_ids.v1.json").write_text(json.dumps(ids, ensure_ascii=False, indent=0), encoding="utf-8", newline="\n"); print(len(F1), "F1;", n, "F2; ids", len(ids))
