# -*- coding: utf-8 -*-
# PB W8 boss lane: hash every pinned input, copy the rows, print a row summary.
import hashlib, json, sys, io

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
M8 = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W8"

PINS = [
 (SP + r"\Rev\writer_landed\W8\W8_rows.jsonl", "451afa3a3307c50ddd4b36d911d7de9b1012a7a00a8b38c134453c2c8b152481"),
 (SP + r"\Rev\review\landed\lens_L1_W8.json", "bb5c7e2c726d5faa74ca21f77af77f629e79a1d961dc3172cf8efa9f17369947"),
 (SP + r"\Rev\review\landed\lens_L1F_W8.json", "18f04358f40866529f11724497f131e64781facdf4b43167350d9ed6b3260d09"),
 (SP + r"\Rev\review\landed\lens_L2_W8.json", "fe760a1ccf95dffd169ce31864ebbb04a6362e790ae2a00b80de6b196ce4e119"),
 (SP + r"\Rev\review\landed\lens_L2O_W8.json", "f53b5a68fe30bc6f54a1e6dbf092223a5ccd5646f3a5c32873847c7f84c54469"),
 (SP + r"\Rev\review\apply_part_ruling.py", "57105b4f03ced1e69e75042683416d29d075ab4ef249a2cd9533e75f0b8b40d6"),
 (SP + r"\Rev\review\extracts\W8_word_study.v1.jsonl", "080be45bbb44ca679df85cdda651230f16e16e672ca992bff17f3add3f5352af"),
 (SP + r"\Rev\book_strategy_Rev.md", "7902ee4a24f0436bd200117607fee75a76da516f5a27877694ba92dc1fbc5faf"),
 (SP + r"\Rev\strategy_plan_Rev.json", "e343203bfd88f202d2e111f44591dea519e5c78054853522db7c5695d0f6934c"),
 (SP + r"\Rev\tools\TOOLKIT.md", "177b4326a404173cf7c56159a65df0746f8f69d693b7bffd7bb6d851e6c26aba"),
 (SP + r"\Rev\Rev_rp.txt", "fd99547277308430ac12d16823daae05aca70b98c7ae0bc6c26e9ee6f6894319"),
 (SP + r"\Rev\Rev_sbl.txt", "f7dbfab52dd14181e7bc7ecc6344fef4f0cada35e8248510362048dd9626b473"),
 (SP + r"\Rev\Rev_web_clean.txt", "da11ac95555ebf45fec90692dd4c59a652da03c78670f757eaa1c9c35577e915"),
 (SP + r"\Rev\pmarks_Rev.json", "3f8a30213fe180780ddf3cbb63ac5cd8fa3862a6c0c4f4a981772682921c9a9b"),
 (SP + r"\Rev\web_greek_offset_map.json", "95dd4263e5e1703489a4514382374a870361de095a6906899d215865225e8ef5"),
 (SP + r"\Rev\verse_inventory.json", "fba584719e2e7bf6cad22c627a85d2f8a961074df67c24a71c6f88c6916801dc"),
 (SP + r"\Rev\rev_device_inventory.json", "639dc5e5a78310dc93ebaa72c84d3c14d03b3fd1622118871872e4ede9a1e33f"),
 (SP + r"\Rev\rev_web_departures.v1.json", "05db336be187e00852f1d40874f7ae4c718dc77388af5e0558b711db373ba6c3"),
 (SP + r"\Rev\tools\rev_lib.py", "b1694c0ec9e54a239f1299cdaf09121ecbd5c5f08d604c638ab2baeafc0c2cc7"),
 (M8 + r"\greek_substrate\tools\greek_lib.py", "a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd"),
 (SP + r"\campaign\REVIEWER_CONTINUATION_CONTRACT.v1.md", "4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66"),
 (M8 + r"\ERROR_PATTERN_LEDGER.v1.md", "6ce57c251fcb0a14f6fc44c172782933efa0e48250039229c83f2a6a83e5bb3b"),
 (SP + r"\Rev\tools\run_validator_suite.py", "d3c6a7db5e46a0917cd28805b01e1173530781146c1d9bfa98ba4acfdd2ceb62"),
 (SP + r"\Rev\tools\check_tiling.py", "5b602ee2b6e0fe1736a8efce1f692af481afcb089ee68519bee5a6a8eb287fb0"),
 (SP + r"\Rev\tools\citation_sweep.py", "59ab96b7b21ffacedd6d73318b230753cd577ab07c35019199ddfe473e62041b"),
 (SP + r"\Rev\tools\check_marks.py", "7a00a749c010751ebe18b0b679e1e736ba9ebcf541c2fa9949b9df32d542f8be"),
 (SP + r"\Rev\tools\sweep.py", "b3cab8e3924f3ead31cefd2a96aa0419b837133a0d1123f6c1b7a7dfe328949c"),
 (SP + r"\Rev\writer_lanes\_validate_writer_part_rev.py", "dc3b3004ccb0f15a44ae2c3acf1ca6a574c83ea461f2e4e21ac70349a4b37395"),
 (SP + r"\Rev\phase0_landed\T1B\t1_ruling_t1b.json", "d945457e385f594904dad4b6838f6fd35217e6075334269217cda69648511096"),
 (SP + r"\Rev\phase0_landed\T3B\t3_ruling_t3b.json", "7c262b4ecd9100e44c8f630527ad2c0267d491127fee4c982df2104ca14aefce"),
 (SP + r"\Rev\phase0_landed\FXB\fx_ruling_fxb.json", "659596a8e0a7f0c854e8d8e1ec23c5a431eff303a65264cd357aa4f9881b2324"),
]

def sha(path):
    h = hashlib.sha256()
    n = 0
    with open(path, "rb") as f:
        while True:
            b = f.read(1 << 20)
            if not b:
                break
            h.update(b)
            n += len(b)
    return h.hexdigest(), n

ok = 0
bad = []
sizes = {}
for p, want in PINS:
    got, n = sha(p)
    sizes[p] = n
    if got == want:
        ok += 1
    else:
        bad.append((p, want, got))
print("pins matched: %d of %d" % (ok, len(PINS)))
for b in bad:
    print("MISMATCH", b)
for p, _ in PINS[:5]:
    print("size", p.split("\\")[-1], sizes[p])
if bad:
    sys.exit(2)

# private copy of the rows (bytes)
src = PINS[0][0]
dst = OUT + r"\work\W8_rows.jsonl"
with open(src, "rb") as f:
    data = f.read()
with open(dst, "wb") as f:
    f.write(data)
print("copied rows:", len(data), "bytes; CR bytes:", data.count(b"\r"), "; sha", hashlib.sha256(data).hexdigest())

rows = [json.loads(l) for l in data.decode("utf-8").split("\n") if l.strip()]
print("rows:", len(rows))
for r in rows:
    print("---", r.get("row_id") or r.get("id"), "|", r.get("span"), "|", r.get("unit_type"), "|", r.get("parent"), "|", r.get("confidence"))
    print("   fields:", {k: (len(v) if isinstance(v, (str, list, dict)) else v) for k, v in r.items()})

# lens top-level shapes
for p, _ in PINS[1:5]:
    with open(p, "r", encoding="utf-8") as f:
        d = json.load(f)
    print("=== lens", p.split("\\")[-1], "keys:", {k: (len(v) if isinstance(v, (str, list, dict)) else v) for k, v in d.items()})
