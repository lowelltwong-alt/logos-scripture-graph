# s01_setup.py -- lane L1F / part W5: pin check, private copy, structure report.
# Reads pinned inputs by exact path only; writes only under OUT\work.
import hashlib, json, os, re, sys

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
M8 = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W5"
WORK = OUT + "\\work"

PINS = [
    (SP + r"\Rev\writer_landed\W5\W5_rows.jsonl", "f560e0294099c67ca861ccc10261d06b06870ee8fd87fba24cb07a005d73e115"),
    (SP + r"\Rev\writer_landed\W4\W4_rows.jsonl", "00a16dc98635cc5c64ccc4b17c69717d4625e936f08f47db5d4b9041a6237a09"),
    (SP + r"\Rev\review\extracts\W5_word_study.v1.jsonl", "ab971a75ebaf83e282fa562e0793e29a0f2b9dd9673446c91b39fffa27cef26d"),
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


def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


rep = []


def out(s=""):
    rep.append(s)


# A. pins
matched, mism = 0, []
pin_record = []
for p, want in PINS:
    got = sha_file(p)
    pin_record.append({"path": p, "want": want, "got": got, "ok": got == want})
    if got == want:
        matched += 1
    else:
        mism.append((p, want, got))
with open(WORK + "\\pins.json", "w", encoding="utf-8", newline="\n") as f:
    json.dump(pin_record, f, ensure_ascii=False, indent=1)
print("PINS matched %d of %d" % (matched, len(PINS)))
for m in mism:
    print("MISMATCH", m)
if mism:
    sys.exit(2)

# B. private copy of rows + W4 seam line
src = PINS[0][0]
raw = open(src, "rb").read()
with open(WORK + "\\W5_rows.jsonl", "wb") as f:
    f.write(raw)
print("copy sha", hashlib.sha256(open(WORK + "\\W5_rows.jsonl", "rb").read()).hexdigest(), "CR bytes", raw.count(b"\r"))
w4 = open(PINS[1][0], "rb").read().split(b"\n")
l11 = w4[10]
print("W4 line11 sha (no newline)", hashlib.sha256(l11).hexdigest(), "| with LF", hashlib.sha256(l11 + b"\n").hexdigest())
print("W4 line11 id", json.loads(l11.decode("utf-8"))["decision_id"])

# C. ledger ranges
led = open(PINS[17][0], "r", encoding="utf-8", newline="").read().split("\n")
out("=== LEDGER ranges ===")
for a, b in ((3412, 3434), (3974, 4012), (4132, 4163)):
    out("--- lines %d-%d ---" % (a, b))
    for i in range(a, b + 1):
        out("%d: %s" % (i, led[i - 1].rstrip("\r")[:700]))


# D. JSON structures
def struct(v, depth, maxd, pre):
    if isinstance(v, dict):
        out("%sdict(%d) keys=%s" % (pre, len(v), list(v.keys())[:40]))
        if depth < maxd:
            for k in list(v.keys())[:40]:
                struct(v[k], depth + 1, maxd, pre + "  ." + str(k) + ": ")
    elif isinstance(v, list):
        samp = json.dumps(v[:3], ensure_ascii=False)[:300]
        out("%slist(%d) sample=%s" % (pre, len(v), samp))
    else:
        out("%s%s %s" % (pre, type(v).__name__, json.dumps(v, ensure_ascii=False)[:300]))


for idx, maxd in ((4, 1), (9, 2), (10, 2), (11, 1), (12, 2), (13, 2)):
    p = PINS[idx][0]
    out("=== STRUCT %s ===" % p.split("\\")[-1])
    struct(json.load(open(p, "r", encoding="utf-8")), 0, maxd, "")
for idx, key in ((24, "writer_brief_rules"), (25, "writer_brief_bindings"), (26, "writer_brief_bindings")):
    p = PINS[idx][0]
    out("=== RULING %s [%s] ===" % (p.split("\\")[-1], key))
    out(json.dumps(json.load(open(p, "r", encoding="utf-8"))[key], ensure_ascii=False, indent=1))

# E. headers of strategy + toolkit; tool CLI hints
for idx in (3, 5):
    p = PINS[idx][0]
    lines = open(p, "r", encoding="utf-8").read().split("\n")
    out("=== HEADERS %s (%d lines, %d bytes) ===" % (p.split("\\")[-1], len(lines), os.path.getsize(p)))
    for i, ln in enumerate(lines, 1):
        if ln.startswith("#"):
            out("%d: %s" % (i, ln[:160]))
for idx in (14, 18, 19, 20, 21, 22, 23):
    p = PINS[idx][0]
    lines = open(p, "r", encoding="utf-8").read().split("\n")
    out("=== CODE %s (%d lines) ===" % (p.split("\\")[-1], len(lines)))
    pat = re.compile(r"^(def |class )|add_argument|sys\.argv|^[A-Z_]{3,} = " if idx != 14 else r"^(def |class )|^[A-Z_]{3,} = ")
    for i, ln in enumerate(lines, 1):
        if pat.search(ln):
            out("%d: %s" % (i, ln.rstrip()[:200]))

# word-study extract: header keys and counts only
ws = PINS[2][0]
n = 0
kinds = {}
with open(ws, "r", encoding="utf-8") as f:
    for line in f:
        n += 1
        if n == 1:
            hdr = json.loads(line)
            out("=== WORD STUDY header keys === %s" % list(hdr.keys()))
            out(json.dumps({k: (v if not isinstance(v, (list, dict)) else "<%s %d>" % (type(v).__name__, len(v))) for k, v in hdr.items()}, ensure_ascii=False)[:1500])
            continue
        try:
            r = json.loads(line)
        except Exception:
            kinds["<bad>"] = kinds.get("<bad>", 0) + 1
            continue
        k = str(r.get("row_type") or r.get("kind") or r.get("type") or sorted(r.keys())[:4])
        kinds[k] = kinds.get(k, 0) + 1
out("word-study lines %d kinds %s" % (n, json.dumps(kinds, ensure_ascii=False)[:1200]))

with open(WORK + "\\s01_report.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(rep) + "\n")

# F. rows: summary + pretty file
rows = [json.loads(x) for x in raw.decode("utf-8").split("\n") if x.strip()]
pretty = []
print("rows", len(rows), "fields", len(rows[0].keys()))
print("fields:", list(rows[0].keys()))
for r in rows:
    print("%s | %s | %s | %s | conf=%s | lens R=%d A=%d D=%d refs=%d | keys=%d" % (
        r["decision_id"], r["span"], r.get("unit_type"), r.get("parent_collection"), r.get("confidence"),
        len(r["boundary_rationale"]), len(r["strongest_rejected_alternative"]), len(r.get("device_notes", "")),
        len(r["boundary_evidence_refs"]), len(r.keys())))
    pretty.append("##### %s  span=%s" % (r["decision_id"], r["span"]))
    for k, v in r.items():
        if k in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
            pretty.append("[%s]" % k)
            for s in re.split(r"(?<=\)\.) |(?<=\)) (?=[A-Z])", v):
                pretty.append("  " + s)
        elif isinstance(v, list):
            pretty.append("[%s]" % k)
            for it in v:
                pretty.append("  - " + str(it))
        else:
            pretty.append("[%s] %s" % (k, json.dumps(v, ensure_ascii=False)))
    pretty.append("")
with open(WORK + "\\rows_pretty.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(pretty) + "\n")
print("report lines", len(rep), "pretty lines", len(pretty))
