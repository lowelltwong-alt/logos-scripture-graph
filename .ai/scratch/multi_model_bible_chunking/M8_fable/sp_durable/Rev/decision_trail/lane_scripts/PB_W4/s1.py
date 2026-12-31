import hashlib, json, sys, os
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W4\work"
PINS = r"""Rev\writer_landed\W4\W4_rows.jsonl|00a16dc98635cc5c64ccc4b17c69717d4625e936f08f47db5d4b9041a6237a09
Rev\writer_landed\W5\W5_rows.jsonl|f560e0294099c67ca861ccc10261d06b06870ee8fd87fba24cb07a005d73e115
Rev\review\landed\lens_L1_W4.json|01db92bdc2a41d17719d01180e3ec579590e59fe6b3b0f5ace3707a07041e8a0
Rev\review\landed\lens_L1F_W4.json|a185855729df9c755e64f0d1e78420ce16348e3ab27bd4919a1dad590751f39c
Rev\review\landed\lens_L2_W4.json|f41799a3d8bacadb24b8e8930bf1b32a8d36e1f4d6751337b12f92849d669b4d
Rev\review\landed\lens_L2O_W4.json|7d226460b902682c44bdd40dfd4a1d757e1de3e5f53ba6b4cca1e7e5da1f4da0
Rev\review\apply_part_ruling.py|57105b4f03ced1e69e75042683416d29d075ab4ef249a2cd9533e75f0b8b40d6
Rev\review\extracts\W4_word_study.v1.jsonl|852098bd905fc08b30e25bddc94ebfe98af26d93368635864417ad0fedbcddd4
Rev\book_strategy_Rev.md|7902ee4a24f0436bd200117607fee75a76da516f5a27877694ba92dc1fbc5faf
Rev\strategy_plan_Rev.json|e343203bfd88f202d2e111f44591dea519e5c78054853522db7c5695d0f6934c
Rev\tools\TOOLKIT.md|177b4326a404173cf7c56159a65df0746f8f69d693b7bffd7bb6d851e6c26aba
Rev\Rev_rp.txt|fd99547277308430ac12d16823daae05aca70b98c7ae0bc6c26e9ee6f6894319
Rev\Rev_sbl.txt|f7dbfab52dd14181e7bc7ecc6344fef4f0cada35e8248510362048dd9626b473
Rev\Rev_web_clean.txt|da11ac95555ebf45fec90692dd4c59a652da03c78670f757eaa1c9c35577e915
Rev\pmarks_Rev.json|3f8a30213fe180780ddf3cbb63ac5cd8fa3862a6c0c4f4a981772682921c9a9b
Rev\web_greek_offset_map.json|95dd4263e5e1703489a4514382374a870361de095a6906899d215865225e8ef5
Rev\verse_inventory.json|fba584719e2e7bf6cad22c627a85d2f8a961074df67c24a71c6f88c6916801dc
Rev\rev_device_inventory.json|639dc5e5a78310dc93ebaa72c84d3c14d03b3fd1622118871872e4ede9a1e33f
Rev\rev_web_departures.v1.json|05db336be187e00852f1d40874f7ae4c718dc77388af5e0558b711db373ba6c3
Rev\tools\rev_lib.py|b1694c0ec9e54a239f1299cdaf09121ecbd5c5f08d604c638ab2baeafc0c2cc7
..\greek_substrate\tools\greek_lib.py|a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd
campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md|4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
..\ERROR_PATTERN_LEDGER.v1.md|6ce57c251fcb0a14f6fc44c172782933efa0e48250039229c83f2a6a83e5bb3b
Rev\tools\run_validator_suite.py|d3c6a7db5e46a0917cd28805b01e1173530781146c1d9bfa98ba4acfdd2ceb62
Rev\tools\check_tiling.py|5b602ee2b6e0fe1736a8efce1f692af481afcb089ee68519bee5a6a8eb287fb0
Rev\tools\citation_sweep.py|59ab96b7b21ffacedd6d73318b230753cd577ab07c35019199ddfe473e62041b
Rev\tools\check_marks.py|7a00a749c010751ebe18b0b679e1e736ba9ebcf541c2fa9949b9df32d542f8be
Rev\tools\sweep.py|b3cab8e3924f3ead31cefd2a96aa0419b837133a0d1123f6c1b7a7dfe328949c
Rev\writer_lanes\_validate_writer_part_rev.py|dc3b3004ccb0f15a44ae2c3acf1ca6a574c83ea461f2e4e21ac70349a4b37395
Rev\phase0_landed\T1B\t1_ruling_t1b.json|d945457e385f594904dad4b6838f6fd35217e6075334269217cda69648511096
Rev\phase0_landed\T3B\t3_ruling_t3b.json|7c262b4ecd9100e44c8f630527ad2c0267d491127fee4c982df2104ca14aefce
Rev\phase0_landed\FXB\fx_ruling_fxb.json|659596a8e0a7f0c854e8d8e1ec23c5a431eff303a65264cd357aa4f9881b2324"""
ok = 0; bad = []
res = {}
for ln in PINS.splitlines():
    rel, dg = ln.split("|")
    p = os.path.normpath(os.path.join(SP, rel))
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    res[rel] = h.hexdigest()
    if h.hexdigest() == dg: ok += 1
    else: bad.append((rel, h.hexdigest()))
print("pins matched", ok, "of", len(PINS.splitlines()), "bad", bad)
with open(os.path.join(OUT, "pins.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump(res, f, indent=0)
if bad: sys.exit(2)
data = open(os.path.join(SP, r"Rev\writer_landed\W4\W4_rows.jsonl"), "rb").read()
open(os.path.join(OUT, "W4_rows.jsonl"), "wb").write(data)
print("rows bytes", len(data), "CR", data.count(b"\r"))
for ln in data.decode("utf-8").splitlines():
    r = json.loads(ln)
    print(r["decision_id"], r["span"], r["unit_type"], r["confidence"], "|", r["parent_collection"], "| lens:", {k: len(v) if isinstance(v, (str, list)) else v for k, v in r.items() if k in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "boundary_evidence_refs")})
for L in ("L1", "L1F", "L2", "L2O"):
    p = os.path.join(SP, r"Rev\review\landed\lens_%s_W4.json" % L)
    d = json.load(open(p, encoding="utf-8"))
    print("==", L, os.path.getsize(p), {k: (len(v) if isinstance(v, (list, dict, str)) else v) for k, v in d.items()})
