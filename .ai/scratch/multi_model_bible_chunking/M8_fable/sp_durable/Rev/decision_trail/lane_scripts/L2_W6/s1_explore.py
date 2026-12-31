import hashlib, json, os, shutil, sys, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
M8 = os.path.dirname(SP)
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W6"
W = os.path.join(OUT, "work")
PINS = [
 (r"Rev\writer_landed\W6\W6_rows.jsonl","f2944f2b2be126482381681f97274ef23845adbd7b189ac6e1b22cc899707936"),
 (r"Rev\review\extracts\W6_word_study.v1.jsonl","77574fd2b30032f40c118ede7939f789695c01880cf44fc3f3622390eb12f4ed"),
 (r"Rev\book_strategy_Rev.md","7902ee4a24f0436bd200117607fee75a76da516f5a27877694ba92dc1fbc5faf"),
 (r"Rev\strategy_plan_Rev.json","e343203bfd88f202d2e111f44591dea519e5c78054853522db7c5695d0f6934c"),
 (r"Rev\tools\TOOLKIT.md","177b4326a404173cf7c56159a65df0746f8f69d693b7bffd7bb6d851e6c26aba"),
 (r"Rev\Rev_rp.txt","fd99547277308430ac12d16823daae05aca70b98c7ae0bc6c26e9ee6f6894319"),
 (r"Rev\Rev_sbl.txt","f7dbfab52dd14181e7bc7ecc6344fef4f0cada35e8248510362048dd9626b473"),
 (r"Rev\Rev_web_clean.txt","da11ac95555ebf45fec90692dd4c59a652da03c78670f757eaa1c9c35577e915"),
 (r"Rev\pmarks_Rev.json","3f8a30213fe180780ddf3cbb63ac5cd8fa3862a6c0c4f4a981772682921c9a9b"),
 (r"Rev\web_greek_offset_map.json","95dd4263e5e1703489a4514382374a870361de095a6906899d215865225e8ef5"),
 (r"Rev\verse_inventory.json","fba584719e2e7bf6cad22c627a85d2f8a961074df67c24a71c6f88c6916801dc"),
 (r"Rev\rev_device_inventory.json","639dc5e5a78310dc93ebaa72c84d3c14d03b3fd1622118871872e4ede9a1e33f"),
 (r"Rev\rev_web_departures.v1.json","05db336be187e00852f1d40874f7ae4c718dc77388af5e0558b711db373ba6c3"),
 (r"Rev\tools\rev_lib.py","b1694c0ec9e54a239f1299cdaf09121ecbd5c5f08d604c638ab2baeafc0c2cc7"),
 (r"..\greek_substrate\tools\greek_lib.py","a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd"),
 (r"campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md","4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66"),
 (r"..\ERROR_PATTERN_LEDGER.v1.md","6ce57c251fcb0a14f6fc44c172782933efa0e48250039229c83f2a6a83e5bb3b"),
 (r"Rev\tools\run_validator_suite.py","d3c6a7db5e46a0917cd28805b01e1173530781146c1d9bfa98ba4acfdd2ceb62"),
 (r"Rev\tools\check_tiling.py","5b602ee2b6e0fe1736a8efce1f692af481afcb089ee68519bee5a6a8eb287fb0"),
 (r"Rev\tools\citation_sweep.py","59ab96b7b21ffacedd6d73318b230753cd577ab07c35019199ddfe473e62041b"),
 (r"Rev\tools\check_marks.py","7a00a749c010751ebe18b0b679e1e736ba9ebcf541c2fa9949b9df32d542f8be"),
 (r"Rev\tools\sweep.py","b3cab8e3924f3ead31cefd2a96aa0419b837133a0d1123f6c1b7a7dfe328949c"),
 (r"Rev\writer_lanes\_validate_writer_part_rev.py","dc3b3004ccb0f15a44ae2c3acf1ca6a574c83ea461f2e4e21ac70349a4b37395"),
 (r"Rev\phase0_landed\T1B\t1_ruling_t1b.json","d945457e385f594904dad4b6838f6fd35217e6075334269217cda69648511096"),
 (r"Rev\phase0_landed\T3B\t3_ruling_t3b.json","7c262b4ecd9100e44c8f630527ad2c0267d491127fee4c982df2104ca14aefce"),
 (r"Rev\phase0_landed\FXB\fx_ruling_fxb.json","659596a8e0a7f0c854e8d8e1ec23c5a431eff303a65264cd357aa4f9881b2324"),
]
def P(rel): return os.path.normpath(os.path.join(SP, rel))
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()
ok = 0; bad = []
pins_out = {}
for rel, d in PINS:
    got = sha(P(rel)); pins_out[rel.replace("\\", "/")] = got
    if got == d: ok += 1
    else: bad.append((rel, got))
print("pins matched", ok, "of", len(PINS), "mismatch", bad)
with open(os.path.join(W, "pins.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump(pins_out, f, indent=1)
if bad: sys.exit(2)
dst = os.path.join(W, "W6_rows.jsonl")
shutil.copyfile(P(PINS[0][0]), dst)
print("copy sha", sha(dst))
rows = [json.loads(l) for l in open(dst, encoding="utf-8") if l.strip()]
print("rows", len(rows))
for r in rows:
    print("==", {k: (v if not isinstance(v, str) or len(v) < 90 else "str[%d]" % len(v)) if not isinstance(v, (list, dict)) else "%s[%d]" % (type(v).__name__, len(json.dumps(v, ensure_ascii=False))) for k, v in r.items()})
# extract schema
ex = P(PINS[1][0])
kinds = {}
samples = {}
with open(ex, encoding="utf-8") as f:
    for i, l in enumerate(f):
        o = json.loads(l)
        if i == 0:
            print("HEADER keys", list(o.keys()))
            print(json.dumps({k: v for k, v in o.items() if not isinstance(v, (list, dict))}, ensure_ascii=False)[:1500])
            for k, v in o.items():
                if isinstance(v, (list, dict)): print(" hdr", k, json.dumps(v, ensure_ascii=False)[:700])
            continue
        kk = tuple(sorted(o.keys()))
        kinds[kk] = kinds.get(kk, 0) + 1
        if kk not in samples: samples[kk] = (len(l), o)
for kk, n in kinds.items():
    ln, o = samples[kk]
    print("KIND n=%d firstlen=%d" % (n, ln))
    def short(v, d=0):
        if isinstance(v, dict): return {k: short(x, d + 1) for k, x in list(v.items())[:14]} if d < 3 else "dict"
        if isinstance(v, list): return [short(x, d + 1) for x in v[:2]] + (["...%d" % len(v)] if len(v) > 2 else []) if d < 3 else "list[%d]" % len(v)
        if isinstance(v, str) and len(v) > 100: return v[:100] + "...[%d]" % len(v)
        return v
    print(json.dumps(short(o), ensure_ascii=False)[:3500])
# pmarks structure
pm = json.load(open(P(r"Rev\pmarks_Rev.json"), encoding="utf-8"))
print("PMARKS keys", {k: (type(v).__name__, len(v) if hasattr(v, "__len__") else v) for k, v in pm.items()})
for k, v in pm.items():
    print(" pm", k, json.dumps(v, ensure_ascii=False)[:500])
dep = json.load(open(P(r"Rev\rev_web_departures.v1.json"), encoding="utf-8"))
print("DEP", json.dumps(dep, ensure_ascii=False)[:1500])
for rel, key in ((r"Rev\phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"), (r"Rev\phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"), (r"Rev\phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")):
    v = json.load(open(P(rel), encoding="utf-8"))[key]
    print("RULING", rel, json.dumps(v, ensure_ascii=False)[:6000])
src = open(P(r"Rev\tools\rev_lib.py"), encoding="utf-8").read()
print("REVLIB defs", re.findall(r"^def (\w+\([^)]*\))", src, re.M))
print("REVLIB consts", re.findall(r"^([A-Z_]{3,}) = (.{0,80})", src, re.M))
