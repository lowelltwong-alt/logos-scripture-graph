import json, os, re, ast, collections, hashlib
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
CK = os.path.join(SP, r"Rev\close\landed\CK1_e1")
def P(*a): return os.path.join(SP, *a)
def jl(p): return [json.loads(x) for x in open(p, encoding="utf-8").read().split("\n") if x.strip()]
def J(p): return json.load(open(p, encoding="utf-8"))
res = {}
# 1 rows
rows = jl(P(r"Rev\rows_v1_final.jsonl"))
res["rows"] = len(rows)
res["row_keys"] = sorted(rows[0].keys())
for k in ("confidence", "confidence_tier", "boundary_confidence"):
    if k in rows[0]:
        res["conf_" + k] = dict(collections.Counter(r.get(k) for r in rows))
# 2 boss record
boss = J(P(r"Rev\review\rev_boss_audit.v1.json"))
res["boss_keys"] = sorted(boss.keys())
btxt = json.dumps(boss, ensure_ascii=False)
paths = sorted(set(re.findall(r"Rev/review/(?:landed|coverage)/ruling_[A-Za-z0-9_]+\.json", btxt)))
res["boss_ruling_paths"] = paths
lp = J(os.path.join(CK, r"install\Rev\close\lane_params.v1.json"))
res["lp_not_in_boss"] = [r for r in lp["rulings"] if r not in paths]
res["boss_not_in_lp"] = [r for r in paths if r not in lp["rulings"]]
conds = boss.get("conditions")
if isinstance(conds, list):
    res["cond_ids"] = [c.get("id") or c.get("condition") or c.get("rule") for c in conds]
elif isinstance(conds, dict):
    res["cond_ids"] = list(conds.keys())
res["boss_written_by"] = boss.get("written_by")
res["boss_other_paths"] = sorted(set(re.findall(r"Rev/[A-Za-z0-9_/.\-]+", btxt)) - set(paths))[:60]
# 3 routed
ri = jl(P(r"Rev\fable_end_review\routed_items.v1.jsonl"))
res["routed_count"] = len(ri)
for r in ri:
    s = json.dumps(r, ensure_ascii=False)
    if "REV-FE-ORCH-01" in s:
        res["REV-FE-ORCH-01"] = s[:500]
# 4 receipts
rc = jl(P(r"Rev\review\rev_review_attempt_receipts.jsonl"))
pairs = collections.Counter()
for r in rc:
    if r.get("record_kind") == "launch":
        pairs[(r.get("lane"), r.get("model"))] += 1
res["launch_lane_model"] = sorted(["%s|%s|%d" % (k[0], k[1], v) for k, v in pairs.items()])
res["receipt_kinds"] = dict(collections.Counter(r.get("record_kind") for r in rc))
res["receipt_launch_keys"] = sorted({k for r in rc if r.get("record_kind") == "launch" for k in r})
res["receipt_completion_keys"] = sorted({k for r in rc if r.get("record_kind") == "completion" for k in r})
# 5 close params
cp = J(P(r"Rev\close\close_params.v1.json"))
res["cp_keys"] = sorted(cp.keys())[:80]
fam = cp.get("FAMILIES") or {}
res["numbering_zone"] = json.dumps(fam.get("numbering_zone"), ensure_ascii=False)[:600] if isinstance(fam, dict) else None
# 6 fixups
for n in ("fixup_W3_changes.json", "fixup_W5_changes.json"):
    d = J(P("Rev", "review", "landed", n))
    res[n] = {"keys": sorted(d.keys()), "id_map_n": len(d.get("id_map", [])), "id_map_keys": sorted(d["id_map"][0].keys()) if d.get("id_map") else None}
# 7 late changes
lc = J(P(r"Rev\close\reviewed_book_changes.v1.json"))
res["late_keys"] = sorted(lc.keys())
res["late_n"] = len(lc.get("changes", []))
res["late_change_keys"] = sorted({k for c in lc.get("changes", []) for k in c})
res["late_rows"] = len({c["row_id"] for c in lc.get("changes", [])})
res["late_rulings"] = lc.get("rulings") if not isinstance(lc.get("rulings"), list) else [str(x)[:120] for x in lc["rulings"]]
# 8 WBF
for n in ("confirm_WBF.json", "confirm_WBF_followup.json"):
    d = J(P("Rev", "review", "coverage", n))
    res[n] = {k: (d[k] if isinstance(d[k], (str, int, float, bool)) else type(d[k]).__name__) for k in list(d.keys())[:25]}
# 9 WBC
d = J(P(r"Rev\review\coverage\ruling_WBC.json"))
res["WBC"] = {k: (str(d[k])[:200] if isinstance(d[k], (str, int, float, bool)) else type(d[k]).__name__ + ":" + str(len(d[k]))) for k in list(d.keys())[:30]}
# 10 build_launch constants
src = open(P(r"Rev\phase0_lanes\build_launch.py"), encoding="utf-8").read()
names = {}
for n in ast.parse(src).body:
    if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", None) in ("MESSAGE", "OPUS_LINE", "FABLE_BOSS_LINE", "FABLE_CHECK_LINE", "OPUS_CHECK_LINE"):
        try:
            v = ast.literal_eval(n.value)
            names[n.targets[0].id] = ("LITERAL", v if n.targets[0].id != "MESSAGE" else re.findall(r"\{[a-z_]+\}", v), n.lineno)
        except Exception as e:
            names[n.targets[0].id] = ("NOT_LITERAL", repr(e)[:80], n.lineno)
res["build_launch_constants"] = names
# 11 Rom/Rev word context in install files
for rel, ln in ((r"install\Rev\close\close_spec.v1.json", 38), (r"install\Rev\close\lane_params.v1.json", 9)):
    res["ctx_" + rel] = open(os.path.join(CK, rel), encoding="utf-8").read().splitlines()[ln - 1][:300]
json.dump(res, open(os.path.join(os.path.dirname(__file__), "facts.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False)[:9000])
