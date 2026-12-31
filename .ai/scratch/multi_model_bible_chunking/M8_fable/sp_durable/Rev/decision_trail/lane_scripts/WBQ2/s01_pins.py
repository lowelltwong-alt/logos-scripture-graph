import hashlib, json, os, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBQ2\work"
PINS = """Rev\\review\\coverage\\WBQ2\\Q5_1_rows_1.md b4a92291d14ccfdd776703e16cb1b0eb053822f9c8b44c95aa908943f0727a8d
Rev\\review\\coverage\\WBQ2\\Q5_2_statements_1.md 7773afcf55c59668b73b64463e15a4072597f1443dc2ddc52dc4d5145baef4f8
Rev\\review\\coverage\\WBQ2\\Q6_1_rows_1.md c8b19c91ef6570d2379a3d662563ba77212a20f42633ed6884fcf4c5398d912f
Rev\\review\\coverage\\WBQ2\\Q6_2_statements_1.md 8fca2fe93b97713c17dbfacd3f9b9e58766eee67f24a44d4f5dcc1efb849a48d
Rev\\review\\coverage\\WBQ2\\Q7_1_rows_1.md 2c813c6092ac0080ba39c405005304b59a25a8ac99d0452f54f0bcbd36c63365
Rev\\review\\coverage\\WBQ2\\Q7_2_statements_1.md e21fba8ec585ab0a32bdcc96052c90e4268e0cd98e6474fdb0d43d8b1c72f4ea
Rev\\review\\coverage\\WBQ2\\Q8_1_rows_1.md 13fdf18ee4f3caa7c2f98d500bf597fd00b78a48fe6b91e3e36673c1c07df9e6
Rev\\review\\coverage\\WBQ2\\Q8_2_statements_1.md 24acdaf086fb5c48cba75cd95a1bd19833e84870d8b0cdb93542d84db0fb91b5
Rev\\review\\coverage\\WBQ2\\Q9_1_rows_1.md 9f2bd9088ea53b7dca09493ddd5febe46fa715812c79e7aaaf20c5fcbf23e0d0
Rev\\review\\coverage\\WBQ2\\Q10_1_rows_1.md c1c979e9f9ca3c42501453c2091b17bd8f45ef860ebace20ac1ce5b7798a0b3a
Rev\\review\\coverage\\WBQ2\\Q10_2_statements_1.md 038edc114f696538da957323b3c052ce52e68d95b020e327672f7e4fd46404c2
Rev\\review\\accepted\\W1_rows.jsonl 4bada6dc8f744c6b8b197ed68ad6666b07fec66747849ede495adabec8849abd
Rev\\review\\accepted\\W2_rows.jsonl 13fd545c90aef94ab00b895e1b5075fb79578d8ea4afc7a54cf5b67695f57810
Rev\\review\\accepted\\W3_rows.jsonl 437c754c5762526a4a8e053a3d40f7bbcd0370bb5cf8bd3edb2853a2ce809370
Rev\\review\\coverage\\WBQ2\\draft_W4_rows.jsonl 7a10eede24a21a76413a54dfc81385ccbe23db5b6db7f622e7d2e5b9394bd953
Rev\\review\\accepted\\W5_rows.jsonl 695abb7cbdfc15fa38aea21600319ebc127bfa9333ba5bea718c7b556de8fe73
Rev\\review\\coverage\\WBQ2\\draft_W6_rows.jsonl 0bd441fa11f482aeeb9d82e803f3f84147a79d4a70605cc7b665842212cb84ad
Rev\\review\\accepted\\W7_rows.jsonl c9f6c7d69aa32cd41deee4050520d33510814bdb6b1ff7a6acc8b1bcb66dc66d
Rev\\review\\accepted\\W8_rows.jsonl 1e3ce8b0e45b9570560ca94c4a005f42cd5035884940db5f8992421ce7396a60
Rev\\review\\accepted\\W9_rows.jsonl 19880d5cd6f495d3cb6273d97148d43af6ad89214b2831a41ccee5174b629179
Rev\\review\\accepted\\W10_rows.jsonl 9551a985d1b091180b8059484595f05dddf6c79ebed5da3b74818e9ded1f5ccd
Rev\\review\\extracts\\W4_word_study.v1.jsonl 852098bd905fc08b30e25bddc94ebfe98af26d93368635864417ad0fedbcddd4
Rev\\review\\extracts\\W6_word_study.v1.jsonl 77574fd2b30032f40c118ede7939f789695c01880cf44fc3f3622390eb12f4ed
Rev\\review\\extracts\\W8_word_study.v1.jsonl 080be45bbb44ca679df85cdda651230f16e16e672ca992bff17f3add3f5352af
Rev\\book_strategy_Rev.md 7902ee4a24f0436bd200117607fee75a76da516f5a27877694ba92dc1fbc5faf
Rev\\strategy_plan_Rev.json e343203bfd88f202d2e111f44591dea519e5c78054853522db7c5695d0f6934c
Rev\\tools\\TOOLKIT.md 177b4326a404173cf7c56159a65df0746f8f69d693b7bffd7bb6d851e6c26aba
Rev\\Rev_rp.txt fd99547277308430ac12d16823daae05aca70b98c7ae0bc6c26e9ee6f6894319
Rev\\Rev_sbl.txt f7dbfab52dd14181e7bc7ecc6344fef4f0cada35e8248510362048dd9626b473
Rev\\Rev_web_clean.txt da11ac95555ebf45fec90692dd4c59a652da03c78670f757eaa1c9c35577e915
Rev\\pmarks_Rev.json 3f8a30213fe180780ddf3cbb63ac5cd8fa3862a6c0c4f4a981772682921c9a9b
Rev\\web_greek_offset_map.json 95dd4263e5e1703489a4514382374a870361de095a6906899d215865225e8ef5
Rev\\verse_inventory.json fba584719e2e7bf6cad22c627a85d2f8a961074df67c24a71c6f88c6916801dc
Rev\\rev_device_inventory.json 639dc5e5a78310dc93ebaa72c84d3c14d03b3fd1622118871872e4ede9a1e33f
Rev\\rev_web_departures.v1.json 05db336be187e00852f1d40874f7ae4c718dc77388af5e0558b711db373ba6c3
Rev\\tools\\rev_lib.py b1694c0ec9e54a239f1299cdaf09121ecbd5c5f08d604c638ab2baeafc0c2cc7
..\\greek_substrate\\tools\\greek_lib.py a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd
campaign\\REVIEWER_CONTINUATION_CONTRACT.v1.md 4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66
Rev\\tools\\run_validator_suite.py d3c6a7db5e46a0917cd28805b01e1173530781146c1d9bfa98ba4acfdd2ceb62
Rev\\tools\\check_tiling.py 5b602ee2b6e0fe1736a8efce1f692af481afcb089ee68519bee5a6a8eb287fb0
Rev\\tools\\citation_sweep.py 59ab96b7b21ffacedd6d73318b230753cd577ab07c35019199ddfe473e62041b
Rev\\tools\\check_marks.py 7a00a749c010751ebe18b0b679e1e736ba9ebcf541c2fa9949b9df32d542f8be
Rev\\tools\\sweep.py b3cab8e3924f3ead31cefd2a96aa0419b837133a0d1123f6c1b7a7dfe328949c
Rev\\writer_lanes\\_validate_writer_part_rev.py dc3b3004ccb0f15a44ae2c3acf1ca6a574c83ea461f2e4e21ac70349a4b37395
Rev\\phase0_landed\\T1B\\t1_ruling_t1b.json d945457e385f594904dad4b6838f6fd35217e6075334269217cda69648511096
Rev\\phase0_landed\\T3B\\t3_ruling_t3b.json 7c262b4ecd9100e44c8f630527ad2c0267d491127fee4c982df2104ca14aefce
Rev\\phase0_landed\\FXB\\fx_ruling_fxb.json 659596a8e0a7f0c854e8d8e1ec23c5a431eff303a65264cd357aa4f9881b2324"""
ok = 0
bad = []
rows = []
for line in PINS.splitlines():
    rel, want = line.split(" ")
    p = os.path.normpath(os.path.join(SP, rel))
    with open(p, "rb") as f:
        b = f.read()
    got = hashlib.sha256(b).hexdigest()
    if got == want:
        ok += 1
    else:
        bad.append((rel, got))
    if rel.endswith("_rows.jsonl"):
        name = os.path.basename(rel)
        with open(os.path.join(WORK, name), "wb") as g:
            g.write(b)
        rows.append({"path": "Rev/" + rel.split("Rev\\", 1)[1].replace("\\", "/"), "sha256": got,
                     "n_rows": b.count(b"\n"), "cr": b.count(b"\r")})
print("pins", ok, "of", len(PINS.splitlines()), "bad", bad)
with open(os.path.join(WORK, "rows_files.json"), "w", encoding="utf-8", newline="\n") as g:
    json.dump(rows, g, indent=1)
for r in rows:
    print(r["path"], r["n_rows"], r["cr"])
