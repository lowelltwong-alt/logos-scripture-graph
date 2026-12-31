# Lane L1F W2 setup: pin check, private copy of the rows, wrapped dump, input shapes.
import hashlib
import json
import os
import re
import textwrap

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
M8 = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W2"
WORK = OUT + "\\work"

PINS = [
    (SP + r"\Rev\writer_landed\W2\W2_rows.jsonl", "e0df9368edd03594eeaffa26d6cc305d6b027774ecf28995341ff390e8b53526"),
    (SP + r"\Rev\review\extracts\W2_word_study.v1.jsonl", "e92f3e6f8a8e562b1f6e473f26c9a5530d0665aa5d5eded2c312f6c080670922"),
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
    n = 0
    with open(path, "rb") as f:
        while True:
            b = f.read(1 << 20)
            if not b:
                break
            h.update(b)
            n += len(b)
    return h.hexdigest(), n


def shape(v, depth=0, maxdepth=2):
    if isinstance(v, dict):
        if depth >= maxdepth:
            return "dict(%d keys: %s)" % (len(v), ",".join(list(v.keys())[:14]))
        return {k: shape(x, depth + 1, maxdepth) for k, x in list(v.items())[:40]}
    if isinstance(v, list):
        if not v:
            return "list(0)"
        return "list(%d) first=%s" % (len(v), json.dumps(shape(v[0], depth + 1, maxdepth), ensure_ascii=False)[:260])
    s = json.dumps(v, ensure_ascii=False)
    return s if len(s) < 120 else s[:117] + "..."


record = []
bad = []
for path, want in PINS:
    got, n = sha(path)
    record.append({"path": path, "want": want, "got": got, "bytes": n, "match": got == want})
    if got != want:
        bad.append(path)
with open(WORK + "\\pin_check.json", "w", encoding="utf-8", newline="\n") as f:
    json.dump(record, f, ensure_ascii=False, indent=1)
    f.write("\n")
print("PINS matched %d of %d; mismatches: %s" % (sum(1 for r in record if r["match"]), len(record), bad))
for r in record:
    print("  %9d  %s" % (r["bytes"], r["path"].split("\\")[-1]))
if bad:
    raise SystemExit("HARD STOP: pin mismatch")

# private copy of the rows
src = PINS[0][0]
dst = WORK + "\\W2_rows.jsonl"
with open(src, "rb") as f:
    raw = f.read()
with open(dst, "wb") as f:
    f.write(raw)
print("copy sha256", sha(dst)[0], "CR bytes", raw.count(b"\r"), "lines", raw.count(b"\n"))

rows = [json.loads(x) for x in raw.decode("utf-8").split("\n") if x.strip()]
print("rows", len(rows), "fields(%d):" % len(rows[0]), list(rows[0].keys()))
for r in rows:
    same = list(r.keys()) == list(rows[0].keys())
    print("  ", r.get("decision_id"), r.get("span"), r.get("parent_id", r.get("parent")), r.get("unit_type"), r.get("confidence"), "keys_same=%s" % same,
          "len=%d" % len(json.dumps(r, ensure_ascii=False)))

# wrapped dump for reading
with open(WORK + "\\rows_dump.txt", "w", encoding="utf-8", newline="\n") as f:
    for r in rows:
        f.write("=" * 20 + " " + str(r.get("decision_id")) + "\n")
        for k, v in r.items():
            if isinstance(v, str):
                f.write("[%s] (str %d)\n" % (k, len(v)))
                for para in v.split("\n"):
                    for line in textwrap.wrap(para, 170, break_long_words=False, break_on_hyphens=False) or [""]:
                        f.write("    " + line + "\n")
            else:
                s = json.dumps(v, ensure_ascii=False)
                f.write("[%s] (%s %d)\n" % (k, type(v).__name__, len(s)))
                for line in textwrap.wrap(s, 170, break_long_words=False, break_on_hyphens=False) or [""]:
                    f.write("    " + line + "\n")
print("dump written")

# headings of the two markdown inputs
for p in (PINS[2][0], PINS[4][0]):
    print("--- headings", p.split("\\")[-1])
    with open(p, encoding="utf-8") as f:
        for i, line in enumerate(f, 1):
            if line.startswith("#"):
                print("  %4d %s" % (i, line.rstrip()[:110]))

# shapes of the json inputs
for idx in (3, 8, 9, 10, 11, 12):
    p = PINS[idx][0]
    with open(p, encoding="utf-8") as f:
        d = json.load(f)
    print("--- shape", p.split("\\")[-1])
    print(json.dumps(shape(d), ensure_ascii=False, indent=0)[:2600])

# rulings: the allowed key only
for idx, key in ((23, "writer_brief_rules"), (24, "writer_brief_bindings"), (25, "writer_brief_bindings")):
    p = PINS[idx][0]
    with open(p, encoding="utf-8") as f:
        d = json.load(f)
    v = d[key]
    s = json.dumps(v, ensure_ascii=False)
    with open(WORK + "\\ruling_%d_%s.txt" % (idx, key), "w", encoding="utf-8", newline="\n") as f:
        items = v if isinstance(v, list) else [v]
        for it in items:
            t = it if isinstance(it, str) else json.dumps(it, ensure_ascii=False)
            for line in textwrap.wrap(t, 170, break_long_words=False, break_on_hyphens=False) or [""]:
                f.write(line + "\n")
            f.write("\n")
    print("--- ruling", p.split("\\")[-1], key, type(v).__name__, "items", len(v) if hasattr(v, "__len__") else 1, "chars", len(s))

# rev_lib public names
print("--- rev_lib defs")
with open(PINS[13][0], encoding="utf-8") as f:
    for i, line in enumerate(f, 1):
        if re.match(r"(def |class |[A-Z_]{3,} *=)", line):
            print("  %4d %s" % (i, line.rstrip()[:120]))
