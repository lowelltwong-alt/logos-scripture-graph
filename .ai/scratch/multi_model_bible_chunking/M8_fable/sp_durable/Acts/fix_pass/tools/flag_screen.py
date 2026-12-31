"""Screen confirm FLAGs against the full disputes record. For each FLAG line in the given verdicts files: the verse refs and spans named in
its reason or sentence (e.g. 1:6-14, 2:37, 7:8/7:9), and for each, whether it stands in the compact view block of the entry, and whether
it stands in the full entry's positions (all fields, evidence included). Also reports the chars of reader evidence per entry.
usage: flag_screen.py DISPUTES.json VIEWDIR OUT.json VERDICTS.jsonl ..."""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
dp, vd, op = sys.argv[1:4]; vs = sys.argv[4:]
E = {e["decision_id"]: e for e in json.load(open(dp, encoding="utf-8"))["entries"]}
V = "".join(p.read_text(encoding="utf-8") for p in sorted(Path(vd).glob("view_D*.md"))).replace("\n    ", " ")
blocks = {m.group(1): m.group(0) for m in re.finditer(r"## (M8-Acts-\d{3}) .*?(?=\n## M8-Acts-|\Z)", V, re.S)}
REF = re.compile(r"\d{1,2}:\d{1,2}(?:[-/–]\d{1,2}(?::\d{1,2})?)?")
out, tot = [], {"flags": 0, "refs": 0, "ref_in_view": 0, "ref_only_in_evidence": 0, "ref_nowhere": 0, "flags_all_refs_in_evidence_not_view": 0, "flags_no_refs": 0}
for vf in vs:
    for l in open(vf, encoding="utf-8"):
        if not l.strip(): continue
        x = json.loads(l)
        if x.get("verdict") != "FLAG": continue
        k = x["entry"]; e = E[k]; blk = blocks[k]; rec = blk.split("### The record (compact)", 1)[1]
        ev = " ".join(str(p.get("evidence", "")) + " " + str(p.get("view", "")) for p in e["positions"] if "reader" in p["who"])
        refs = sorted(set(REF.findall(x.get("reason", "") + " " + x.get("sentence", ""))))
        r = [{"ref": f, "in_view_record": f in rec, "in_reader_positions_full": f in ev} for f in refs]
        tot["flags"] += 1; tot["refs"] += len(r)
        for y in r:
            tot["ref_in_view" if y["in_view_record"] else "ref_only_in_evidence" if y["in_reader_positions_full"] else "ref_nowhere"] += 1
        if not r: tot["flags_no_refs"] += 1
        elif all((not y["in_view_record"]) and y["in_reader_positions_full"] for y in r): tot["flags_all_refs_in_evidence_not_view"] += 1
        out.append({"verdicts": Path(vf).parent.name, "entry": k, "field": x["field"], "reason": x.get("reason", ""), "refs": r,
                    "reader_evidence_chars": sum(len(str(p.get("evidence", ""))) for p in e["positions"] if "reader" in p["who"])})
open(op, "w", encoding="utf-8", newline="\n").write(json.dumps({"totals": tot, "flags": out}, ensure_ascii=False, indent=1) + "\n")
print(json.dumps(tot))
