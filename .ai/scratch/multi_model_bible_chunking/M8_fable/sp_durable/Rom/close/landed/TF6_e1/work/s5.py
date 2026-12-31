import hashlib, json, re, subprocess, sys
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_close_TF6"
W = OUT + "\\work"
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
rb = lambda p: open(p, "rb").read()
sha = lambda b: hashlib.sha256(b).hexdigest()
J = lambda n: json.loads(rb(SP + n))
f2 = J(r"\Rom\review\byte_fix\OT_SOURCE_fix2.json"); f1 = J(r"\Rom\review\byte_fix\OT_SOURCE_fix.json"); c0 = J(r"\Rom\review\reviewed_book_composition.v1.json")
paths = {k: (v["path"], v["sha256"]) for k, v in c0["parts"].items()}
def join(ps):
    b = b""
    for i in range(1, 10):
        p, h = ps["W%d" % i]; x = rb(SP + "\\" + p.replace("/", "\\")); assert sha(x) == h, p
        assert x.endswith(b"\n"); b += x
    return b
R = {"composition_before_fix1_note": "older part files outside fix1 not opened"}
for k, v in f1["parts"].items(): paths[k] = (v["after"]["path"], v["after"]["sha256"])
bj = join(paths)
R["before"] = [sha(bj), sha(bj) == f2["joined_sha256_before"] == f1["joined_sha256_after"]]
for k, v in f2["parts"].items():
    assert paths[k] == (v["before"]["path"], v["before"]["sha256"]), k
    paths[k] = (v["after"]["path"], v["after"]["sha256"])
aj = join(paths)
R["after"] = [sha(aj), sha(aj) == f2["joined_sha256_after"]]
R["rows"] = aj.count(b"\n"); R["paths"] = paths
bl, al = bj.split(b"\n"), aj.split(b"\n")
R["rows_changed_in_book"] = [json.loads(y)["decision_id"] for x, y in zip(bl, al) if x != y]; R["same_len"] = len(bl) == len(al)
open(W + r"\book_after.jsonl", "wb").write(aj)
for w in ("W5", "W9"): open(W + r"\%s_after.jsonl" % w, "wb").write(rb(SP + "\\" + paths[w][0].replace("/", "\\")))
def run(tag, a):
    p = subprocess.run([sys.executable, "-B"] + a, cwd=W, capture_output=True)
    o = p.stdout.decode("utf-8", "replace") + p.stderr.decode("utf-8", "replace")
    open(W + "\\run_%s.txt" % tag, "wb").write(o.replace("\r\n", "\n").encode())
    R["run_" + tag] = {"rc": p.returncode, "len": len(o)}
    print("###", tag, "rc", p.returncode, len(o)); print(o[:900]); print("...", o[-900:] if len(o) > 900 else "")
V = SP + r"\Rom\writer_lanes\_validate_writer_part_rom.py"
run("W5", [V, W + r"\W5_after.jsonl", "--part", "W5"]); run("W9", [V, W + r"\W9_after.jsonl", "--part", "W9"])
run("tiling", [SP + r"\Rom\tools\check_tiling.py", W + r"\book_after.jsonl", "--range", "Rom.1.1-Rom.16.24"])
run("suite", [SP + r"\Rom\tools\run_validator_suite.py", W + r"\book_after.jsonl"])
R["copy_sha_after_runs"] = sha(rb(W + r"\book_after.jsonl"))
open(W + r"\c5_runs.json", "wb").write(json.dumps(R, indent=1).encode())
print(json.dumps(R, indent=0)[:2500])
pm = J(r"\Rom\pmarks_Rom.json")
for k, v in pm.items():
    s = json.dumps(v, ensure_ascii=False)
    for m in re.finditer(r".{0,60}Rom\.8\.28\b.{0,160}", s): print("PM8:28", k, m.group(0)[:220]); break
print("SWEEP")
def walk(o):
    if isinstance(o, dict):
        for v in o.values(): yield from walk(v)
    elif isinstance(o, list):
        for v in o: yield from walk(v)
    else: yield str(o)
seen = {}
for l in al:
    if not l: continue
    r = json.loads(l)
    for v in walk(r):
        for m in re.finditer(r"[^.;]*(not staged|unstaged|none is staged|is staged|are staged|apparatus)[^.;]*", v):
            t = m.group(0).strip()
            if "no reception source" in t.lower() or "staged for this book" in t: continue
            seen.setdefault(t[:230], []).append(r["decision_id"])
for t, i in seen.items(): print(i, t)
