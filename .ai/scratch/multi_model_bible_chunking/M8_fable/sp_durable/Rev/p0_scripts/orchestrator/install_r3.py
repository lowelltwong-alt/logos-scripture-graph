"""Install R3's fourteen review files by R3B's ruling, steps 1-8 and 10 (E-100: guard inside this process). Every expected
digest is read from the landed ruling, the brief or the fixed harness, never typed (E-94). usage: install_r3.py [--dry]"""
import hashlib, json, re, subprocess, sys
from pathlib import Path
SCR = Path(__file__).resolve().parent; sys.path.insert(0, str(SCR))
from pre_guard import require_clear
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
DRY = "--dry" in sys.argv; RV = SP / "Rev/review"; LAND = SP / "Rev/phase0_landed/R3/review"; BOSS = SP / "Rev/phase0_landed/R3B"
RUL = json.loads((BOSS / "ruling_r3b.json").read_text(encoding="utf-8")); P = RUL["procedure_for_the_orchestrator"]
EXP, TAB = P["expected_installed_digests"], P["digests_table"]; sha = lambda b: hashlib.sha256(b).hexdigest()
out = {"dry": DRY, "ok_checks": 0, "writes": []}
def check(name, ok, detail=""):
    if not ok:
        print(json.dumps(dict(out, verdict="REFUSED at " + name, detail=str(detail)[:600]), ensure_ascii=False, indent=1)); sys.exit(2)
    out["ok_checks"] += 1
check("fourteen files", len(EXP) == 14 and set(EXP) == set(TAB), len(EXP))
for f in EXP:
    check("landed R3 " + f, sha((LAND / f).read_bytes()) == TAB[f]["r3_sha256"]); check("installed " + f, sha((RV / f).read_bytes()) == TAB[f]["installed_sha256"])
t = (SP / "Rev/phase0_lanes/BRIEF_R3B.md").read_text(encoding="utf-8")
pins = {m.group(1).replace(chr(92), "/"): m.group(2) for m in re.finditer(r"^\| `SP\\(\S+?)` \| `([0-9a-f]{64})` \|", t, re.M)}
bad = [r for r, d in pins.items() if sha((SP / r).read_bytes()) != d]; check("BRIEF_R3B pins", len(pins) > 60 and not bad, bad); out["r3b_pins"] = len(pins)
def find(o, key):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == key: return v
            r = find(v, key)
            if r is not None: return r
    elif isinstance(o, list):
        for v in o:
            r = find(v, key)
            if r is not None: return r
shared = find(RUL, "shared_files_in_my_run")
for r, d in shared.items(): check("shared file unchanged " + r, sha((SP / r).read_bytes()) == d)
# step 3: build the set in scratch, outside sp_durable
BLD = SCR / "r3_install" / "review"; BLD.mkdir(parents=True, exist_ok=True); cur = {f: (LAND / f).read_bytes() for f in EXP}
for x in RUL["byte_fixes"]["replacements_in_order"]:
    o, n = x["old_text"].encode("utf-8"), x["new_text"].encode("utf-8"); check("old text once #%s" % x["n"], cur[x["file"]].count(o) == 1)
    cur[x["file"]] = cur[x["file"]].replace(o, n)
cur["harness_result.json"] = (BOSS / "h/review/harness_result.json").read_bytes()
for f, b in cur.items():
    check("built " + f, sha(b) == EXP[f] and b.count(b"\r") == 0, sha(b)); (BLD / f).write_bytes(b)
    if f != "harness_result.json": check("equals the boss's own copy " + f, (SCR / "lane_R3B/fixed/review" / f).read_bytes() == b)
hb = cur["_test_review_tooling_rev.py"].decode("utf-8"); blk = hb[hb.index("BASELINE_SHA = {"):hb.index("}", hb.index("BASELINE_SHA = {"))]
BASE = dict(re.findall(r'"([^"]+)": "([0-9a-f]{64})"', blk)); check("harness baseline = installed fourteen", BASE == {f: TAB[f]["installed_sha256"] for f in EXP}, len(BASE))
changed = [f for f in EXP if TAB[f]["installed_sha256"] != EXP[f]]; out["changed"] = changed
require_clear(*["Rev/review/" + f for f in changed])
if DRY: print(json.dumps(dict(out, verdict="DRY OK - nothing written under SP"), ensure_ascii=False, indent=1)); sys.exit(0)
BD = RV / "baseline_r3"; BD.mkdir(exist_ok=False)
for f in EXP:
    with open(BD / f, "xb") as h: h.write((RV / f).read_bytes())
    check("baseline copy " + f, sha((BD / f).read_bytes()) == TAB[f]["installed_sha256"])
out["writes"].append("baseline_r3 (14 files)")
for f in changed:
    r = subprocess.run([sys.executable, "-B", "campaign/_replace_inplace.py", "--book", "Rev", "--target", "Rev/review/" + f, "--source",
                        str(BLD / f), "--expect-before", TAB[f]["installed_sha256"]], cwd=SP, capture_output=True, text=True, encoding="utf-8")
    check("replace " + f, r.returncode == 0, r.stdout + r.stderr); out["writes"].append(f)
for f in EXP: b = (RV / f).read_bytes(); check("installed " + f, sha(b) == EXP[f] and b.count(b"\r") == 0)
r = subprocess.run([sys.executable, "-B", str(RV / "_test_review_tooling_rev.py"), "--guard-only"], cwd=SP, capture_output=True, text=True, encoding="utf-8")
check("--guard-only exits 3 naming sp_durable", r.returncode == 3 and "sp_durable" in (r.stdout + r.stderr), r.stdout + r.stderr)
for x in sorted((RV / "extracts").iterdir()): check("extract pinned " + x.name, pins.get("Rev/review/extracts/" + x.name) in (None, sha(x.read_bytes())))
print(json.dumps(dict(out, verdict="INSTALLED steps 1-8"), ensure_ascii=False, indent=1))
