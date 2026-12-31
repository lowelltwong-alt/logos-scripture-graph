"""R205 RULE findings, stage 1: for every value that changed since the read, the stages where it changed: INPUT (read copy -> v_k13 run on today's inputs) and each v_k14
step 01-15 (rebuilt by the makers from v_k13; step 15 = gen_disputes.v_k14.py and reproduces the record in force). usage (from SP): stages.py JUDGE.json RECDIR OUT.json (create-only)"""
import collections, hashlib, json, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "campaign/decision_index")
import check_minimum_trail as CM  # noqa: E402
J = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); D = Path(sys.argv[2])
STEP = {0: "INPUT", 1: "P1-P6 (mk_gen_disputes_vk14)", 2: "P7 P8 (mk_vk14b)", 3: "P7 narrowed (mk_vk14c)", 4: "P9 (mk_vk14d)", 5: "P10 (mk_vk14e)", 6: "P11 (mk_vk14f)", 7: "P2 widened (mk_vk14g)", 8: "P12 (mk_vk14h)",
        9: "P13 (mk_vk14i)", 10: "P14 (mk_vk14j)", 11: "P15 (mk_vk14k)", 12: "P16 (mk_vk14l)", 13: "P6 P14b P17 (mk_vk14m)", 14: "P15 P18 (mk_vk14n)", 15: "P19 (mk_vk14o)"}
lv = lambda p: CM.leaves(json.loads(Path(p).read_text(encoding="utf-8")))[0]
seq = [lv(J["read_copy"])] + [lv(D / ("rec%02d.json" % n)) for n in range(16)]
now = lv("Matt/disputes.json"); assert seq[-1] == now, "step 15 must equal the record"
out, C, CF = [], collections.Counter(), collections.Counter()
for v in J["values"]:
    p = v["path"]; vals = [s.get(p, "<absent>") for s in seq]; st = [STEP[i] for i in range(16) if vals[i] != vals[i + 1]]
    out.append({"path": p, "frozen": v["frozen"], "stages": st, "verdict": v["verdict"]}); [C.update([s]) for s in st]; CF.update([s for s in st if v["frozen"]]); C["#values with no stage"] += not st
rep = {"schema": "m8_r205_stages.v1", "read_copy": J["read_copy"], "record": hashlib.sha256(Path("Matt/disputes.json").read_bytes()).hexdigest(), "steps": STEP,
       "step_records": {"rec%02d" % n: hashlib.sha256((D / ("rec%02d.json" % n)).read_bytes()).hexdigest() for n in range(16)}, "values": out, "counts": dict(C), "frozen_counts": dict(CF)}
Path(sys.argv[3]).open("x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False, indent=1) + "\n")
for k, n in sorted(C.items(), key=lambda x: -x[1]): print(n, CF.get(k, 0), k)
print("values with more than one stage:", sum(len(o["stages"]) > 1 for o in out))
