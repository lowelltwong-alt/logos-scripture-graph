# L1F W7 setup: verify pins, copy rows, print structure summaries. Read-only on SP.
import hashlib, json, os, re, sys

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
M8 = os.path.dirname(SP)
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W7"
WORK = os.path.join(OUT, "work")

PINS = [
    (r"Rev\writer_landed\W7\W7_rows.jsonl", "bd314dc22277ad7b6bb473d59c0770ccec19f0fe8fc70174e36b97c5dbc5a629"),
    (r"Rev\review\extracts\W7_word_study.v1.jsonl", "913f028f8458f9a795e4d81f3544b579511c3fa71ecc034c8051097ce44e5b88"),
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
    (r"..\ERROR_PATTERN_LEDGER.v1.md", "0dce5c9798725f9200255667edc4e396664d3aa3fbce7eab573a82f6070ffdc4"),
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


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main():
    ok = 0
    bad = []
    rec = {}
    for rel, want in PINS:
        p = os.path.normpath(os.path.join(SP, rel))
        got = sha(p)
        rec[rel.replace("\\", "/")] = {"sha256": got, "match": got == want, "bytes": os.path.getsize(p)}
        if got == want:
            ok += 1
        else:
            bad.append((rel, got))
    print("PINS matched", ok, "of", len(PINS), "mismatch:", bad)
    with open(os.path.join(WORK, "pins_record.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(rec, f, ensure_ascii=False, indent=1)
    if bad:
        sys.exit(2)
    # private copy of rows
    src = os.path.join(SP, r"Rev\writer_landed\W7\W7_rows.jsonl")
    dst = os.path.join(WORK, "W7_rows.jsonl")
    with open(src, "rb") as f:
        data = f.read()
    with open(dst, "wb") as f:
        f.write(data)
    print("copy sha", sha(dst), "bytes", len(data), "CR bytes", data.count(b"\r"))
    rows = [json.loads(l) for l in data.decode("utf-8").split("\n") if l.strip()]
    print("rows", len(rows))
    keys = list(rows[0].keys())
    print("fields", len(keys), keys)
    for r in rows:
        if list(r.keys()) != keys:
            print("KEY DIFF", r.get("decision_id"), sorted(set(r.keys()) ^ set(keys)))
    for r in rows:
        small = {k: v for k, v in r.items() if not isinstance(v, str) or len(v) <= 90}
        big = {k: len(v) for k, v in r.items() if isinstance(v, str) and len(v) > 90}
        print("ROW", json.dumps(small, ensure_ascii=False))
        print("   LEN", json.dumps(big))
    # TOOLKIT headings
    with open(os.path.join(SP, r"Rev\tools\TOOLKIT.md"), encoding="utf-8") as f:
        tl = f.read().split("\n")
    print("TOOLKIT lines", len(tl))
    for i, l in enumerate(tl, 1):
        if l.startswith("#"):
            print("  TK", i, l[:110])
    # rev_lib defs
    with open(os.path.join(SP, r"Rev\tools\rev_lib.py"), encoding="utf-8") as f:
        rl = f.read().split("\n")
    print("rev_lib lines", len(rl))
    for i, l in enumerate(rl, 1):
        if re.match(r"(def |class |[A-Z_]{3,}\s*=)", l):
            print("  RL", i, l[:120])
    # strategy headings
    with open(os.path.join(SP, r"Rev\book_strategy_Rev.md"), encoding="utf-8") as f:
        sl = f.read().split("\n")
    print("strategy lines", len(sl))
    for i, l in enumerate(sl, 1):
        if l.startswith("#"):
            print("  ST", i, l[:110])
    # json top-level shapes
    for rel in [r"Rev\pmarks_Rev.json", r"Rev\rev_device_inventory.json", r"Rev\rev_web_departures.v1.json",
                r"Rev\strategy_plan_Rev.json", r"Rev\web_greek_offset_map.json", r"Rev\verse_inventory.json"]:
        with open(os.path.join(SP, rel), encoding="utf-8") as f:
            j = json.load(f)
        if isinstance(j, dict):
            desc = {k: (type(v).__name__ + ":" + str(len(v)) if hasattr(v, "__len__") and not isinstance(v, str) else (v if not isinstance(v, str) else v[:60])) for k, v in j.items()}
        else:
            desc = type(j).__name__ + ":" + str(len(j))
        print("JSON", rel, json.dumps(desc, ensure_ascii=False)[:900])


main()
