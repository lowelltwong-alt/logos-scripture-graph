# L1F W8 setup: hash pins, copy rows, dump orientation facts. Read-only on SP.
import hashlib
import io
import json
import re
import sys

SP = "C:\\wt\\logos-t423-m8-fable\\.ai\\scratch\\multi_model_bible_chunking\\M8_fable\\sp_durable"
UP = "C:\\wt\\logos-t423-m8-fable\\.ai\\scratch\\multi_model_bible_chunking\\M8_fable"
OUT = "C:\\Users\\lowel\\AppData\\Local\\Temp\\claude\\s\\436798171448\\scratchpad\\rev_r\\lane_L1F_W8"
WORK = OUT + "\\work"

PINS = [
    ("SP/Rev/writer_landed/W8/W8_rows.jsonl", SP + "\\Rev\\writer_landed\\W8\\W8_rows.jsonl", "451afa3a3307c50ddd4b36d911d7de9b1012a7a00a8b38c134453c2c8b152481"),
    ("SP/Rev/review/extracts/W8_word_study.v1.jsonl", SP + "\\Rev\\review\\extracts\\W8_word_study.v1.jsonl", "080be45bbb44ca679df85cdda651230f16e16e672ca992bff17f3add3f5352af"),
    ("SP/Rev/book_strategy_Rev.md", SP + "\\Rev\\book_strategy_Rev.md", "7902ee4a24f0436bd200117607fee75a76da516f5a27877694ba92dc1fbc5faf"),
    ("SP/Rev/strategy_plan_Rev.json", SP + "\\Rev\\strategy_plan_Rev.json", "e343203bfd88f202d2e111f44591dea519e5c78054853522db7c5695d0f6934c"),
    ("SP/Rev/tools/TOOLKIT.md", SP + "\\Rev\\tools\\TOOLKIT.md", "177b4326a404173cf7c56159a65df0746f8f69d693b7bffd7bb6d851e6c26aba"),
    ("SP/Rev/Rev_rp.txt", SP + "\\Rev\\Rev_rp.txt", "fd99547277308430ac12d16823daae05aca70b98c7ae0bc6c26e9ee6f6894319"),
    ("SP/Rev/Rev_sbl.txt", SP + "\\Rev\\Rev_sbl.txt", "f7dbfab52dd14181e7bc7ecc6344fef4f0cada35e8248510362048dd9626b473"),
    ("SP/Rev/Rev_web_clean.txt", SP + "\\Rev\\Rev_web_clean.txt", "da11ac95555ebf45fec90692dd4c59a652da03c78670f757eaa1c9c35577e915"),
    ("SP/Rev/pmarks_Rev.json", SP + "\\Rev\\pmarks_Rev.json", "3f8a30213fe180780ddf3cbb63ac5cd8fa3862a6c0c4f4a981772682921c9a9b"),
    ("SP/Rev/web_greek_offset_map.json", SP + "\\Rev\\web_greek_offset_map.json", "95dd4263e5e1703489a4514382374a870361de095a6906899d215865225e8ef5"),
    ("SP/Rev/verse_inventory.json", SP + "\\Rev\\verse_inventory.json", "fba584719e2e7bf6cad22c627a85d2f8a961074df67c24a71c6f88c6916801dc"),
    ("SP/Rev/rev_device_inventory.json", SP + "\\Rev\\rev_device_inventory.json", "639dc5e5a78310dc93ebaa72c84d3c14d03b3fd1622118871872e4ede9a1e33f"),
    ("SP/Rev/rev_web_departures.v1.json", SP + "\\Rev\\rev_web_departures.v1.json", "05db336be187e00852f1d40874f7ae4c718dc77388af5e0558b711db373ba6c3"),
    ("SP/Rev/tools/rev_lib.py", SP + "\\Rev\\tools\\rev_lib.py", "b1694c0ec9e54a239f1299cdaf09121ecbd5c5f08d604c638ab2baeafc0c2cc7"),
    ("SP/../greek_substrate/tools/greek_lib.py", UP + "\\greek_substrate\\tools\\greek_lib.py", "a0bab9868a824784af2c521ff584bb5079738ed16e5cb72b4f300614b0911dfd"),
    ("SP/campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", SP + "\\campaign\\REVIEWER_CONTINUATION_CONTRACT.v1.md", "4577a87363a9dc378bf07d0055b85eac70a3139f9cec97f7bfb22cbdb9ab9d66"),
    ("SP/../ERROR_PATTERN_LEDGER.v1.md", UP + "\\ERROR_PATTERN_LEDGER.v1.md", "0dce5c9798725f9200255667edc4e396664d3aa3fbce7eab573a82f6070ffdc4"),
    ("SP/Rev/tools/run_validator_suite.py", SP + "\\Rev\\tools\\run_validator_suite.py", "d3c6a7db5e46a0917cd28805b01e1173530781146c1d9bfa98ba4acfdd2ceb62"),
    ("SP/Rev/tools/check_tiling.py", SP + "\\Rev\\tools\\check_tiling.py", "5b602ee2b6e0fe1736a8efce1f692af481afcb089ee68519bee5a6a8eb287fb0"),
    ("SP/Rev/tools/citation_sweep.py", SP + "\\Rev\\tools\\citation_sweep.py", "59ab96b7b21ffacedd6d73318b230753cd577ab07c35019199ddfe473e62041b"),
    ("SP/Rev/tools/check_marks.py", SP + "\\Rev\\tools\\check_marks.py", "7a00a749c010751ebe18b0b679e1e736ba9ebcf541c2fa9949b9df32d542f8be"),
    ("SP/Rev/tools/sweep.py", SP + "\\Rev\\tools\\sweep.py", "b3cab8e3924f3ead31cefd2a96aa0419b837133a0d1123f6c1b7a7dfe328949c"),
    ("SP/Rev/writer_lanes/_validate_writer_part_rev.py", SP + "\\Rev\\writer_lanes\\_validate_writer_part_rev.py", "dc3b3004ccb0f15a44ae2c3acf1ca6a574c83ea461f2e4e21ac70349a4b37395"),
    ("SP/Rev/phase0_landed/T1B/t1_ruling_t1b.json", SP + "\\Rev\\phase0_landed\\T1B\\t1_ruling_t1b.json", "d945457e385f594904dad4b6838f6fd35217e6075334269217cda69648511096"),
    ("SP/Rev/phase0_landed/T3B/t3_ruling_t3b.json", SP + "\\Rev\\phase0_landed\\T3B\\t3_ruling_t3b.json", "7c262b4ecd9100e44c8f630527ad2c0267d491127fee4c982df2104ca14aefce"),
    ("SP/Rev/phase0_landed/FXB/fx_ruling_fxb.json", SP + "\\Rev\\phase0_landed\\FXB\\fx_ruling_fxb.json", "659596a8e0a7f0c854e8d8e1ec23c5a431eff303a65264cd357aa4f9881b2324"),
]


def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while True:
            b = f.read(1 << 20)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def wr(path, text):
    with open(path, "wb") as f:
        f.write(text.encode("utf-8"))


rep = io.StringIO()


def P(*a):
    rep.write(" ".join(str(x) for x in a) + "\n")


def trunc(s, n):
    s = s.rstrip("\n")
    return s if len(s) <= n else s[:n] + " ...[+%d]" % (len(s) - n)


pins_out = []
bad = []
paths = {}
for name, p, want in PINS:
    got = sha_file(p)
    ok = got == want
    pins_out.append({"input": name, "sha256": got, "match": ok})
    paths[name] = p
    if not ok:
        bad.append(name)
wr(WORK + "\\pins.json", json.dumps({"pins": pins_out, "matched": sum(1 for x in pins_out if x["match"]), "total": len(pins_out)}, ensure_ascii=False, indent=1) + "\n")
print("PINS matched %d of %d; mismatches: %s" % (sum(1 for x in pins_out if x["match"]), len(pins_out), bad))
if bad:
    sys.exit(2)

# copy the rows (bytes)
src = paths["SP/Rev/writer_landed/W8/W8_rows.jsonl"]
with open(src, "rb") as f:
    rb = f.read()
with open(WORK + "\\W8_rows.jsonl", "wb") as f:
    f.write(rb)
print("rows copy sha256", hashlib.sha256(rb).hexdigest(), "bytes", len(rb), "CR bytes", rb.count(b"\r"))
rows = [json.loads(x) for x in rb.decode("utf-8").split("\n") if x.strip()]
print("rows", len(rows))

pretty = io.StringIO()
for r in rows:
    pretty.write("=== %s ===\n" % r.get("decision_id"))
    for k, v in r.items():
        if isinstance(v, str):
            pretty.write("[%s] %s\n" % (k, v))
        else:
            pretty.write("[%s] %s\n" % (k, json.dumps(v, ensure_ascii=False)))
    pretty.write("\n")
wr(WORK + "\\rows_pretty.txt", pretty.getvalue())
print("rows_pretty chars", len(pretty.getvalue()), "lines", pretty.getvalue().count("\n"))
r0 = rows[0]
print("fields(%d):" % len(r0), [(k, type(v).__name__, len(v) if hasattr(v, "__len__") else "") for k, v in r0.items()])
for r in rows:
    print(r.get("decision_id"), "|", r.get("span"), "|", r.get("unit_type"), "|", r.get("parent_id", r.get("parent")), "|", r.get("confidence"), "| chars", len(json.dumps(r, ensure_ascii=False)))

# headings
for name in ("SP/Rev/tools/TOOLKIT.md", "SP/Rev/book_strategy_Rev.md"):
    with open(paths[name], "r", encoding="utf-8", newline="") as f:
        lines = f.read().split("\n")
    P("## HEADINGS", name, "lines", len(lines))
    for i, ln in enumerate(lines, 1):
        if ln.startswith("#"):
            P("  %d: %s" % (i, trunc(ln, 140)))

# rev_lib defs
with open(paths["SP/Rev/tools/rev_lib.py"], "r", encoding="utf-8", newline="") as f:
    lines = f.read().split("\n")
P("## rev_lib.py lines", len(lines))
for i, ln in enumerate(lines, 1):
    if re.match(r"(def |class |[A-Z_][A-Z0-9_]* *=)", ln):
        P("  %d: %s" % (i, trunc(ln, 170)))


def shape(v, depth=0, maxd=2):
    if isinstance(v, dict):
        if depth >= maxd:
            return "dict(%d)" % len(v)
        ks = list(v.keys())
        return "{" + ", ".join("%s: %s" % (k, shape(v[k], depth + 1, maxd)) for k in ks[:40]) + (", ...+%d" % (len(ks) - 40) if len(ks) > 40 else "") + "}"
    if isinstance(v, list):
        if not v:
            return "[]"
        return "list(%d)[%s]" % (len(v), shape(v[0], depth + 1, maxd))
    if isinstance(v, str):
        return "str(%d)" % len(v)
    return type(v).__name__ + ":" + str(v)


for name in ("SP/Rev/strategy_plan_Rev.json", "SP/Rev/pmarks_Rev.json", "SP/Rev/web_greek_offset_map.json", "SP/Rev/verse_inventory.json", "SP/Rev/rev_device_inventory.json", "SP/Rev/rev_web_departures.v1.json"):
    with open(paths[name], "r", encoding="utf-8") as f:
        d = json.load(f)
    P("## SHAPE", name)
    P("  " + trunc(shape(d), 3000))

for name, key in (("SP/Rev/phase0_landed/T1B/t1_ruling_t1b.json", "writer_brief_rules"), ("SP/Rev/phase0_landed/T3B/t3_ruling_t3b.json", "writer_brief_bindings"), ("SP/Rev/phase0_landed/FXB/fx_ruling_fxb.json", "writer_brief_bindings")):
    with open(paths[name], "r", encoding="utf-8") as f:
        d = json.load(f)
    v = d.get(key)
    P("## RULING", name, key, type(v).__name__, len(v) if hasattr(v, "__len__") else "")
    if isinstance(v, list):
        for i, it in enumerate(v):
            P("  [%d] %s" % (i, trunc(it if isinstance(it, str) else json.dumps(it, ensure_ascii=False), 1200)))
    elif isinstance(v, dict):
        for k2, it in v.items():
            P("  [%s] %s" % (k2, trunc(it if isinstance(it, str) else json.dumps(it, ensure_ascii=False), 1200)))
    else:
        P("  " + trunc(str(v), 3000))

# ledger ranges
with open(paths["SP/../ERROR_PATTERN_LEDGER.v1.md"], "r", encoding="utf-8", newline="") as f:
    lines = f.read().split("\n")
for a, b, n in ((3412, 3434, 700), (3974, 4012, 330), (4132, 4163, 330)):
    P("## LEDGER %d-%d" % (a, b))
    for i in range(a, b + 1):
        if lines[i - 1].strip():
            P("  %d: %s" % (i, trunc(lines[i - 1], n)))

# word-study extract: header keys and row kinds (streamed)
kinds = {}
hdr = None
n = 0
with open(paths["SP/Rev/review/extracts/W8_word_study.v1.jsonl"], "r", encoding="utf-8") as f:
    for line in f:
        if not line.strip():
            continue
        o = json.loads(line)
        n += 1
        if hdr is None:
            hdr = o
            continue
        k = "|".join(str(o.get(x)) for x in ("row_kind", "kind", "type", "witness") if x in o) or ",".join(sorted(o.keys())[:6])
        kinds[k] = kinds.get(k, 0) + 1
P("## WORD STUDY rows", n)
P("  header: " + trunc(shape(hdr, 0, 1), 1500))
for k, c in sorted(kinds.items(), key=lambda x: -x[1])[:12]:
    P("  %s: %d" % (k, c))

wr(WORK + "\\s01_report.txt", rep.getvalue())
print("report chars", len(rep.getvalue()), "lines", rep.getvalue().count("\n"))
