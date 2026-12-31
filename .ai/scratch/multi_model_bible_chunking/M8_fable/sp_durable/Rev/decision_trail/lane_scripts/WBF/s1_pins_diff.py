import hashlib, json, os, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBF\work"
PINS = [
(r"Rev\review\coverage\WBF\F_1.md","32c19b20ce2d02b24dfd07437b6f8da5a812a6f55b13be0347c217659f6a8be5"),
(r"Rev\review\coverage\WBF\F_2.md","3a56dd1a46208256055a37ee0cd5d3fad5b0370b421144eda701ba14a18682e8"),
(r"Rev\review\coverage\WBF\F_3.md","698f10e723f0d19fc9b15a20830e30b45870bda151f424a53984e186d2289d81"),
(r"Rev\review\coverage\WBF\F_4.md","b14003b2bb38b2fb7ce0bdb969e0f8010ab6e05a1e24dcd903eb7137539c417a"),
(r"Rev\review\coverage\WBF\before.jsonl","e0579f5f5da21390b984d821410324cc778de198a06110e38bcfa3db5fb53d39"),
(r"Rev\review\coverage\WBF\after.jsonl","0b4825527a562ffff84d5ab7cc8fb3743ec6e4f8869cdc894c7088eb4714bc1f"),
(r"Rev\review\coverage\WBF\label_only.v1.json","0e7d2ff5b97612691e9ba457ddde94f01eec1dee3aff25b73d9aac7607da32b4"),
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
data = {}
for rel, want in PINS:
    p = os.path.normpath(os.path.join(SP, rel))
    b = open(p, "rb").read()
    data[rel] = b
    if hashlib.sha256(b).hexdigest() == want: ok += 1
    else: bad.append(rel)
print("pins matched", ok, "of", len(PINS), "mismatch", bad)
if bad: sys.exit(2)
for name in ("before.jsonl", "after.jsonl", "label_only.v1.json"):
    with open(os.path.join(WORK, name), "wb") as f:
        f.write(data["Rev\\review\\coverage\\WBF\\" + name])
B = [json.loads(l) for l in data[r"Rev\review\coverage\WBF\before.jsonl"].decode("utf-8").splitlines() if l.strip()]
A = [json.loads(l) for l in data[r"Rev\review\coverage\WBF\after.jsonl"].decode("utf-8").splitlines() if l.strip()]
L = json.loads(data[r"Rev\review\coverage\WBF\label_only.v1.json"].decode("utf-8"))
print("rows", len(B), len(A))
print("row keys", list(A[0].keys()))
idkey = [k for k in A[0] if "id" in k.lower()]
print("idkeys", idkey)
print("label_only type", type(L).__name__, (list(L.keys()) if isinstance(L, dict) else len(L)))
def show(o, d=0):
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, (dict, list)):
                print(" " * d + k, type(v).__name__, len(v));
                if d < 4: show(v, d + 2)
            else:
                print(" " * d + k, "=", str(v)[:300])
    elif isinstance(o, list) and o:
        print(" " * d + "[0]:"); show(o[0], d + 2)
show(L)
# diff
diffs = []
idx = 0
for b, a in zip(B, A):
    for k in sorted(set(b) | set(a)):
        if b.get(k) != a.get(k):
            if k == "chunk_index_in_book": idx += 1
            else: diffs.append((a.get("chunk_id", a.get("id")), k))
print("ids equal+order", [b.get("chunk_id", b.get("id")) for b in B] == [a.get("chunk_id", a.get("id")) for a in A])
print("field diffs (non-index)", len(diffs), "rows", len(set(d[0] for d in diffs)), "index changes", idx)
from collections import Counter
print(Counter(d[1] for d in diffs))
print("types of differing fields", Counter(type(A[0].get(d[1])).__name__ for d in diffs))
print("sample row field lens", {k: (len(v) if isinstance(v, (str, list, dict)) else v) for k, v in A[0].items()})
