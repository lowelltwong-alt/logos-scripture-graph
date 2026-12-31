import hashlib, json, shutil, os
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
M8 = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_PBRW4B\work"
P = r"Rev\review\coverage\makeup_W4B" + "\\"
pins = [
 (P+"W4_007_a_row.md","f0edb3ba76613c78e9d8c40f399b01f1e65a25bd7ee66c1c73c671d2aa7645cd"),
 (P+"W4_007_b_reviews.md","987afa47a96a539ba7570d2430e502f6a68d860c0535449e77d091ad489b1fd7"),
 (P+"W4_008_a_row.md","37d1d0753b91a0589f43762f59385a784215e2dc3d627567b64f3928662101a1"),
 (P+"W4_008_b_reviews.md","3e62a87a9617aebc29c53e328dd845d1e06725299751034723895c9741776901"),
 (P+"W4_009_a_row.md","3095ae0c2d33ebcbc9b94815ba6aba90b919988cb8050714a18f290ec16c0448"),
 (P+"W4_009_b_reviews.md","be655222d870fe03961e8ea46d10aaf6d149a7ccad93a872c6c2e987c6ffe039"),
 (P+"W4_010_a_row.md","05e4242baa650421e2f5e041c9182fffcefd3a7230f4866c5e5f0a0bb5efd2d6"),
 (P+"W4_010_b_reviews.md","fdec8c30168b8ec2e2f382a115b024ac92ff890f2d71a662e5878592d2f997bc"),
 (P+"W4_011_a_row.md","f9dde32b6fbfad0b35dbbb9ed95b1b8ed59f82aa4e9e3d1f77d02daa8c4aa385"),
 (P+"W4_011_b_reviews.md","98e92e1983bb1ae23881ba609ff4c4d4011efd04ab8991183d46da73f52fe85b"),
 (P+"Z1_neighbour_8_6.md","3773237bca660c57cd4aa4733a00d24d2cbfc63349c0b406ec321de7d3a8e49c"),
 (P+"Z2_plan_questions.md","be1255f29c054411967e3939a88577b3923150a196c802cd9672d51c245e45f7"),
 (P+"Z3_rest_of_reviews_W4.md","eff5993cf45ad824c5aaf12d89f4a009cee2b18d8d791d46ca528e870bf4fc1b"),
 (r"Rev\writer_landed\W4\W4_rows.jsonl","00a16dc98635cc5c64ccc4b17c69717d4625e936f08f47db5d4b9041a6237a09"),
 (r"Rev\review\landed\lens_L1_W4.json","01db92bdc2a41d17719d01180e3ec579590e59fe6b3b0f5ace3707a07041e8a0"),
 (r"Rev\review\landed\lens_L1F_W4.json","a185855729df9c755e64f0d1e78420ce16348e3ab27bd4919a1dad590751f39c"),
 (r"Rev\review\landed\lens_L2_W4.json","f41799a3d8bacadb24b8e8930bf1b32a8d36e1f4d6751337b12f92849d669b4d"),
 (r"Rev\review\landed\lens_L2O_W4.json","7d226460b902682c44bdd40dfd4a1d757e1de3e5f53ba6b4cca1e7e5da1f4da0"),
 (r"Rev\review\extracts\W4_word_study.v1.jsonl","852098bd905fc08b30e25bddc94ebfe98af26d93368635864417ad0fedbcddd4"),
 (r"Rev\review\apply_part_ruling.py","57105b4f03ced1e69e75042683416d29d075ab4ef249a2cd9533e75f0b8b40d6"),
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
ok = 0; bad = []
for rel, want in pins:
    p = os.path.normpath(os.path.join(SP, rel))
    try:
        got = hashlib.sha256(open(p, "rb").read()).hexdigest()
    except Exception as e:
        got = "ERR " + repr(e)
    if got == want: ok += 1
    else: bad.append((rel, got))
print("pins", len(pins), "matched", ok, "bad", bad)
# private copy of rows
src = os.path.join(SP, r"Rev\writer_landed\W4\W4_rows.jsonl")
dst = os.path.join(OUT, "W4_rows.jsonl")
shutil.copyfile(src, dst)
rows = [json.loads(l) for l in open(dst, encoding="utf-8").read().split("\n") if l.strip()]
print("rows", len(rows), [(r.get("row_id") or r.get("id"), r.get("span")) for r in rows])
print("keys", sorted(rows[6].keys()))
# verse lines for 6:17..8:7 : report file format only (first 60 chars of one line, ascii-safe repr of prefix)
for f in ("Rev_rp.txt", "Rev_sbl.txt", "Rev_web_clean.txt"):
    L = open(os.path.join(SP, "Rev", f), encoding="utf-8").read().split("\n")
    print(f, "lines", len(L), "first-line prefix", ascii(L[0][:25]))
pm = json.load(open(os.path.join(SP, r"Rev\pmarks_Rev.json"), encoding="utf-8"))
print("pmarks keys", {k: (type(v).__name__, (len(v) if hasattr(v, "__len__") else v)) for k, v in pm.items()})
