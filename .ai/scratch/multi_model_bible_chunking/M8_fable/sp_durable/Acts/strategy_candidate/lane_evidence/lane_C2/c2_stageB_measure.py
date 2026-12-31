"""Lane C2 Stage B measurements: (1) uniqueness of each proposed find string in the md and the plan;
(2) per-part load from the candidate's own lists (prepared targets, section-7 regions, zones, internal seams);
(3) rewrite of this lane's md working copies to LF. Writes c2_stageB_measure.json (LF)."""
import json, hashlib
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_C2"
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
mb = open(SP + r"\Acts\strategy_candidate\book_strategy_Acts.a1.md", "rb").read()
pb = open(SP + r"\Acts\strategy_candidate\strategy_plan_Acts.a1.json", "rb").read()
assert hashlib.sha256(mb).hexdigest() == "c7cbbd7c96a77aeeab2ae4edb6883b9bbfd8cec031396bf7d281c3856d234c93"
assert hashlib.sha256(pb).hexdigest() == "23e7dd08127025771ea26dbf6173b1b344fd386ad9ac426534fa57dc6dcc7b0e"
md, pj = mb.decode("utf-8"), pb.decode("utf-8"); plan = json.loads(pj)
from c2_finds import FINDS
uniq = {k: {"md_count": md.count(v), "plan_count": pj.count(v)} for k, v in FINDS.items()}
# part load
def key(ref):
    c, v = ref.split(":"); return int(c) * 1000 + int(v)
parts = [(p["id"], key(p["start"]), key(p["end"]), len(p["internal_parent_seams"])) for p in plan["parts"]]
def part_of(ref):
    k = key(ref)
    for pid, a, z, _ in parts:
        if a <= k <= z: return pid
targets = ["1:1", "2:1", "4:23", "6:1", "8:26", "9:1", "22:3", "26:9", "10:1", "12:25", "13:13", "15:1", "16:6", "17:16",
           "19:1", "20:17", "24:1", "26:1", "27:1", "28:17"]   # first verse of each prepared-target piece (readiness record)
regions = ["2:10", "2:47", "3:19", "5:39", "13:32", "13:38", "24:18", "25:7", "8:1", "4:31", "5:11", "18:18", "24:27",
           "27:44", "23:26", "1:1", "28:30"]                    # md section 7 'Regions found by this lane' (first verse)
zones = ["8:36", "15:33", "19:41", "24:6", "28:29"]               # the verse before each WEB empty marker, or the zone verse
load = {pid: {"internal_parent_seams": n, "prepared_target_pieces": 0, "s7_regions": 0, "zones": 0} for pid, _, _, n in parts}
for r in targets: load[part_of(r)]["prepared_target_pieces"] += 1
for r in regions: load[part_of(r)]["s7_regions"] += 1
for r in zones: load[part_of(r)]["zones"] += 1
for pid, _, _, _ in parts:
    d = load[pid]; d["sum"] = d["internal_parent_seams"] + d["prepared_target_pieces"] + d["s7_regions"] + d["zones"]
# LF rewrite of working copies
lf = {}
for n in ("c2_md_111_225.txt", "c2_md_226_357.txt", "c2_md_358_495.txt"):
    b = open(OUT + "\\" + n, "rb").read(); lf[n] = b.count(b"\r")
    if b.count(b"\r"):
        open(OUT + "\\" + n, "wb").write(b.replace(b"\r\n", b"\n"))
res = {"uniqueness": uniq, "part_load": load, "cr_bytes_fixed_in_working_copies": lf,
       "method": "targets, regions and zones are hand-listed from the readiness record and the md section 7/section 3 text; parts from plan.parts"}
open(OUT + r"\c2_stageB_measure.json", "w", encoding="utf-8", newline="\n").write(json.dumps(res, ensure_ascii=False, indent=1) + "\n")
for k, v in uniq.items(): print("find", k, v)
for k, v in load.items(): print(k, v)
print("cr", lf)
