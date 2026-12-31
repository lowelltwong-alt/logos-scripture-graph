import hashlib, json, os, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB2_W5"
W = os.path.join(OUT, "work")
PINS = [
("Rev/writer_landed/W5/W5_rows_fx1.jsonl","695abb7cbdfc15fa38aea21600319ebc127bfa9333ba5bea718c7b556de8fe73"),
("Rev/writer_landed/W5/W5_rows.jsonl","f560e0294099c67ca861ccc10261d06b06870ee8fd87fba24cb07a005d73e115"),
("Rev/review/landed/fixup_W5_changes.json","12c6404b490f18d92589feede2006df67fc8d1afdc226a512124afa5d7a310ee"),
("Rev/writer_landed/W4/W4_rows.jsonl","00a16dc98635cc5c64ccc4b17c69717d4625e936f08f47db5d4b9041a6237a09"),
("Rev/review/landed/ruling_PB_W5.json","b03519d2d8579c822b8a090bfd21493610ac769bc3307e5b277850318a70e42d"),
("Rev/review/landed/lens_L1_W5.json","5f0c1fe545539ca57224c8bc23885334b7d3c8157756f3845a1bb51b855240f2"),
("Rev/review/landed/lens_L1F_W5.json","eecc88ea97b87a0e166c37e75e93593877f0f6affa36cbdb2fe53b40064f9cb8"),
("Rev/review/landed/lens_L2_W5.json","b27bade622e41f1ed2c95a4269e312f3102a42ccf0c7a6d29edb301be9b80fd6"),
("Rev/review/landed/lens_L2O_W5.json","a8389843c6ff41f21228ea84f99e371afb3eb606d5231cf6509fd9e801e8ed9c"),
("Rev/review/apply_part_ruling.py","57105b4f03ced1e69e75042683416d29d075ab4ef249a2cd9533e75f0b8b40d6"),
("Rev/review/extracts/W5_word_study.v1.jsonl","ab971a75ebaf83e282fa562e0793e29a0f2b9dd9673446c91b39fffa27cef26d"),
("Rev/book_strategy_Rev.md","7902ee4a24f0436bd200117607fee75a76da516f5a27877694ba92dc1fbc5faf"),
("Rev/strategy_plan_Rev.json","e343203bfd88f202d2e111f44591dea519e5c78054853522db7c5695d0f6934c"),
("Rev/tools/TOOLKIT.md","177b4326a404173cf7c56159a65df0746f8f69d693b7bffd7bb6d851e6c26aba"),
("Rev/Rev_rp.txt","fd99547277308430ac12d16823daae05aca70b98c7ae0bc6c26e9ee6f6894319"),
("Rev/Rev_sbl.txt","f7dbfab52dd14181e7bc7ecc6344fef4f0cada35e8248510362048dd9626b473"),
("Rev/Rev_web_clean.txt","da11ac95555ebf45fec90692dd4c59a652da03c78670f757eaa1c9c35577e915"),
("Rev/pmarks_Rev.json","3f8a30213fe180780ddf3cbb63ac5cd8fa3862a6c0c4f4a981772682921c9a9b"),
("Rev/web_greek_offset_map.json","95dd4263e5e1703489a4514382374a870361de095a6906899d215865225e8ef5"),
("Rev/verse_inventory.json","fba584719e2e7bf6cad22c627a85d2f8a961074df67c24a71c6f88c6916801dc"),
("Rev/rev_device_inventory.json","639dc5e5a78310dc93ebaa72c84d3c14d03b3fd1622118871872e4ede9a1e33f"),
("Rev/rev_web_departures.v1.json","05db336be187e00852f1d40874f7ae4c718dc77388af5e0558b711db373ba6c3"),
("Rev/tools/rev_lib.py","b1694c0ec9e54a239f1299cdaf09121ecbd5c5f08d604c638ab2baeafc0c2cc7"),
("../greek_substrate/tools/greek_lib.py","a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd"),
("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md","4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66"),
("../ERROR_PATTERN_LEDGER.v1.md","6ce57c251fcb0a14f6fc44c172782933efa0e48250039229c83f2a6a83e5bb3b"),
("Rev/tools/run_validator_suite.py","d3c6a7db5e46a0917cd28805b01e1173530781146c1d9bfa98ba4acfdd2ceb62"),
("Rev/tools/check_tiling.py","5b602ee2b6e0fe1736a8efce1f692af481afcb089ee68519bee5a6a8eb287fb0"),
("Rev/tools/citation_sweep.py","59ab96b7b21ffacedd6d73318b230753cd577ab07c35019199ddfe473e62041b"),
("Rev/tools/check_marks.py","7a00a749c010751ebe18b0b679e1e736ba9ebcf541c2fa9949b9df32d542f8be"),
("Rev/tools/sweep.py","b3cab8e3924f3ead31cefd2a96aa0419b837133a0d1123f6c1b7a7dfe328949c"),
("Rev/writer_lanes/_validate_writer_part_rev.py","dc3b3004ccb0f15a44ae2c3acf1ca6a574c83ea461f2e4e21ac70349a4b37395"),
("Rev/phase0_landed/T1B/t1_ruling_t1b.json","d945457e385f594904dad4b6838f6fd35217e6075334269217cda69648511096"),
("Rev/phase0_landed/T3B/t3_ruling_t3b.json","7c262b4ecd9100e44c8f630527ad2c0267d491127fee4c982df2104ca14aefce"),
("Rev/phase0_landed/FXB/fx_ruling_fxb.json","659596a8e0a7f0c854e8d8e1ec23c5a431eff303a65264cd357aa4f9881b2324"),
]
ok = 0; bad = []
res = {}
for rel, want in PINS:
    p = os.path.normpath(os.path.join(SP, rel))
    h = hashlib.sha256(); n = 0
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b); n += len(b)
    got = h.hexdigest()
    res[rel] = {"sha256": got, "bytes": n, "match": got == want}
    if got == want: ok += 1
    else: bad.append(rel)
with open(os.path.join(W, "pins_report.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump(res, f, indent=1)
print("pins", len(PINS), "match", ok, "bad", bad)
for rel in ["Rev/writer_landed/W5/W5_rows_fx1.jsonl", "Rev/writer_landed/W5/W5_rows.jsonl"]:
    src = os.path.normpath(os.path.join(SP, rel))
    dst = os.path.join(W, os.path.basename(rel))
    with open(src, "rb") as f: b = f.read()
    with open(dst, "wb") as f: f.write(b)
    print("copied", os.path.basename(rel), len(b), hashlib.sha256(b).hexdigest()[:12], "CR", b.count(b"\r"))
for rel in ["Rev/review/landed/fixup_W5_changes.json","Rev/review/landed/ruling_PB_W5.json","Rev/review/landed/lens_L1_W5.json","Rev/review/landed/lens_L1F_W5.json","Rev/review/landed/lens_L2_W5.json","Rev/review/landed/lens_L2O_W5.json","Rev/review/apply_part_ruling.py","Rev/tools/TOOLKIT.md"]:
    p = os.path.normpath(os.path.join(SP, rel))
    d = open(p, encoding="utf-8").read()
    print(rel, res[rel]["bytes"], "lines", d.count("\n"))
    if rel.endswith(".json"):
        j = json.loads(d)
        print("   keys:", {k: (len(v) if isinstance(v, (list, dict, str)) else v) for k, v in j.items()})
