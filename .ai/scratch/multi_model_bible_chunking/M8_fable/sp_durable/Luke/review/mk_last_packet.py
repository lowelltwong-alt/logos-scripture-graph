"""The packet for the one fresh reader after the one late fix: M8-Luke-018 whole, every sentence numbered, and 3:21-4:13 in RP, SBLGNT and WEB. It does not say what was corrected. usage, from SP: mk_last_packet.py ROWS OUT_DIR"""
import hashlib, json, re, sys
from pathlib import Path
rows, O = Path(sys.argv[1]), Path(sys.argv[2]); O.mkdir(exist_ok=True); r = next(x for x in map(json.loads, filter(str.strip, rows.read_text(encoding="utf-8").split("\n"))) if x["decision_id"] == "M8-Luke-018")
rd = lambda f: {l.split("\t")[0]: l.split("\t")[1].strip() for l in Path(f).read_text(encoding="utf-8").split("\n") if "\t" in l}; T = [("RP", rd("Luke/Luke_rp.txt")), ("SBL", rd("Luke/Luke_sbl.txt")), ("WEB", rd("Luke/Luke_web_clean.txt"))]; PM = json.loads(Path("Luke/pmarks_Luke.json").read_text(encoding="utf-8"))  # noqa: E731
V = ["Luke.3.%d" % v for v in range(21, 39)] + ["Luke.4.%d" % v for v in range(1, 14)]; q, ids = [], []
q += ["# Row M8-Luke-018, Luke 3:23 to 3:38, and its text", "", "RP = Robinson-Pierpont, the first Greek witness. SBL = SBLGNT, the second. WEB = World English Bible. The word in capitals after a sentence says how its writer knew it.", "", "## The row, sentence by sentence", ""]
for f, L in (("boundary_rationale", "R"), ("strongest_rejected_alternative", "A"), ("device_notes", "D")):
    q += ["### " + f, ""]
    for n, s in enumerate(re.split(r"(?<=\))\. ?(?=[A-Z0-9])", r[f]), 1): q.append("%s%d: %s" % (L, n, s if s.endswith(".") else s + ".")); ids.append("%s%d" % (L, n))
    q.append("")
assert re.sub(r"\s", "", "".join(re.sub(r"^[RAD]\d+: ", "", x) for x in q if re.match(r"[RAD]\d+: ", x))) == re.sub(r"\s", "", r["boundary_rationale"] + r["strongest_rejected_alternative"] + r["device_notes"])
for f, L in (("observed_substrate_signals", "O"), ("boundary_evidence_refs", "E")):
    q += ["### " + f, ""]
    for n, s in enumerate(r[f], 1): q.append("%s%d: %s" % (L, n, s)); ids.append("%s%d" % (L, n))
    q.append("")
rest = {k: v for k, v in r.items() if k not in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "observed_substrate_signals", "boundary_evidence_refs")}; q += ["### the other fields", ""] + ["- %s: %s" % (k, v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)) for k, v in rest.items()] + ["", "## The text", "", "Paragraph marks in this stretch. RP begins a paragraph at: %s. WEB begins one at: %s." % tuple(", ".join(re.sub(r"Luke\.(\d+)\.(\d+)", r"\1:\2", v) for v in V if v in PM[k]) for k in ("rp_paragraph_starts", "web_paragraph_starts")), ""]
for v in V: q += ["### " + v[5:].replace(".", ":")] + ["%s: %s" % (k, t.get(v, "(prints no such verse)")) for k, t in T] + [""]
b = ("\n".join(q)).encode("utf-8"); (O / "L01.md").open("xb").write(b); sg = [v[5:].replace(".", ":") for v in V if "Luke.3.23" <= v <= "Luke.3.38" and re.search("[⸀⸁⸂⸄]", T[1][1][v])]
(O / "todo_L1.json").open("xb").write((json.dumps({"schema": "m8_luke_last_todo.v1", "sitting": "L1", "decision_id": "M8-Luke-018", "rows_sha256": hashlib.sha256(rows.read_bytes()).hexdigest(), "files": {"L01.md": hashlib.sha256(b).hexdigest()}, "parts": [{"part": 1, "file": "L01.md", "rows": ["M8-Luke-018"]}], "statements": ids, "verses_of_the_row": ["3:%d" % v for v in range(23, 39)]}, indent=1) + "\n").encode("utf-8"))
print(len(b), "bytes;", len(ids), "statements;", "signed verses", sg)
