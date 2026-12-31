import json, re
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_FIXUP_W5\work"
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
rows = [json.loads(l) for l in open(W + r"\landed_W5_rows.jsonl", encoding="utf-8")]
by = {r["decision_id"]: r for r in rows}
for i in ("W5-003", "W5-004", "W5-005"):
    r = by[i]
    print("=====", i, json.dumps({k: r[k] for k in ("span", "boundary_rationale", "boundary_evidence_refs", "strongest_rejected_alternative", "literature_type_guess", "confidence", "observed_substrate_signals", "device_notes")}, ensure_ascii=False, indent=1))
for r in rows[1:]:
    for f, v in r.items():
        s = json.dumps(v, ensure_ascii=False)
        for m in re.finditer(r"8[:.][67]\b", s):
            print("8:6/8:7 in", r["decision_id"], f, "|", s[max(0, m.start()-50):m.end()+50])
tk = open(SP + r"\Rev\tools\TOOLKIT.md", encoding="utf-8").read().split("\n")
for n, l in enumerate(tk, 1):
    if re.search(r"WARRANT-|role token|ngram7|one-verse|n-gram", l):
        print("TK", n, l[:700])
