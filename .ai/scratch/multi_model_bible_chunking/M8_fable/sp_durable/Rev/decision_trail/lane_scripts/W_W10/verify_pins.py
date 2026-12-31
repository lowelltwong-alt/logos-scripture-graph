import hashlib, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
UP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable"
PINS = [
 (SP + r"\Rev\tools\TOOLKIT.md", "177b4326a404173cf7c56159a65df0746f8f69d693b7bffd7bb6d851e6c26aba"),
 (SP + r"\Rev\book_strategy_Rev.md", "7902ee4a24f0436bd200117607fee75a76da516f5a27877694ba92dc1fbc5faf"),
 (SP + r"\Rev\strategy_plan_Rev.json", "e343203bfd88f202d2e111f44591dea519e5c78054853522db7c5695d0f6934c"),
 (SP + r"\Rev\Rev_rp.txt", "fd99547277308430ac12d16823daae05aca70b98c7ae0bc6c26e9ee6f6894319"),
 (SP + r"\Rev\Rev_sbl.txt", "f7dbfab52dd14181e7bc7ecc6344fef4f0cada35e8248510362048dd9626b473"),
 (SP + r"\Rev\Rev_web_clean.txt", "da11ac95555ebf45fec90692dd4c59a652da03c78670f757eaa1c9c35577e915"),
 (SP + r"\Rev\verse_inventory.json", "fba584719e2e7bf6cad22c627a85d2f8a961074df67c24a71c6f88c6916801dc"),
 (SP + r"\Rev\web_greek_verse_check.json", "e20856aaf02defbdfe20ad5f07a8ccaea81a332411de4786f50522c43b14e3fc"),
 (SP + r"\Rev\web_greek_offset_map.json", "95dd4263e5e1703489a4514382374a870361de095a6906899d215865225e8ef5"),
 (SP + r"\Rev\pmarks_Rev.json", "3f8a30213fe180780ddf3cbb63ac5cd8fa3862a6c0c4f4a981772682921c9a9b"),
 (SP + r"\Rev\rev_device_inventory.json", "639dc5e5a78310dc93ebaa72c84d3c14d03b3fd1622118871872e4ede9a1e33f"),
 (SP + r"\Rev\rev_web_departures.v1.json", "05db336be187e00852f1d40874f7ae4c718dc77388af5e0558b711db373ba6c3"),
 (SP + r"\Rev\phase0_landed\SB\strategy_ruling_sb.json", "0bc8b385c4c94984998b7a7223700d84f7fe6489a023b25f61efadc7ff19875a"),
 (SP + r"\Rev\phase0_landed\T1B\t1_ruling_t1b.json", "d945457e385f594904dad4b6838f6fd35217e6075334269217cda69648511096"),
 (SP + r"\Rev\phase0_landed\T3B\t3_ruling_t3b.json", "7c262b4ecd9100e44c8f630527ad2c0267d491127fee4c982df2104ca14aefce"),
 (SP + r"\Rev\phase0_landed\FXB\fx_ruling_fxb.json", "659596a8e0a7f0c854e8d8e1ec23c5a431eff303a65264cd357aa4f9881b2324"),
 (SP + r"\Rev\tools\rev_lib.py", "b1694c0ec9e54a239f1299cdaf09121ecbd5c5f08d604c638ab2baeafc0c2cc7"),
 (UP + r"\greek_substrate\tools\greek_lib.py", "a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd"),
 (SP + r"\Rev\tools\check_tiling.py", "5b602ee2b6e0fe1736a8efce1f692af481afcb089ee68519bee5a6a8eb287fb0"),
 (SP + r"\Rev\tools\run_validator_suite.py", "d3c6a7db5e46a0917cd28805b01e1173530781146c1d9bfa98ba4acfdd2ceb62"),
 (SP + r"\Rev\tools\citation_sweep.py", "59ab96b7b21ffacedd6d73318b230753cd577ab07c35019199ddfe473e62041b"),
 (SP + r"\Rev\tools\normalize_greek_in_json.py", "c77b97343afc07f801e37c714ab5e2bced983505f0240e457f411157a20c151e"),
 (SP + r"\Rev\tools\check_web_quotes.py", "2a39c506a676a984f49ee48dc31318554707fe7cc7312c7afb37e36a79f35492"),
 (SP + r"\Rev\tools\check_refs_mirror.py", "675cb186054543809b4561547de7965af87ed93645f6d032c9207715965e04d1"),
 (SP + r"\Rev\tools\check_marks.py", "7a00a749c010751ebe18b0b679e1e736ba9ebcf541c2fa9949b9df32d542f8be"),
 (SP + r"\Rev\tools\check_universals.py", "408b4680b85c9ad8ec4c738c1f913d0624d2a9d5db303d6fcaa217e3375373f4"),
 (SP + r"\Rev\tools\ngram7.py", "c5f78a9b5ab8306c82d7834a2ae2f90db20dc7893d28bb47aaff3f32404ffcd0"),
 (SP + r"\Rev\tools\cap_sweep.py", "061f23278a2b16199c1a83ada809a85c0647fb145078c7cc6d4235f5c2898a4e"),
 (SP + r"\Rev\tools\check_register.py", "33e401a0c1def10155d931f8994e36bce27175512c325dcaaf161ff3e62800f0"),
 (SP + r"\Rev\tools\check_role_tokens.py", "6e2108d55c143381e4dc1d02e046e540727398647034b3231dffbfffb56fe626"),
 (SP + r"\Rev\tools\check_placeholders.py", "0a128cb8ea127433ca8955e95e63d24a5b4577d61d1f46788d07bbfabd919431"),
 (SP + r"\Rev\writer_lanes\_validate_writer_part_rev.py", "dc3b3004ccb0f15a44ae2c3acf1ca6a574c83ea461f2e4e21ac70349a4b37395"),
 (SP + r"\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md", "4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66"),
 (UP + r"\ERROR_PATTERN_LEDGER.v1.md", "ef2eb25d18b9c3a61f1168d202c5f70426cc2ffbd4e38c02455f749a24459a2c"),
]
bad = 0
for p, d in PINS:
    b = open(p, "rb").read()
    h = hashlib.sha256(b).hexdigest()
    ok = h == d
    if not ok:
        hl = hashlib.sha256(b.replace(b"\r\n", b"\n")).hexdigest()
        print("MISMATCH", p, h, "lf:", hl, "lf_match" if hl == d else "")
        bad += 1
print("pins", len(PINS), "mismatch", bad)
