# PB2 W3: hash every pinned input, copy the rows to work, dump rows readable.
import hashlib, json, os, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
M8 = os.path.dirname(SP)
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB2_W3"
W = os.path.join(OUT, "work")
PINS = [
 (r"Rev\writer_landed\W3\W3_rows_fx1.jsonl", "7bf4be57018fda4b4d387d0cd7ee57278ca0360699f0187aa1b4d427175f8e69"),
 (r"Rev\writer_landed\W3\W3_rows.jsonl", "026d5f8865e28e02c89b8eddc38308326c2cc8df827d373447a05a98fd77ad32"),
 (r"Rev\review\landed\fixup_W3_changes.json", "87c55c81fd92933afe3e54a9158f5cc16c52ddee5135ce12a716d72f38ef8508"),
 (r"Rev\review\landed\ruling_PB_W3.json", "3678a9faac56b1c6d8a8a595395f7c0d1af93b8ba997d138cdbee1cfd35dc56c"),
 (r"Rev\review\landed\lens_L1_W3.json", "160f731f007a1e987343262b9c67a3a1cf60a9f478a456108aae11f9b1ae5894"),
 (r"Rev\review\landed\lens_L1F_W3.json", "5c6daece5a8bafb7a3fa9c926b489cf468df7d8d35f572a2304107494070ac6e"),
 (r"Rev\review\landed\lens_L2_W3.json", "f097e19ead52d479a1c3d100c9298c2b3c991b5e4e47bfaae756bbc84bb273d1"),
 (r"Rev\review\landed\lens_L2O_W3.json", "902ee01e4f397b3544cdb817c1b7a0fce212894113d8ccd500ca4c241c56a502"),
 (r"Rev\review\apply_part_ruling.py", "57105b4f03ced1e69e75042683416d29d075ab4ef249a2cd9533e75f0b8b40d6"),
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
ok = 0; bad = []
rec = {}
for rel, want in PINS:
    p = os.path.normpath(os.path.join(SP, rel))
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    got = h.hexdigest()
    rec[rel] = got
    if got == want: ok += 1
    else: bad.append((rel, got))
print("pins", len(PINS), "matched", ok, "mismatch", bad)
with open(os.path.join(W, "pin_digests.json"), "wb") as f:
    f.write(json.dumps(rec, indent=1).encode("utf-8"))
if bad: sys.exit(2)
for name in ("W3_rows_fx1.jsonl", "W3_rows.jsonl"):
    src = os.path.join(SP, r"Rev\writer_landed\W3", name)
    data = open(src, "rb").read()
    with open(os.path.join(W, name), "wb") as f: f.write(data)
    print(name, len(data), "CR", data.count(b"\r"), "lines", data.count(b"\n"))
# readable dump of the fx1 rows
out = []
for line in open(os.path.join(W, "W3_rows_fx1.jsonl"), encoding="utf-8"):
    r = json.loads(line)
    out.append("=" * 20 + " " + str(r.get("row_id") or r.get("chunk_id")))
    for k, v in r.items():
        if isinstance(v, list):
            out.append("## %s [list %d]" % (k, len(v)))
            for i, x in enumerate(v):
                out.append("  [%d] %s" % (i, x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)))
        elif isinstance(v, dict):
            out.append("## %s %s" % (k, json.dumps(v, ensure_ascii=False)))
        else:
            out.append("## %s: %s" % (k, v))
with open(os.path.join(W, "rows_fx1_readable.txt"), "wb") as f:
    f.write("\n".join(out).encode("utf-8"))
print("readable bytes", len("\n".join(out).encode("utf-8")))
for n in ("lens_L1_W3.json", "lens_L1F_W3.json", "lens_L2_W3.json", "lens_L2O_W3.json", "fixup_W3_changes.json", "ruling_PB_W3.json"):
    print(n, os.path.getsize(os.path.join(SP, r"Rev\review\landed", n)))
