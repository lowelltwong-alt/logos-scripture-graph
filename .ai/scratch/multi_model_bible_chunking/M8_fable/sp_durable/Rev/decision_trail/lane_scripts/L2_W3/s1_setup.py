# -*- coding: utf-8 -*-
"""L2 W3 setup: hash pins, copy rows, dump rows field by field, describe inputs."""
import hashlib, json, os, sys, inspect

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
M8 = os.path.dirname(SP)
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W3"
WORK = os.path.join(OUT, "work")

PINS = [
 (r"Rev\writer_landed\W3\W3_rows.jsonl", "026d5f8865e28e02c89b8eddc38308326c2cc8df827d373447a05a98fd77ad32"),
 (r"Rev\review\extracts\W3_word_study.v1.jsonl", "15e01400ddea2fdf4f78d51c4d2a9fb7395a826f0d4186ed00cef4e3ebb966e8"),
 (r"Rev\book_strategy_Rev.md", "7902ee4a24f0436bd200117607fee75a76da516f5a27877694ba92dc1fbc5faf"),
 (r"Rev\strategy_plan_Rev.json", "e343203bfd88f202d2e111f44591dea519e5c78054853522db7c5695d0f6934c"),
 (r"Rev\tools\TOOLKIT.md", "177b4326a404173cf7c56159a65df0746f8f69d693b7bffd7bb6d851e6c26aba"),
 (r"Rev\Rev_rp.txt", "fd99547277308430ac12d16823daae05aca70b98c7ae0bc6c26e9ee6f6894319"),
 (r"Rev\Rev_sbl.txt", "f7dbfab52dd14181e7bc7ecc6344fef4f0cada35e8248510362048dd9626b473"),
 (r"Rev\Rev_web_clean.txt", "da11ac95555ebf45fec90692dd4c59a652da03c78670f757eaa1c9c35577e915"),
 (r"Rev\pmarks_Rev.json", "3f8a30213fe180780ddf3cbb63ac5cd8fa3862a6c0c4f4a981772682921c9a9b"),
 (r"Rev\web_greek_offset_map.json", "95dd4263e5e1703489a4514382374a870361de095a6906899d215865225e8ef5"),
 (r"Rev\verse_inventory.json", "fba584719e2e7bf6cad22c627a85d2f8a961074df67c24a71c6f88c6916801dc"),
 (r"Rev\rev_device_inventory.json", "639dc5e5a78310dc93ebaa72c84d3c14d03b3fd1622118871872e4ede9a1e33f"),
 (r"Rev\rev_web_departures.v1.json", "05db336be187e00852f1d40874f7ae4c718dc77388af5e0558b711db373ba6c3"),
 (r"Rev\tools\rev_lib.py", "b1694c0ec9e54a239f1299cdaf09121ecbd5c5f08d604c638ab2baeafc0c2cc7"),
 (r"..\greek_substrate\tools\greek_lib.py", "a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd"),
 (r"campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md", "4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66"),
 (r"..\ERROR_PATTERN_LEDGER.v1.md", "6ce57c251fcb0a14f6fc44c172782933efa0e48250039229c83f2a6a83e5bb3b"),
 (r"Rev\tools\run_validator_suite.py", "d3c6a7db5e46a0917cd28805b01e1173530781146c1d9bfa98ba4acfdd2ceb62"),
 (r"Rev\tools\check_tiling.py", "5b602ee2b6e0fe1736a8efce1f692af481afcb089ee68519bee5a6a8eb287fb0"),
 (r"Rev\tools\citation_sweep.py", "59ab96b7b21ffacedd6d73318b230753cd577ab07c35019199ddfe473e62041b"),
 (r"Rev\tools\check_marks.py", "7a00a749c010751ebe18b0b679e1e736ba9ebcf541c2fa9949b9df32d542f8be"),
 (r"Rev\tools\sweep.py", "b3cab8e3924f3ead31cefd2a96aa0419b837133a0d1123f6c1b7a7dfe328949c"),
 (r"Rev\writer_lanes\_validate_writer_part_rev.py", "dc3b3004ccb0f15a44ae2c3acf1ca6a574c83ea461f2e4e21ac70349a4b37395"),
 (r"Rev\phase0_landed\T1B\t1_ruling_t1b.json", "d945457e385f594904dad4b6838f6fd35217e6075334269217cda69648511096"),
 (r"Rev\phase0_landed\T3B\t3_ruling_t3b.json", "7c262b4ecd9100e44c8f630527ad2c0267d491127fee4c982df2104ca14aefce"),
 (r"Rev\phase0_landed\FXB\fx_ruling_fxb.json", "659596a8e0a7f0c854e8d8e1ec23c5a431eff303a65264cd357aa4f9881b2324"),
]

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

ok = 0; bad = []
rec = []
for rel, want in PINS:
    p = os.path.normpath(os.path.join(SP, rel))
    got = sha(p)
    rec.append({"path": rel.replace("\\", "/"), "sha256": got, "match": got == want, "bytes": os.path.getsize(p)})
    if got == want: ok += 1
    else: bad.append(rel)
print("PINS matched", ok, "of", len(PINS), "mismatch", bad)
with open(os.path.join(WORK, "pins_record.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump(rec, f, indent=1)
if bad:
    sys.exit(2)

# copy rows (bytes)
src = os.path.join(SP, r"Rev\writer_landed\W3\W3_rows.jsonl")
dst = os.path.join(WORK, "W3_rows.jsonl")
b = open(src, "rb").read()
open(dst, "wb").write(b)
print("rows copy sha", hashlib.sha256(b).hexdigest(), "bytes", len(b), "CR", b.count(b"\r"))

rows = [json.loads(l) for l in b.decode("utf-8").split("\n") if l.strip()]
print("rows", len(rows))
with open(os.path.join(WORK, "rows_dump.txt"), "w", encoding="utf-8", newline="\n") as f:
    for r in rows:
        f.write("=" * 30 + " " + str(r.get("decision_id")) + "\n")
        for k, v in r.items():
            f.write("--- [" + k + "] (" + type(v).__name__ + ")\n")
            f.write((v if isinstance(v, str) else json.dumps(v, ensure_ascii=False, indent=1)) + "\n")
for r in rows:
    print(r.get("decision_id"), "fields", len(r), "chars", sum(len(v) if isinstance(v, str) else len(json.dumps(v, ensure_ascii=False)) for v in r.values()))
print("field names:", list(rows[0].keys()))

# sizes of read inputs
for rel in [r"Rev\tools\TOOLKIT.md", r"Rev\book_strategy_Rev.md", r"Rev\pmarks_Rev.json", r"Rev\rev_web_departures.v1.json", r"Rev\rev_device_inventory.json", r"Rev\web_greek_offset_map.json"]:
    p = os.path.join(SP, rel)
    t = open(p, encoding="utf-8").read()
    print(rel, "bytes", os.path.getsize(p), "lines", t.count("\n"))
# TOOLKIT headings
t = open(os.path.join(SP, r"Rev\tools\TOOLKIT.md"), encoding="utf-8").read().split("\n")
for i, l in enumerate(t, 1):
    if l.startswith("#"):
        print("TK", i, l[:100])

# json top-level shapes
def shape(o, d=0, name=""):
    if d > 2: return
    if isinstance(o, dict):
        for k, v in list(o.items())[:25]:
            desc = type(v).__name__ + ("[%d]" % len(v) if hasattr(v, "__len__") else "")
            print("  " * d + str(k)[:60], desc, (repr(v)[:110] if not isinstance(v, (dict, list)) else ""))
            if d < 1: shape(v, d + 1)
    elif isinstance(o, list) and o:
        print("  " * d + "[0]:", repr(o[0])[:200])
for rel in [r"Rev\pmarks_Rev.json", r"Rev\rev_web_departures.v1.json", r"Rev\rev_device_inventory.json", r"Rev\web_greek_offset_map.json"]:
    print("#### SHAPE", rel)
    shape(json.load(open(os.path.join(SP, rel), encoding="utf-8")))
for rel, key in [(r"Rev\phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"), (r"Rev\phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"), (r"Rev\phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")]:
    v = json.load(open(os.path.join(SP, rel), encoding="utf-8"))[key]
    with open(os.path.join(WORK, "ruling_" + key + "_" + rel.split("\\")[2] + ".json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(v, f, ensure_ascii=False, indent=1)
    print("ruling", rel, key, type(v).__name__, len(v), "chars", len(json.dumps(v, ensure_ascii=False)))

# extract header and shape
ex = os.path.join(SP, r"Rev\review\extracts\W3_word_study.v1.jsonl")
n = 0; kinds = {}
with open(ex, encoding="utf-8") as f:
    for line in f:
        n += 1
        o = json.loads(line)
        if n == 1:
            print("EXTRACT HEADER:", json.dumps(o, ensure_ascii=False)[:1500])
            continue
        sig = tuple(sorted(o.keys()))
        if sig not in kinds:
            kinds[sig] = [0, line[:900]]
        kinds[sig][0] += 1
print("extract lines", n)
for sig, (c, ex1) in kinds.items():
    print("KIND count", c, "keys", sig)
    print("   sample:", ex1)

# rev_lib API
sys.path.insert(0, os.path.join(SP, r"Rev\tools"))
import rev_lib
for nm in sorted(dir(rev_lib)):
    if nm.startswith("_"): continue
    o = getattr(rev_lib, nm)
    if inspect.isfunction(o) and o.__module__ == "rev_lib":
        try: sg = str(inspect.signature(o))
        except Exception: sg = "?"
        print("RL", nm + sg, "|", (o.__doc__ or "").strip().split("\n")[0][:110])
    elif not inspect.ismodule(o) and not inspect.isfunction(o) and not inspect.isclass(o):
        print("RLC", nm, type(o).__name__, repr(o)[:90])
