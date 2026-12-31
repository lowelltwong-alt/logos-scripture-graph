import hashlib, json, os, sys, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
M8 = os.path.dirname(SP)
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W6\work"
PINS = [
 (r"Rev\writer_landed\W6\W6_rows.jsonl","f2944f2b2be126482381681f97274ef23845adbd7b189ac6e1b22cc899707936"),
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
 (r"..\ERROR_PATTERN_LEDGER.v1.md","ef2eb25d18b9c3a61f1168d202c5f70426cc2ffbd4e38c02455f749a24459a2c"),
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
ok = 0; bad = []; sizes = {}
for rel, want in PINS:
    p = os.path.normpath(os.path.join(SP, rel))
    b = open(p, "rb").read()
    sizes[rel] = len(b)
    if hashlib.sha256(b).hexdigest() == want: ok += 1
    else: bad.append(rel)
    if rel.endswith("W6_rows.jsonl"):
        open(os.path.join(WORK, "W6_rows.jsonl"), "wb").write(b)
        rows = [json.loads(l) for l in b.decode("utf-8").splitlines() if l.strip()]
print("pins ok", ok, "of", len(PINS), "bad", bad)
print("sizes", {k.split("\\")[-1]: v for k, v in sizes.items()})
print("rows", len(rows), "CR in rows file", b"\r" in open(os.path.join(WORK, "W6_rows.jsonl"), "rb").read())
# readable dump of rows
out = []
for r in rows:
    out.append("=" * 30 + " " + str(r.get("decision_id")))
    for k, v in r.items():
        out.append("## " + k + ": " + (v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)))
open(os.path.join(WORK, "rows_dump.txt"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("fields", list(rows[0].keys()))
print("dump chars", sum(len(x) for x in out))
# toolkit headings
tk = open(os.path.join(SP, r"Rev\tools\TOOLKIT.md"), encoding="utf-8").read().splitlines()
for i, l in enumerate(tk, 1):
    if l.startswith("#"): print(i, l[:90])
for name in ("T1B\\t1_ruling_t1b.json:writer_brief_rules", "T3B\\t3_ruling_t3b.json:writer_brief_bindings", "FXB\\fx_ruling_fxb.json:writer_brief_bindings"):
    f, k = name.split(":")
    d = json.load(open(os.path.join(SP, "Rev\\phase0_landed", f), encoding="utf-8"))[k]
    open(os.path.join(WORK, "ruling_" + f[:3] + ".txt"), "w", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=1))
    print(name, "chars", len(json.dumps(d, ensure_ascii=False)))
