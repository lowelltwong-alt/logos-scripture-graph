"""(1) does any row quote one of the 11 words anywhere? (2) sentences that say where else a word or phrase stands in Mark.
usage: sweep.py MARK_DIR ROWS WIDE.json"""
import json, re, sys
from pathlib import Path
rowsf, wide = sys.argv[2], json.loads(Path(sys.argv[3]).read_text(encoding="utf-8")); sys.argv = [sys.argv[0], sys.argv[1]]; import greek_all as g  # noqa: E402
R = {r["decision_id"]: r for r in (json.loads(x) for x in open(rowsf, encoding="utf-8") if x.strip())}
for o in wide:
    t = json.dumps(R[o["row"]], ensure_ascii=False); toks = {g.bare(x) for x in re.findall(r"[\u0370-\u03ff\u1f00-\u1fff]+", t)}
    if g.bare(o["rp"]["word"]) in toks: print("QUOTED somewhere in its row:", o["verse"], o["rp"]["word"], o["row"], [s[:230] for s in re.split(r"(?<=[.;])\s+", " ".join(str(v) for v in R[o["row"]].values())) if g.bare(o["rp"]["word"]) in {g.bare(x) for x in re.findall(r"[\u0370-\u03ff\u1f00-\u1fff]+", s)}][:3])
pat = re.compile(r"\b(again at|returns? at|recurs?|also at|elsewhere|nowhere|only (?:here|at|in|place|other)|further places|other places|times|once|twice|first (?:time|use)|last (?:time|use)|the same (?:verb|word|phrase|noun|opening)|stands at|occurs)\b", re.I); n = 0; out = []
for d, r in R.items():
    for k in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "observed_substrate_signals", "boundary_evidence_refs"):
        z = r.get(k); z = z if isinstance(z, str) else " ; ".join(map(str, z or []))
        for s in re.split(r"(?<=[.;])\s+(?=[A-Z\d])", z):
            if pat.search(s) and len(re.findall(r"\b\d+:\d+", s)) >= 2 and re.search(r"[\u0370-\u03ff\u1f00-\u1fff]|\bG\d{2,4}\b", s): n += 1; out.append((d, k, s, sorted(set(re.findall(r"\bG\d{2,4}\b", s)))))
print("occurrence sentences", n, "in rows", len({o[0] for o in out}), "with a Strong's number", sum(bool(o[3]) for o in out)); Path(sys.argv[0]).with_name("occ.json").write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding="utf-8")
for o in out[:14]: print(o[0], o[3], o[2][:230])
