import json, os, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1C2"
MSP = os.path.join(OUT, "mirror", "M8_fable", "sp_durable")
res = {}
dr = json.load(open(os.path.join(OUT, "dry_close", "dry_report.json"), encoding="utf-8"))
res["gates_total"], res["gates_unmet"] = dr["gates_total"], dr["gates_unmet"]
res["grader_model_from_carrier"] = dr.get("grader_model_from_carrier")
res["merged_lane_models_from_carrier"] = dr.get("merged_lane_models_from_carrier", "ABSENT (carrier has no per-lane map for Rev)")
res["tool_sha256"] = dr.get("tool_sha256")
mine = dr["unmet"]
ck = json.load(open(os.path.join(SP, r"Rev\close\landed\CK1_e1\report.json"), encoding="utf-8"))["dry_run"]
ckg = [u["gate"] for u in ck["unmet"]]
res["ck1_gates"], res["ck1_unmet_n"] = ck["gates"], len(ckg)
res["unmet_mine"] = mine
res["in_mine_not_ck1"] = [g for g in mine if g not in ckg]
res["in_ck1_not_mine"] = [g for g in ckg if g not in mine]
det = {g["gate"]: g["detail"] for g in dr["gates"] if not g["met"]}
res["details_new"] = {g: det.get(g, "")[:300] for g in res["in_mine_not_ck1"]}
res["detail_pending"] = det.get("no parameter is PENDING (every pin measured from disk)", "")[:300]
res["detail_web"] = det.get("WEB quote fidelity GREEN", "")[:200]
briefs = {}
OTHER = re.compile(r"\b(Acts|Mark|Job|Ruth|Numbers|Judges|Hebrews|Romans|Daniel|Matthew|John|Corinthians|Dan|Rom|Heb|Matt|1Cor)\b")
for L in ("D1", "D2", "D3", "D5"):
    b = open(os.path.join(OUT, "dry", "dry_review", "BRIEF_%s.md" % L), encoding="utf-8").read()
    m = open(os.path.join(OUT, "dry", "dry_review", "launch_message_%s.txt" % L), encoding="utf-8").read()
    own = re.sub(r"`[^`\n]*`|\"[^\"\n]*\"", " ", b)
    briefs[L] = {"lane_model_lines": re.findall(r"^LANE-MODEL: (\S+)", b, re.M),
                 "you_run_on": re.findall(r"You run on ([^\n]{0,120})", b),
                 "msg_runs_on": re.findall(r"[Tt]his lane runs on (claude-[a-z0-9-]*[a-z0-9])", m),
                 "fallback_lines": [l.strip()[:160] for l in b.splitlines() if re.search(r"fallback|OW-25", l)][:6],
                 "other_book_words_outside_quotes": sorted(set(OTHER.findall(own)))}
res["briefs"] = briefs
tab = json.load(open(os.path.join(MSP, "Rev", "close", "close_lanes.v1.json"), encoding="utf-8"))["lanes"]
res["table_roles"] = {k: v.get("role", "")[:220] for k, v in tab.items()}
for n in ("merged_draft_1", "evidence_draft_1"):
    s = open(os.path.join(OUT, "work", "runs", n + ".out"), encoding="utf-8").read()
    d = json.loads(s.strip().splitlines()[0]) if s.strip().startswith("{") else None
    if d:
        res[n] = {k: (v if not isinstance(v, list) else (len(v), [json.dumps(x, ensure_ascii=False)[:110] for x in v[:14]])) for k, v in d.items() if k != "sha256"}
json.dump(res, open(os.path.join(OUT, "work", "analyze.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(json.dumps(res, ensure_ascii=False, indent=0)[:7000])
