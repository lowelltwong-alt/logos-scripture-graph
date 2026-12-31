import json, sys, importlib.util, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W4\work"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rl = importlib.util.module_from_spec(spec); sys.modules["rev_lib"] = rl; spec.loader.exec_module(rl)
W = rl.load_witnesses(); web = rl.load_web_clean()
print("witness keys", list(W.keys()))
import greek_lib
sk = greek_lib.skeleton
out = []
verses = [(5, 13), (5, 14)] + [(6, v) for v in range(1, 18)] + [(7, v) for v in range(1, 18)] + [(8, v) for v in range(1, 8)]
for cv in verses:
    rp = W["rp"][cv]; sb = W["sbl"][cv]
    same = sk(rp).split() == sk(sb).split()
    out.append("== %d:%d %s" % (cv[0], cv[1], "SAME-SKEL" if same else "DIFF"))
    out.append("RP : " + rp)
    out.append("SBL: " + sb)
    out.append("WEB: " + web[cv])
open(WORK + r"\witness_dump.txt", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")

def inrange(s):
    return re.search(r"Rev\.(5\.14|6\.\d+|7\.\d+|8\.[1-8])\b", s) is not None
o2 = []
def walk(name, obj, depth=0):
    if isinstance(obj, dict):
        if depth < 2:
            for k, v in obj.items():
                if isinstance(k, str) and inrange(k):
                    o2.append("%s[%s] = %s" % (name, k, json.dumps(v, ensure_ascii=False)[:600]))
                else:
                    walk(name + "." + str(k), v, depth + 1)
        else:
            s = json.dumps(obj, ensure_ascii=False)
            if inrange(s): o2.append("%s :: %s" % (name, s[:500]))
    elif isinstance(obj, list):
        hits = [x for x in obj if inrange(json.dumps(x, ensure_ascii=False))]
        if hits:
            if all(isinstance(x, str) for x in hits):
                o2.append("%s (n=%d of %d): %s" % (name, len(hits), len(obj), " ".join(hits)))
            else:
                for x in hits: o2.append("%s item: %s" % (name, json.dumps(x, ensure_ascii=False)[:500]))
    elif isinstance(obj, str):
        if depth <= 2 and len(obj) < 700: o2.append("%s = %s" % (name, obj))
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
o2.append("### PMARKS keys: " + ", ".join("%s:%s" % (k, type(v).__name__) for k, v in pm.items()))
walk("pm", pm)
dep = json.load(open(SP + r"\Rev\rev_web_departures.v1.json", encoding="utf-8"))
o2.append("### DEPARTURES keys: " + ", ".join("%s:%s" % (k, type(v).__name__) for k, v in dep.items()))
walk("dep", dep)
dv = json.load(open(SP + r"\Rev\rev_device_inventory.json", encoding="utf-8"))
o2.append("### DEVICE keys: " + ", ".join("%s:%s" % (k, type(v).__name__) for k, v in dv.items()))
csc = dv.get("citation_sweep_constants", {})
for k, v in csc.items():
    if isinstance(v, list):
        hits = [x for x in v if (isinstance(x, list) and len(x) == 2 and ((x[0] == 5 and x[1] == 14) or x[0] in (6, 7) or (x[0] == 8 and x[1] <= 8)))
                or (isinstance(x, str) and inrange(x))]
        if hits: o2.append("CSC %s: %s" % (k, json.dumps(hits)))
plan = json.load(open(SP + r"\Rev\strategy_plan_Rev.json", encoding="utf-8"))
o2.append("### PLAN keys: " + ", ".join("%s:%s" % (k, type(v).__name__) for k, v in plan.items()))
for key in ("T1B\\t1_ruling_t1b.json:writer_brief_rules", "T3B\\t3_ruling_t3b.json:writer_brief_bindings", "FXB\\fx_ruling_fxb.json:writer_brief_bindings"):
    fn, k = key.split(":")
    j = json.load(open(SP + "\\Rev\\phase0_landed\\" + fn, encoding="utf-8"))
    o2.append("### RULING %s" % key)
    o2.append(json.dumps(j[k], ensure_ascii=False, indent=1))
open(WORK + r"\marks_dump.txt", "w", encoding="utf-8", newline="\n").write("\n".join(o2) + "\n")

rows = [json.loads(l) for l in open(WORK + r"\W4_rows.jsonl", encoding="utf-8") if l.strip()]
o3 = []
for r in rows:
    o3.append("################ %s %s | %s | %s | conf=%s | lit=%s | idx=%s | tags=%s wj=%s ff=%s na=%s rs=%s lang=%s part=%s wid=%s att=%s" % (
        r["decision_id"], r["span"], r["unit_type"], r["parent_collection"], r["confidence"], r["literature_type_guess"], r["chunk_index_in_book"],
        r["strong_or_hebrew_tags_used"], r["wj_or_red_letter_considered"], r["frontier_flag_considered"], r["non_authorizing"], r["review_status"], r["language"], r["writer_part"], r["writer_decision_id"], r["writer_attempt_id"]))
    o3.append("[RATIONALE] " + r["boundary_rationale"])
    for i, e in enumerate(r["boundary_evidence_refs"]): o3.append("[REF %d] %s" % (i, e))
    o3.append("[ALT] " + r["strongest_rejected_alternative"])
    o3.append("[DEVICE_NOTES] " + r["device_notes"])
open(WORK + r"\rows_dump.txt", "w", encoding="utf-8", newline="\n").write("\n".join(o3) + "\n")
print("written", len(out), len(o2), len(o3))
