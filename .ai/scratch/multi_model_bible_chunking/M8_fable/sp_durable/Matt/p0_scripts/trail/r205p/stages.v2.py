"""R205/T10 stage map v2: every value changed since the read gets the stages where it changed, along a replayed chain that ends at the record in force:
 read copy -> Y0 (gen v_k12 on read-time rows b6, FIX b1-b6, seen v3, read-time stories b01-b03 + today's b04, today's check module)
 -> X0 (today's stories) -> X1 (gen v_k13) -> X2 (seen v4) -> X3 (rows/FIX b7) -> X4 = rec00 (rows/FIX b8) -> rec01..rec15 (the v_k14 steps; rec15 = the record).
Stage read->Y0 is NEW_ENTRY for 034/070/164 and CHECK_MODULE elsewhere. usage (from SP): stages.v2.py JUDGE.json R205P_DIR OUT.json (create-only)"""
import collections, hashlib, json, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "campaign/decision_index")
import check_minimum_trail as CM  # noqa: E402
J = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); D = Path(sys.argv[2])
CH = [("read", J["read_copy"]), ("Y0", D / "inp/Y0.json"), ("X0", D / "inp/X0.json"), ("X1", D / "inp/X1.json"), ("X2", D / "inp/X2.json"), ("X3", D / "inp/X3.json"), ("X4", D / "inp/X4.json")] + [("rec%02d" % n, D / ("rec%02d.json" % n)) for n in range(1, 16)]
LAB = ["CHECK_MODULE|NEW_ENTRY", "STORIES (b01-b03 rewritten after the read)", "V_K13 (story_by, gen_disputes.v_k13.py)", "SEEN_V4 (seen_note v3 -> v4)", "FIX_B7 (rows and change list, batch 7)", "FIX_B8 (rows and change list, batch 8)",
       "P1-P6 (mk_gen_disputes_vk14)", "P7 P8 (mk_vk14b)", "P7 narrowed (mk_vk14c)", "P9 (mk_vk14d)", "P10 (mk_vk14e)", "P11 (mk_vk14f)", "P2 widened (mk_vk14g)", "P12 (mk_vk14h)", "P13 (mk_vk14i)", "P14 (mk_vk14j)", "P15 (mk_vk14k)",
       "P16 (mk_vk14l)", "P6 P14b P17 (mk_vk14m)", "P15 P18 (mk_vk14n)", "P19 (mk_vk14o)"]
assert hashlib.sha256(Path(CH[6][1]).read_bytes()).digest() == hashlib.sha256((D / "rec00.json").read_bytes()).digest(), "X4 must equal rec00"
seq = [CM.leaves(json.loads(Path(p).read_text(encoding="utf-8")))[0] for _, p in CH]; assert seq[-1] == CM.leaves(json.loads(Path("Matt/disputes.json").read_text(encoding="utf-8")))[0]
NEW = {"M8-Matt-034", "M8-Matt-070", "M8-Matt-164"}; out, C, CF = [], collections.Counter(), collections.Counter()
for v in J["values"]:
    p = v["path"]; vals = [s.get(p, "<absent>") for s in seq]
    st = [(LAB[0].split("|")[1] if p.split("/")[0] in NEW else LAB[0].split("|")[0]) if i == 0 else LAB[i] for i in range(len(seq) - 1) if vals[i] != vals[i + 1]]
    out.append({"path": p, "frozen": v["frozen"], "stages": st}); C.update(st); CF.update(s for s in st if v["frozen"])
rep = {"schema": "m8_r205_stages.v2", "chain": [{"name": n, "path": str(p), "sha256": hashlib.sha256(Path(p).read_bytes()).hexdigest()} for n, p in CH], "labels": LAB, "values": out, "counts": dict(C), "frozen_counts": dict(CF),
       "values_with_no_stage": [o["path"] for o in out if not o["stages"]]}
Path(sys.argv[3]).open("x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False, indent=1) + "\n")
for k, n in sorted(C.items(), key=lambda x: -x[1]): print(n, CF.get(k, 0), k)
print("no stage:", len(rep["values_with_no_stage"]), "| more than one stage:", sum(len(o["stages"]) > 1 for o in out))
