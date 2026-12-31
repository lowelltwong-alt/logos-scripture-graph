"""Build OUT/<name>/M8/sp_durable from byte copies: CK1's 'copied' list by exact path, plus the pins the brief says to copy.
usage: build_mirror.py NAME   (NAME = mirror | mirror_base). Read-only on SP. Writes only under OUT."""
import hashlib, json, os, sys
sys.stdout.reconfigure(encoding="utf-8")
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
M8 = os.path.dirname(SP)
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1B"
CK1 = os.path.join(SP, "Rev", "close", "landed", "CK1_e1")
INSTALL = ["Rev/close/close_lanes.v1.json", "Rev/close/lane_params.v1.json", "Rev/close/gen_support_sample_rev.py",
           "Rev/close/gen_close_evidence_rev.py", "Rev/close/gen_merged_params_rev.py", "Rev/review/BRIEF_CLOSE.template.md",
           "Rev/review/build_close_launch_rev.py", "Rev/review/append_close_row_rev.py", "Rev/review/task_MERGED_rev_addendum.md"]
name = sys.argv[1]
ROOT = os.path.join(OUT, name.replace("/", os.sep), "M8_fable")
MSP = os.path.join(ROOT, "sp_durable")
sha = lambda b: hashlib.sha256(b).hexdigest()
pins = {r["path"]: r["measured"] for r in json.load(open(os.path.join(OUT, "work", "pins_verified.json"), encoding="utf-8"))}
proof = json.load(open(os.path.join(CK1, "work", "proof_results.json"), encoding="utf-8"))
log = {"copied": [], "moved_since_ck1": [], "not_opened": [], "failed": [], "stubs": [], "install": []}


def put(dst, b):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with open(dst, "wb") as fh:
        fh.write(b)


for it in proof["copied"]:
    rel = it["path"].replace("\\", "/")
    if rel in INSTALL:
        log["not_opened"].append(rel)       # CK1's own install files: they come from the CK1 pins below
        continue
    at_root = "sp_durable" not in it["to"].replace("\\", "/").split("/")[-1:]
    src = os.path.join(M8 if at_root else SP, rel.replace("/", os.sep))
    dst = os.path.join(ROOT if at_root else MSP, rel.replace("/", os.sep))
    try:
        b = open(src, "rb").read()
    except OSError as e:
        log["failed"].append([rel, type(e).__name__])
        continue
    put(dst, b)
    if open(dst, "rb").read() != b:
        raise SystemExit("copy differs: " + rel)
    key = ("SP\\..\\" if at_root else "SP\\") + rel.replace("/", "\\")
    if key in pins and pins[key] != sha(b):
        raise SystemExit("a pinned file moved under this lane: " + rel)
    (log["copied"] if sha(b) == it["sha256"] else log["moved_since_ck1"]).append(
        {"path": rel, "sha256": sha(b), "ck1": it["sha256"][:12], "pinned": key in pins})
for rel in INSTALL:
    b = open(os.path.join(CK1, "install", rel.replace("/", os.sep)), "rb").read()
    put(os.path.join(MSP, rel.replace("/", os.sep)), b)
    log["install"].append({"path": rel, "sha256": sha(b)})
for rel in ("campaign/grader_models.v4.json", "campaign/gen_grader_models_v4.py"):
    b = open(os.path.join(SP, rel.replace("/", os.sep)), "rb").read()
    put(os.path.join(MSP, rel.replace("/", os.sep)), b)
    log["copied"].append({"path": rel, "sha256": sha(b), "ck1": None, "pinned": True})
for st in proof["stubs"]:
    rel = st["path"].replace("\\", "/")
    dst = os.path.join(ROOT, rel.replace("/", os.sep))
    put(dst, ("stub in a proof mirror: %s\n" % rel).encode("utf-8"))
    log["stubs"].append(rel)
json.dump(log, open(os.path.join(OUT, "work", "mirror_log_%s.json" % name.replace("/", "_")), "w", encoding="utf-8", newline="\n"), indent=1)
print(name, {k: len(v) for k, v in log.items()})
print("moved", [(x["path"], x["pinned"]) for x in log["moved_since_ck1"]])
print("failed", log["failed"])
if name == "never":
    print("stubs", log["stubs"])
    print("fixtures", [(f["path"], f["why"][:60]) for f in proof["fixtures"]])
    print("steps", list(proof["steps"]))
