import hashlib, json, os, shutil, subprocess, sys
OUT = os.path.dirname(os.path.abspath(__file__))
MIR = os.path.join(OUT, "mirror", "M8")
TOOLS = os.path.join(MIR, "sp_durable", "Rev", "tools")
CURED = os.path.join(TOOLS, "ngram7.py"); PRE = os.path.join(TOOLS, "ngram7_precure.py")
FX = os.path.join(OUT, "fixtures"); os.makedirs(FX, exist_ok=True)
inv = json.load(open(os.path.join(MIR, "sp_durable", "Rev", "rev_device_inventory.json"), encoding="utf-8"))
G, E = inv["attribution"]["greek"], inv["attribution"]["english"]
ENV = dict(os.environ, PYTHONUTF8="1", TMP=os.path.join(OUT, "tmp"), TEMP=os.path.join(OUT, "tmp"), TMPDIR=os.path.join(OUT, "tmp"))

def word(seed):
    h = hashlib.sha256(seed.encode()).digest()
    n = 6 + h[0] % 4
    return "".join(chr(97 + b % 26) for b in h[1:1 + n])
def uniq(tag, n=12):
    return " ".join(word("%s|%d" % (tag, i)) for i in range(n))
SH7 = " ".join(word("shared|%d" % i) for i in range(7))          # one authored 7-gram
SH3 = " ".join(word("sh3|%d" % i) for i in range(3)); SH4 = " ".join(word("sh4|%d" % i) for i in range(4))

def rows(name, n, fn):
    return [dict({"decision_id": "%s-%02d" % (name, i)}, **fn("%s-%02d" % (name, i))) for i in range(n)]
FIX = []   # (name, [(filename, rows)], want_cured, want_pre, want_cured_offenders or None, note)
def add(name, n, fn, wc, wp, off=None, note="", ext=".jsonl"):
    FIX.append((name, [(name + ext, rows(name, n, fn))], wc, wp, off, note))

add("f01_lines_own_fields_14", 14, lambda t: {"rationale": uniq(t), "attribution_greek": G, "attribution_english": E}, "GREEN", "RED", 0, "the W0B fixture: rows share only the two lines")
add("f02_authored_gram_10", 10, lambda t: {"rationale": uniq(t + "a", 5) + " " + SH7 + " " + uniq(t + "b", 5)}, "RED", "RED", 1, "the W0B fixture: one authored 7-gram")
add("f03_lines_inline_12", 12, lambda t: {"rationale": uniq(t + "a") + " " + G + " " + uniq(t + "b") + ". " + E + " " + uniq(t + "c")}, "GREEN", "RED", 0, "both lines inline in prose")
add("f04_greek_punct_salt_12", 12, lambda t: {"rationale": uniq(t), "att": G.replace("secondary; their", "secondary, their")}, "RED", "RED", None, "greek line, ';' -> ','")
add("f05_english_punct_salt_12", 12, lambda t: {"rationale": uniq(t), "att": E.replace("(WEB); its", "(WEB), its")}, "RED", "RED", None, "english line, ';' -> ','")
add("f06_english_case_12", 12, lambda t: {"rationale": uniq(t), "att": E.replace("World English Bible", "world english bible")}, "RED", "RED", None, "english line, case changed")
add("f07_greek_case_12", 12, lambda t: {"rationale": uniq(t), "att": G.replace("Greek witnesses", "greek witnesses")}, "RED", "RED", None, "greek line, case changed")
add("f08_english_word_12", 12, lambda t: {"rationale": uniq(t), "att": E.replace("travel", "go")}, "RED", "RED", None, "english line, a word changed")
add("f09_greek_word_12", 12, lambda t: {"rationale": uniq(t), "att": G.replace("travel", "go")}, "RED", "RED", None, "greek line, a word changed")
add("f10_english_truncated_12", 12, lambda t: {"rationale": uniq(t), "att": E[:-len(" quotation")]}, "RED", "RED", None, "english line, last word dropped")
add("f11_english_doublespace_12", 12, lambda t: {"rationale": uniq(t), "att": E.replace("; its", ";  its")}, "RED", "RED", None, "english line, doubled space")
add("f12_lines_and_authored_gram_10", 10, lambda t: {"rationale": uniq(t + "a", 5) + " " + SH7 + " " + uniq(t + "b", 5), "ag": G, "ae": E}, "RED", "RED", 1, "lines present and one authored 7-gram: the cure must not hide it")
add("f13_authored_gram_touching_line_10", 10, lambda t: {"rationale": uniq(t + "a", 5) + " " + E + " " + SH7 + " " + G + " " + uniq(t + "b", 5)}, "RED", "RED", 1, "authored 7-gram between the two inline lines")
add("f14_straddle_3_line_4_12", 12, lambda t: {"rationale": uniq(t + "a", 5) + " " + SH3 + " " + E + " " + SH4 + " " + uniq(t + "b", 5)}, "GREEN", "RED", 0, "the stated narrowing: 3 shared words + line + 4 shared words makes no 7-gram of authored words on either side")
add("f17_greek_only_14", 14, lambda t: {"rationale": uniq(t), "att": G}, "GREEN", "RED", 0, "greek line alone")
add("f18_english_only_14", 14, lambda t: {"rationale": uniq(t), "att": E}, "GREEN", "RED", 0, "english line alone")
add("f19_authored_gram_9", 9, lambda t: {"rationale": uniq(t + "a", 5) + " " + SH7 + " " + uniq(t + "b", 5)}, "GREEN", "GREEN", 0, "below the gate of 10")
add("f20_nested_lines_14", 14, lambda t: {"rationale": uniq(t), "evidence": [{"note": uniq(t + "n", 8), "attr": [G, {"e": E}]}]}, "GREEN", "RED", 0, "lines nested in list/dict")
add("f21_lines_concatenated_12", 12, lambda t: {"rationale": uniq(t), "att": G + E}, "GREEN", "RED", 0, "the two lines with nothing between them")
add("f22_greek_line_twice_12", 12, lambda t: {"rationale": uniq(t), "att": G + " " + G + "; " + E}, "GREEN", "RED", 0, "repeated occurrences each break")
add("f23_json_array_14", 14, lambda t: {"rationale": uniq(t), "ag": G, "ae": E}, "GREEN", "RED", 0, "a .json array file instead of .jsonl", ext=".json")
add("f24_licence_strings_only_12", 12, lambda t: {"rationale": uniq(t), "lic": "Robinson-Pierpont Byzantine Textform (Unlicense) and SBLGNT (CC BY 4.0)"}, "GREEN", "GREEN", 0, "regression: the two licence strings alone still break on both")
# pooled fixtures: two files each
a = rows("f15a", 7, lambda t: {"rationale": uniq(t), "ag": G, "ae": E}); b = rows("f15b", 7, lambda t: {"rationale": uniq(t), "ag": G, "ae": E})
FIX.append(("f15_pooled_lines_7+7", [("f15a.jsonl", a), ("f15b.jsonl", b)], "GREEN", "RED", 0, "pooled over two files"))
a = rows("f16a", 5, lambda t: {"rationale": uniq(t, 5) + " " + SH7}); b = rows("f16b", 5, lambda t: {"rationale": SH7 + " " + uniq(t, 5)})
FIX.append(("f16_pooled_authored_5+5", [("f16a.jsonl", a), ("f16b.jsonl", b)], "RED", "RED", 1, "authored 7-gram pooled over two files"))

def write(fname, rws):
    p = os.path.join(FX, fname)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        if fname.endswith(".json"): json.dump(rws, f, ensure_ascii=False); f.write("\n")
        else:
            for r in rws: f.write(json.dumps(r, ensure_ascii=False) + "\n")
    return p
def run(tool, paths, extra=()):
    r = subprocess.run([sys.executable, "-B", tool] + paths + list(extra), capture_output=True, text=True, encoding="utf-8", env=ENV, cwd=OUT)
    return r
def status(r):
    try: d = json.loads(r.stdout)
    except Exception: return {"status": None, "exit": r.returncode, "offenders": None, "stderr": r.stderr.strip()[-200:], "stdout_len": len(r.stdout)}
    return {"status": d.get("status"), "exit": r.returncode, "offenders": len(d.get("offending_7grams", [])), "rows": d.get("rows"),
            "grams": [o["gram"] for o in d.get("offending_7grams", [])][:3]}
results = []; wrong = 0; total_rows = 0; nfiles = 0
for name, files, wc, wp, off, note in FIX:
    paths = [write(fn, rws) for fn, rws in files]; nfiles += len(files)
    n = sum(len(rws) for _, rws in files); total_rows += n
    c = status(run(CURED, paths)); p = status(run(PRE, paths))
    ok = c["status"] == wc and p["status"] == wp and c.get("rows") == n and p.get("rows") == n and (off is None or c["offenders"] == off) \
        and c["exit"] == (0 if wc == "GREEN" else 1) and p["exit"] == (0 if wp == "GREEN" else 1)
    wrong += (not ok)
    results.append({"file": "+".join(fn for fn, _ in files), "name": name, "rows": n, "want_cured": wc, "want_pre_cure": wp, "cured": c["status"], "pre_cure": p["status"],
                    "cured_offenders": c["offenders"], "pre_cure_offenders": p["offenders"], "cured_exit": c["exit"], "pre_exit": p["exit"], "ok": ok, "note": note,
                    "cured_grams": c.get("grams"), "pre_grams": p.get("grams")})
    print("%-36s rows %2d cured %-5s(%s) pre %-5s(%s) %s" % (name, n, c["status"], c["offenders"], p["status"], p["offenders"], "ok" if ok else "WRONG"))
print("fixtures", len(FIX), "files", nfiles, "rows", total_rows, "wrong", wrong)

# gram-set invariant: cured grams == pre-cure grams that hold no token of either line (authored words are nonsense words)
import re
LV = set(re.findall(r"[a-z]+", (G + " " + E).lower()))
inv_res = []
for name in ("f01_lines_own_fields_14", "f03_lines_inline_12", "f12_lines_and_authored_gram_10", "f13_authored_gram_touching_line_10", "f20_nested_lines_14"):
    p = [os.path.join(FX, name + ".jsonl")]
    gc = json.loads(run(CURED, p, ["--dump-grams"]).stdout); gp = json.loads(run(PRE, p, ["--dump-grams"]).stdout)
    removed = set(gp) - set(gc); added = set(gc) - set(gp)
    removed_without_line_token = [g for g in removed if not (set(g.split()) & LV)]
    kept_with_line_token = [g for g in gc if set(g.split()) & LV]
    rowsets_equal = all(gc[g] == gp[g] for g in gc if g in gp)
    ok = not added and not removed_without_line_token and not kept_with_line_token and rowsets_equal
    wrong += (not ok)
    inv_res.append({"file": name + ".jsonl", "pre_grams": len(gp), "cured_grams": len(gc), "removed": len(removed), "added": len(added),
                    "removed_without_line_token": len(removed_without_line_token), "kept_with_line_token": len(kept_with_line_token), "rowsets_equal": rowsets_equal, "ok": ok})
    print("invariant", name, inv_res[-1])

# fail-closed mirrors (explicit file list; no directory walk)
copies = json.load(open(os.path.join(OUT, "setup_identities.json"), encoding="utf-8"))["copies"]
def build(mname, mutate):
    for c in copies:
        dst = os.path.join(OUT, mname, c.split(os.sep, 1)[1]) if c.startswith("mirror" + os.sep) else None
        os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copyfile(os.path.join(OUT, c), dst)
    ip = os.path.join(OUT, mname, "M8", "sp_durable", "Rev", "rev_device_inventory.json")
    d = json.load(open(ip, encoding="utf-8")); mutate(d)
    with open(ip, "w", encoding="utf-8", newline="\n") as f: json.dump(d, f, ensure_ascii=False, indent=1)
    return os.path.join(OUT, mname, "M8", "sp_durable", "Rev", "tools")
F1 = [os.path.join(FX, "f01_lines_own_fields_14.jsonl")]
def setv(k, v):
    def m(d): d["attribution"][k] = v
    return m
def delk(k):
    def m(d): del d["attribution"][k]
    return m
def noattr(d): del d["attribution"]
def strattr(d): d["attribution"] = "x"
def nochange(d): pass
errs = []
CASES = [("mirror2", "no attribution key", noattr, "ERROR"), ("mirror3", "attribution.english empty string", setv("english", ""), "ERROR"),
         ("mirror4", "attribution.greek key absent", delk("greek"), "ERROR"), ("mirror4", "attribution.english null", setv("english", None), "ERROR"),
         ("mirror4", "attribution.greek empty string", setv("greek", ""), "ERROR"), ("mirror4", "attribution is a string", strattr, "ERROR"),
         ("mirror4", "attribution.english is a list", setv("english", [E]), "ERROR"),
         ("mirror4", "control: inventory re-serialised, unchanged content", nochange, "GREEN"),
         ("mirror4", "OBSERVE: attribution.english whitespace only (one space)", setv("english", " "), "OBSERVE")]
for mname, label, mut, want in CASES:
    t = build(mname, mut)
    r = run(os.path.join(t, "ngram7.py"), F1); s = status(r)
    rp = status(run(os.path.join(t, "ngram7_precure.py"), F1))
    got = "ERROR" if (s["status"] is None and s["exit"] != 0 and '"status"' not in r.stdout) else s["status"]
    ok = (want == "OBSERVE") or got == want
    wrong += (not ok)
    errs.append({"mirror": mname, "case": label, "want": want, "got": got, "exit": s["exit"], "stdout_len": len(r.stdout), "stderr_tail": r.stderr.strip()[-160:], "pre_cure_status_same_mirror": rp["status"], "ok": ok})
    print("failclosed %-55s want %-7s got %-6s exit %s stdout %d | pre %s | %s" % (label, want, got, s["exit"], len(r.stdout), rp["status"], r.stderr.strip()[-110:]))
# whitespace-only: does it also hide an authored gram?
t = build("mirror4", setv("english", " "))
s = status(run(os.path.join(t, "ngram7.py"), [os.path.join(FX, "f02_authored_gram_10.jsonl")]))
print("whitespace-only english on f02 (authored gram, want RED if safe):", s)
ws = s
build("mirror3", setv("english", ""))
json.dump({"fixtures": results, "gram_invariant": inv_res, "fail_closed": errs, "whitespace_only_on_f02": ws,
           "counts": {"fixtures": len(FIX), "files": nfiles, "rows": total_rows, "wrong": wrong}},
          open(os.path.join(OUT, "fixtures_result.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print("TOTAL wrong", wrong)
