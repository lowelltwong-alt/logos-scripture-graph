import hashlib, json, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_PBRW2\work"
PINS = [
("Rev/review/coverage/makeup_W2/W2_003_a_row.md","56ada478366611b9dc822e76971c85860f3b1f1cb077bc4f4fa31ca265818b36"),
("Rev/review/coverage/makeup_W2/W2_003_b_reviews.md","cc40b951fd406b2e0f660aa66c6c8aa6525096fbc2e9f051e78273595df8891e"),
("Rev/review/coverage/makeup_W2/W2_006_a_row.md","86ab4aa1abb54570830c5c20bb76510c57ead13c9e6be469ff95a02bcbf707d9"),
("Rev/review/coverage/makeup_W2/W2_006_b_reviews.md","02979c63445c6174f86fb953aa5f46874ea900b28ab53d3bedfb57c82d30950d"),
("Rev/review/coverage/makeup_W2/W2_007_a_row.md","58130db6ae156823d706a0ad649b127b34a08dc59f5cc5c709efa5b9418f3199"),
("Rev/review/coverage/makeup_W2/W2_007_b_reviews.md","4e1399a705a9a72bdc7962a8c060600c66f9e126203bb88e66e633081d4972ae"),
("Rev/writer_landed/W2/W2_rows.jsonl","e0df9368edd03594eeaffa26d6cc305d6b027774ecf28995341ff390e8b53526"),
("Rev/review/landed/lens_L1_W2.json","15303e9afeed696368ed96e22a2b5980a626f067f9ee883b7d00120f1245a54b"),
("Rev/review/landed/lens_L1F_W2.json","20513f65d29a42d9dbc871b6ceec91ee51e7c7beed9dfd79e00cdc1f99b55c26"),
("Rev/review/landed/lens_L2_W2.json","8b3010e24444b8e0b967b61267ed52555496cd511b86126f79080f1d21ab3028"),
("Rev/review/landed/lens_L2O_W2.json","6952f8593e333390501d14220dd0509c9e589df5d1773f29410a2add99404009"),
("Rev/review/extracts/W2_word_study.v1.jsonl","e92f3e6f8a8e562b1f6e473f26c9a5530d0665aa5d5eded2c312f6c080670922"),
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
for rel, want in PINS:
    p = SP + "\\" + rel.replace("/", "\\")
    b = open(p, "rb").read()
    got = hashlib.sha256(b).hexdigest()
    if got == want:
        ok += 1
    else:
        bad.append((rel, got))
    if rel.endswith("W2_rows.jsonl") and got == want:
        open(OUT + r"\W2_rows.jsonl", "wb").write(b)
print("pins", len(PINS), "matched", ok, "bad", bad)
