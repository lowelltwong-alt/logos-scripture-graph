import json, os, re, ast
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
CK = os.path.join(SP, r"Rev\close\landed\CK1_e1")
def P(*a): return os.path.join(SP, *a)
def J(p): return json.load(open(p, encoding="utf-8"))
out = []
cp = J(P(r"Rev\close\close_params.v1.json"))
c = cp.get("constants", {})
out.append(("cp_constants_keys", sorted(c.keys())))
fam = c.get("FAMILIES")
out.append(("numbering_zone", json.dumps((fam or {}).get("numbering_zone"), ensure_ascii=False)[:500]))
for k in ("LANES", "MERGED_RECEIPTS_REL", "GRADER_MODEL", "LANE_MODELS", "SUITE_PIN", "CLOSE_EVIDENCE_PIN", "NEXT_BOOK_EXPECTED"):
    if k in c:
        out.append(("cp." + k, json.dumps(c[k], ensure_ascii=False)[:200]))
out.append(("cp.pending", json.dumps(cp.get("pending"), ensure_ascii=False)[:400]))
f = J(P(r"Rev\review\coverage\confirm_WBF_followup.json"))
out.append(("WBF_followup", {"verdict": f.get("verdict"), "summary": str(f.get("summary"))[:300]}))
w = J(P(r"Rev\review\coverage\ruling_WBC.json"))
out.append(("WBC_keys", {k: (str(v)[:160] if isinstance(v, (str, int, float, bool)) else type(v).__name__ + ":" + str(len(v))) for k, v in list(w.items())[:20]}))
def models(o, path=""):
    r = []
    if isinstance(o, dict):
        for k, v in o.items():
            if "model" in k.lower() and isinstance(v, (str, int)):
                r.append((path + "/" + k, str(v)[:60]))
            r += models(v, path + "/" + k)
    elif isinstance(o, list):
        for i, v in enumerate(o[:50]):
            r += models(v, path + "/%d" % i)
    return r
for rel in (r"Rev\review\coverage\ruling_WBQ1.json", r"Rev\review\coverage\ruling_WBC.json", r"Rev\review\coverage\confirm_WBF.json",
            r"Rev\review\coverage\confirm_WBF_followup.json", r"Rev\review\landed\ruling_PB_W1.json"):
    out.append(("models " + rel, models(J(P(rel)))[:6]))
src = open(P(r"Rev\phase0_lanes\build_launch.py"), encoding="utf-8").read()
names = {}
for n in ast.parse(src).body:
    if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", None) in ("MESSAGE", "OPUS_LINE", "FABLE_BOSS_LINE", "FABLE_CHECK_LINE", "OPUS_CHECK_LINE"):
        try:
            v = ast.literal_eval(n.value)
            names[n.targets[0].id] = ["LITERAL", n.lineno, sorted(set(re.findall(r"\{[a-z_]+\}", v))) if n.targets[0].id == "MESSAGE" else v[:400]]
        except Exception as e:
            names[n.targets[0].id] = ["NOT_LITERAL", n.lineno, repr(e)[:80]]
out.append(("build_launch_constants", names))
for L in ("L1", "L1F"):
    d = J(P("Rev", "review", "landed", "lens_%s_W1.json" % L))
    out.append(("lens_%s_W1" % L, {"lane": d.get("lane"), "part": d.get("part"), "rows_file": d.get("rows_file"), "n_checked": len(d.get("rows_checked", [])),
                                   "model": d.get("model")}))
for rel, ln in ((r"install\Rev\close\close_spec.v1.json", 38), (r"install\Rev\close\lane_params.v1.json", 9)):
    out.append(("ctx " + rel, open(os.path.join(CK, rel), encoding="utf-8").read().splitlines()[ln - 1][:300]))
for rel in (r"campaign\_close_book.py", r"campaign\_make_close_params.py", r"campaign\close_kit\make_close_lanes.py", r"campaign\close_kit\make_merged_lanes.py",
            r"campaign\close_kit\land_merged_lanes.py", r"campaign\close_kit\set_spec_text.py", r"campaign\_launch_message_check.py", r"Rev\phase0_lanes\build_launch.py",
            r"campaign\close_kit\task_D1.md", r"campaign\close_kit\task_MERGED.md", r"campaign\grader_models.v3.json"):
    out.append(("lines " + rel, open(P(rel), "rb").read().count(b"\n")))
for k, v in out:
    print(k, "=>", json.dumps(v, ensure_ascii=False))
