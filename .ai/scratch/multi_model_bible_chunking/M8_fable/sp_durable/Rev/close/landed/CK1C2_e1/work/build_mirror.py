"""Build this lane's mirror from exact-path byte copies (no listing, no glob). Writes only under OUT."""
import hashlib, json, os
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
M8 = os.path.dirname(SP)
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1C2"
CK = os.path.join(SP, r"Rev\close\landed\CK1_e1")
MIR = os.path.join(OUT, "mirror", "M8_fable")
MSP = os.path.join(MIR, "sp_durable")
def sha(b): return hashlib.sha256(b).hexdigest()
def put(dst, b):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with open(dst, "wb") as f:
        f.write(b)
rec = {"copied": [], "drift_vs_ck1": [], "install_overlay": [], "stubs": [], "fixtures": [], "failed": []}
done = set()
pr = json.load(open(os.path.join(CK, r"work\proof_results.json"), encoding="utf-8"))
for e in pr["copied"]:
    to = e.get("to", "")
    if to.endswith("mirror2\\M8_fable\\sp_durable"):
        src, dst, key = os.path.join(SP, e["path"]), os.path.join(MSP, e["path"]), "SP/" + e["path"]
    elif to.endswith("mirror2\\M8_fable"):
        src, dst, key = os.path.join(M8, e["path"]), os.path.join(MIR, e["path"]), "M8/" + e["path"]
    else:
        continue
    if key in done:
        continue
    try:
        b = open(src, "rb").read()
    except OSError as ex:
        rec["failed"].append([key, repr(ex)])
        continue
    put(dst, b)
    done.add(key)
    rec["copied"].append({"path": key, "sha256": sha(b)})
    if sha(b) != e["sha256"]:
        rec["drift_vs_ck1"].append({"path": key, "ck1": e["sha256"], "now": sha(b)})
for r in json.load(open(os.path.join(OUT, r"work\inputs_verified.json"), encoding="utf-8")):
    rel = r["path"].replace("\\", "/")
    if rel.startswith("Rev/close/landed/CK1_e1/"):
        continue
    if rel.startswith("../"):
        src, dst, key = os.path.join(M8, rel[3:]), os.path.join(MIR, rel[3:]), "M8/" + rel[3:]
    else:
        src, dst, key = os.path.join(SP, rel), os.path.join(MSP, rel), "SP/" + rel
    if key in done:
        continue
    b = open(src, "rb").read()
    put(dst, b)
    done.add(key)
    rec["copied"].append({"path": key, "sha256": sha(b), "pinned": True})
INSTALL = ["Rev/close/close_lanes.v1.json", "Rev/close/lane_params.v1.json", "Rev/close/gen_support_sample_rev.py",
           "Rev/close/gen_close_evidence_rev.py", "Rev/close/gen_merged_params_rev.py", "Rev/review/BRIEF_CLOSE.template.md",
           "Rev/review/build_close_launch_rev.py", "Rev/review/append_close_row_rev.py", "Rev/review/task_MERGED_rev_addendum.md"]
for rel in INSTALL:
    b = open(os.path.join(CK, "install", rel), "rb").read()
    dst = os.path.join(MSP, rel)
    existed = os.path.isfile(dst)   # inside this lane's own mirror only
    put(dst, b)
    rec["install_overlay"].append({"path": rel, "sha256": sha(b), "replaced_a_copy": existed})
for name in ("CAMPAIGN_CLOSE_GATE.v1.md", "METHOD_PROPOSER_BRIEF.md", "BIBLE_CHUNKING_METHOD.v10.md"):
    b = ("STUB (CK1C2 mirror only): %s is outside this lane's read scope\n" % name).encode()
    put(os.path.join(MIR, name), b)
    rec["stubs"].append({"path": "M8/" + name, "sha256": sha(b)})
put(os.path.join(MIR, "method_change_proposals.v1.jsonl"), b"")
rec["stubs"].append({"path": "M8/method_change_proposals.v1.jsonl", "sha256": sha(b"")})
for rel in ("Dan/scholar_record/gen_scholar_record.py", "Dan/scholar_record/check_scholar_record.py", "Dan/scholar_record/DANIEL_SCHOLAR_RECORD.v1.md",
            "Dan/deliverables/gen_atlas_rows.py", "Dan/deliverables/check_atlas_rows.py", "Dan/deliverables/gen_sidecars.py", "Dan/deliverables/README.md"):
    b = ("# STUB (CK1C2 mirror only): a template of form outside this lane's read scope\n").encode()
    put(os.path.join(MSP, rel), b)
    rec["stubs"].append({"path": "SP/" + rel, "sha256": sha(b)})
for rel in ("Rev/close/landed/D3_e1/method_change_proposals.Rev.candidate.jsonl", "Rev/close/landed/D3_e1/proposer_notes.json"):
    b = b'{"fixture": "CK1C2 mirror only; D3 has not run"}\n'
    put(os.path.join(MSP, rel), b)
    rec["fixtures"].append({"path": "SP/" + rel, "sha256": sha(b)})
put(os.path.join(OUT, "work", "close_spec_pairs.json"), open(os.path.join(CK, "close_spec_pairs.json"), "rb").read())
json.dump(rec, open(os.path.join(OUT, "work", "mirror_build.json"), "w", encoding="utf-8"), indent=1)
print(json.dumps({"copied": len(rec["copied"]), "failed": rec["failed"], "drift_vs_ck1": rec["drift_vs_ck1"],
                  "overlay_replaced": [x["path"] for x in rec["install_overlay"] if x["replaced_a_copy"]]}, indent=0)[:3000])
