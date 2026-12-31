# L1F W3 lane script 1: pin digests, private copy of rows, pretty dump for reading.
import hashlib, json, sys, re

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
M8 = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W3"
WORK = OUT + "\\work"

PINS = [
    (SP + r"\Rev\writer_landed\W3\W3_rows.jsonl", "026d5f8865e28e02c89b8eddc38308326c2cc8df827d373447a05a98fd77ad32"),
    (SP + r"\Rev\review\extracts\W3_word_study.v1.jsonl", "15e01400ddea2fdf4f78d51c4d2a9fb7395a826f0d4186ed00cef4e3ebb966e8"),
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
    (M8 + r"\ERROR_PATTERN_LEDGER.v1.md", "0dce5c9798725f9200255667edc4e396664d3aa3fbce7eab573a82f6070ffdc4"),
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
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

ok = 0
bad = []
pinrec = []
for p, d in PINS:
    got = sha(p)
    pinrec.append({"path": p, "expected": d, "got": got, "match": got == d})
    if got == d:
        ok += 1
    else:
        bad.append((p, d, got))
print("pins:", len(PINS), "matched:", ok, "mismatched:", len(bad))
for b in bad:
    print("MISMATCH", b)
with open(WORK + "\\pin_digests.json", "w", encoding="utf-8", newline="\n") as f:
    json.dump(pinrec, f, ensure_ascii=False, indent=1)
if bad:
    sys.exit(2)

# private copy of the rows
raw = open(PINS[0][0], "rb").read()
with open(WORK + "\\W3_rows.jsonl", "wb") as f:
    f.write(raw)
print("copy sha:", sha(WORK + "\\W3_rows.jsonl"), "bytes:", len(raw), "CR bytes:", raw.count(b"\r"))

rows = [json.loads(l) for l in raw.decode("utf-8").split("\n") if l.strip()]
print("rows:", len(rows))
with open(WORK + "\\rows_pretty.txt", "w", encoding="utf-8", newline="\n") as f:
    for r in rows:
        f.write("=" * 30 + " ROW\n")
        for k, v in r.items():
            if isinstance(v, str):
                f.write("## %s (str, %d chars)\n%s\n" % (k, len(v), v))
            else:
                f.write("## %s (%s)\n%s\n" % (k, type(v).__name__, json.dumps(v, ensure_ascii=False, indent=1)))
for r in rows:
    print({k: (len(v) if isinstance(v, (str, list, dict)) else v) for k, v in r.items()})

# headings of TOOLKIT.md and the strategy, with line numbers
for p in (SP + r"\Rev\tools\TOOLKIT.md", SP + r"\Rev\book_strategy_Rev.md"):
    lines = open(p, encoding="utf-8").read().split("\n")
    print("--", p.rsplit("\\", 1)[1], "lines:", len(lines))
    for i, l in enumerate(lines, 1):
        if l.startswith("#"):
            print("  %d: %s" % (i, l[:110]))
