import hashlib, json, os, subprocess, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBQ1\work"
def load(fn):
    d = {}
    for ln in open(SP + "\\" + fn, encoding="utf-8", newline="\n").read().split("\n"):
        if "\t" in ln:
            a, b = ln.split("\t", 1); d[a] = b
    return d
RP, SBL = load("Rev_rp.txt"), load("Rev_sbl.txt")
inv = json.load(open(SP + "\\rev_device_inventory.json", encoding="utf-8"))
fam = inv["formulae"].get("THEOPHANY_CATALOGUE")
print("THEOPHANY_CATALOGUE entry:", json.dumps(fam, ensure_ascii=False)[:900] if fam is not None else list(inv["formulae"].keys())[:40])
# slices, copied from the witness line
w2 = RP["Rev.13.2"].split()
i = [k for k, x in enumerate(w2) if x.startswith(RP["Rev.12.13"].split()[4][:4])][0]
q2 = " ".join(w2[i - 4:i + 1])
q4 = " ".join(RP["Rev.13.4"].split()[0:4])
for nm, q, v in (("q2", q2, "Rev.13.2"), ("q4", q4, "Rev.13.4")):
    print(nm, q, "| rp:", q in RP[v], "sbl contiguous:", q in SBL[v])
S5 = (" Against the onset, the dragon of 12:13-12:17 is named again inside this row, at 13:2 in %s (rp:Rev.13.2) and at 13:4 in %s "
      "(rp:Rev.13.4), and book_strategy_Rev.md §5 records that continuing against the seam 12:17/13:1, as Rev_rp.txt and that "
      "file show (EXTRACTED)." % (q2, q4))
S4 = (" Against a clean close at 12:17, the dragon is named again after the seam, at 13:2 in %s (rp:Rev.13.2) and at 13:4 in %s "
      "(rp:Rev.13.4), and book_strategy_Rev.md §5 records that continuing against the seam 12:17/13:1, as Rev_rp.txt and that "
      "file show (EXTRACTED)." % (q2, q4))
A5 = "It never rests on the clause (INFERRED)."
A4 = "Because the WEB numbers the clause inside 13:1, a row ending at 12:17 holds none of it (INFERRED)."
C5 = {"part": "W6", "row_id": "W6-005", "field": "boundary_rationale", "old": A5, "new": A5 + S5}
C4 = {"part": "W6", "row_id": "W6-004", "field": "boundary_rationale", "old": A4, "new": A4 + S4}
src = open(W + "\\draft_W6_rows.jsonl", "rb").read()
lines = src.decode("utf-8").split("\n")
rows = [json.loads(x) for x in lines if x.strip()]
ser = None
for kw in ({"ensure_ascii": False}, {"ensure_ascii": False, "separators": (",", ":")}, {"ensure_ascii": True},
           {"ensure_ascii": False, "sort_keys": True}, {"ensure_ascii": False, "sort_keys": True, "separators": (",", ":")}):
    if ("\n".join(json.dumps(r, **kw) for r in rows) + "\n").encode("utf-8") == src:
        ser = kw; break
print("round-trip serialisation:", ser)
r4 = [r for r in rows if r["decision_id"] == "W6-004"][0]
REFS4_OLD = r4["boundary_evidence_refs"]
REFS4_NEW = REFS4_OLD + ["rp:Rev.13.2 [QUOTE] the dragon named again after the seam, quoted in the rationale from Rev_rp.txt (EXTRACTED)",
                         "rp:Rev.13.4 [QUOTE] the dragon named again after the seam, quoted in the rationale from Rev_rp.txt (EXTRACTED)"]
C4R = {"part": "W6", "row_id": "W6-004", "field": "boundary_evidence_refs", "old": REFS4_OLD, "new": REFS4_NEW}
VARIANTS = {"base": [], "A": [C5, C4], "B": [C5, C4, C4R], "C": [C5]}
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
def apply(corrs):
    rr = json.loads(json.dumps(rows))
    for c in corrs:
        r = [x for x in rr if x["decision_id"] == c["row_id"]][0]
        cur = r[c["field"]]
        if isinstance(cur, str):
            assert cur.count(c["old"]) == 1, (c["row_id"], c["field"], cur.count(c["old"]))
            r[c["field"]] = cur.replace(c["old"], c["new"])
        else:
            assert cur == c["old"]; r[c["field"]] = c["new"]
    return ("\n".join(json.dumps(r, **ser) for r in rr) + "\n").encode("utf-8")
def run(tool, args):
    p = subprocess.run([sys.executable, "-B", tool] + args, cwd=W, env=ENV, capture_output=True, text=True, encoding="utf-8")
    out = (p.stdout or "") + (p.stderr or "")
    tail = [x for x in out.strip().split("\n") if x.strip()][-int(sys.argv[2]):]
    return p.returncode, tail, out
chosen = None
for name in sys.argv[1].split(","):
    b = apply(VARIANTS[name]); path = W + "\\v%s_W6_rows.jsonl" % name
    open(path, "wb").write(b)
    rc1, t1, o1 = run(SP + r"\writer_lanes\_validate_writer_part_rev.py", [path, "--part", "W6"])
    rc2, t2, o2 = run(SP + r"\tools\run_validator_suite.py", [path])
    print("== variant", name, "sha256", hashlib.sha256(b).hexdigest(), "cr", b.count(b"\r"))
    print("  part validator rc", rc1, "|", " || ".join(x[:230] for x in t1))
    print("  suite rc", rc2, "|", " || ".join(x[:230] for x in t2))
    json.dump({"variant": name, "sha256": hashlib.sha256(b).hexdigest(), "corrections": VARIANTS[name],
               "part_rc": rc1, "part_tail": t1, "suite_rc": rc2, "suite_tail": t2},
              open(W + "\\v%s_result.json" % name, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
