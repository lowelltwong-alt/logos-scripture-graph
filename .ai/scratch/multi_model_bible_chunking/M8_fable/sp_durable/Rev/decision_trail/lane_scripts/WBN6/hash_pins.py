import hashlib, json, sys, io
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBN6\work"
PINS = """Rev\\review\\coverage\\WBN6\\W6_001_1_row_and_notes.md 2619fa962f180df4819c8298e82feacf8dce0b337b19293cea6600d74dcaa13c
Rev\\review\\coverage\\WBN6\\W6_001_2_first_ruling.md 82139080cb492faa69b6efb6d26f03c0c5d37c216188652228855fff71e1d040
Rev\\review\\coverage\\WBN6\\W6_002_1_row_and_notes.md 6736f4a2b5c15859a179bf880f0769dff62e63727be9986703a5125468737ebc
Rev\\review\\coverage\\WBN6\\W6_002_2_first_ruling.md 7c69773d5da3eac85af20325839bdbc15cd4f3bbe96212020fcc7385a5542826
Rev\\review\\coverage\\WBN6\\W6_003_1_row_and_notes.md 401edb722ad18cc6a8d75ec4a6afe8a72ff44d56e83da3892bc9726b31bd4a71
Rev\\review\\coverage\\WBN6\\W6_003_2_first_ruling.md ee009884c42f801e4ae0bde09846801f36c5ab18359525d7744413a6b54d120b
Rev\\review\\coverage\\WBN6\\W6_004_1_row_and_notes.md 5b7fc5cc1278058419aa28342f875ee6220f334c40374d622464103b075b9ae1
Rev\\review\\coverage\\WBN6\\W6_004_2_first_ruling.md 086088ecac75698504d17a70ab0015c750542e1019f84f763ecfe0fc41e69e1f
Rev\\review\\coverage\\WBN6\\W6_005_1_row_and_notes.md c4ae52e7ea4e38e5f6e98f1b393cf5e9b524a79ca0642088a59ecbd521d20289
Rev\\review\\coverage\\WBN6\\W6_005_2_first_ruling.md 1655a021d5052c92bb9c2873d7def1931b481b9c281974f8fd360792949a5eef
Rev\\review\\coverage\\WBN6\\W6_006_1_row_and_notes.md f45527b56807a97c086e241f8f044c417f3bc48de9e6120587abc964fdda144f
Rev\\review\\coverage\\WBN6\\W6_006_2_first_ruling.md 4b9c9dca67019bab0ae234cca1548e91f82d5fbf1371341c007dff498c862b2c
Rev\\review\\coverage\\WBN6\\W6_007_1_row_and_notes.md 174b4e6a6c1ba4ac430676459d96095cafd6a8b60978d912fd4782def1802199
Rev\\review\\coverage\\WBN6\\W6_007_2_first_ruling.md 2ae35b4139d5af12897118243249eaeed342d5c880153cc83c22d5edc1ac9910
Rev\\review\\accepted\\W6_rows.jsonl a919780dba130dfe849da76ca2c12917888c71b087dde9b0b10c5c9826a27de2
Rev\\review\\landed\\lens_L1_W6.json 793e1e0f1ed4ade3fcc9764901bce7f1bc282d14471e07c2b4b9318346f3c652
Rev\\review\\landed\\lens_L1F_W6.json 5d61562ca62176ee6294826f36e1a46d882b9d1e12d310e0e23ca5da5768d445
Rev\\review\\landed\\lens_L2_W6.json 63121e11b0f54753540c9a73cac5ec6ecaf1bbd7a3ef0fd74031cedb92a5cf1b
Rev\\review\\landed\\lens_L2O_W6.json 4af6aadd97502b1a1734c384d6eb4d1a5ed8315baeec2d0c4c7804ac4cea0ba3
Rev\\review\\extracts\\W6_word_study.v1.jsonl 77574fd2b30032f40c118ede7939f789695c01880cf44fc3f3622390eb12f4ed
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
res = {}
for line in PINS.splitlines():
    rel, want = line.split(" ")
    p = SP + "\\" + rel
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    got = h.hexdigest()
    res[rel] = got
    if got == want:
        ok += 1
    else:
        bad.append((rel, want, got))
with open(OUT + "\\pins_hashed.json", "w", encoding="utf-8", newline="\n") as f:
    json.dump(res, f, indent=1)
print("pins", len(res), "matched", ok, "mismatch", len(bad))
for b in bad:
    print("MISMATCH", b)
# private copy of accepted rows
src = SP + "\\Rev\\review\\accepted\\W6_rows.jsonl"
data = open(src, "rb").read()
open(OUT + "\\W6_rows.jsonl", "wb").write(data)
rows = [json.loads(l) for l in data.decode("utf-8").splitlines() if l.strip()]
print("rows", len(rows), "CR bytes", data.count(b"\r"))
for r in rows:
    print(r.get("row_id") or r.get("id"), r.get("span"), r.get("unit_type"), r.get("confidence"), sorted(r.keys()) if r is rows[0] else "")
