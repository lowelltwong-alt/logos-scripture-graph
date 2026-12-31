import hashlib, json, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W6"
PINS = [
 (r"Rev\writer_landed\W6\W6_rows.jsonl", "f2944f2b2be126482381681f97274ef23845adbd7b189ac6e1b22cc899707936"),
 (r"Rev\review\landed\lens_L1_W6.json", "793e1e0f1ed4ade3fcc9764901bce7f1bc282d14471e07c2b4b9318346f3c652"),
 (r"Rev\review\landed\lens_L1F_W6.json", "5d61562ca62176ee6294826f36e1a46d882b9d1e12d310e0e23ca5da5768d445"),
 (r"Rev\review\landed\lens_L2_W6.json", "63121e11b0f54753540c9a73cac5ec6ecaf1bbd7a3ef0fd74031cedb92a5cf1b"),
 (r"Rev\review\landed\lens_L2O_W6.json", "4af6aadd97502b1a1734c384d6eb4d1a5ed8315baeec2d0c4c7804ac4cea0ba3"),
 (r"Rev\review\apply_part_ruling.py", "57105b4f03ced1e69e75042683416d29d075ab4ef249a2cd9533e75f0b8b40d6"),
 (r"Rev\review\extracts\W6_word_study.v1.jsonl", "77574fd2b30032f40c118ede7939f789695c01880cf44fc3f3622390eb12f4ed"),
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
ok = 0; bad = []
res = {}
for rel, want in PINS:
    p = SP + "\\" + rel
    b = open(p, "rb").read()
    h = hashlib.sha256(b).hexdigest()
    res[rel] = {"sha256": h, "bytes": len(b), "match": h == want}
    if h == want: ok += 1
    else: bad.append(rel)
    if rel.endswith("W6_rows.jsonl") and h == want:
        open(OUT + r"\work\W6_rows.jsonl", "wb").write(b)
        rows = [json.loads(l) for l in b.decode("utf-8").split("\n") if l.strip()]
        print("rows", len(rows), "CR bytes", b.count(b"\r"))
        for r in rows:
            print(r.get("row_id") or r.get("id"), r.get("span"), r.get("unit_type"), r.get("confidence"),
                  {k: (len(v) if isinstance(v, (str, list, dict)) else v) for k, v in r.items()})
    if "lens_" in rel:
        print(rel, len(b))
open(OUT + r"\work\pins.json", "w", encoding="utf-8", newline="\n").write(json.dumps(res, indent=1))
print("matched", ok, "of", len(PINS), "mismatch", bad)
