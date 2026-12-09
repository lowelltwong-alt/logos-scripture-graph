import hashlib, importlib.util, json, os, subprocess, sys
from pathlib import Path
OUT = Path(os.path.dirname(os.path.abspath(__file__)))
CAMP = OUT / "mirror" / "M8" / "sp_durable" / "campaign"
FIXED = CAMP / "_inflight_pin_guard.py"; PRE = CAMP / "_inflight_pin_guard_prefix.py"
ENV = dict(os.environ, PYTHONUTF8="1", TMP=str(OUT / "tmp"), TEMP=str(OUT / "tmp"), TMPDIR=str(OUT / "tmp"))
os.environ.update({"TMP": str(OUT / "tmp"), "TEMP": str(OUT / "tmp"), "TMPDIR": str(OUT / "tmp")})

# candidate correction, applied to a copy in OUT only
FIND = 'under = sorted(k for k in pins if k.startswith(pre) and not k.startswith("../"))'
REPL = 'under = sorted(k for k in pins if Path(a).resolve() in (sp / k).resolve().parents)'
src = FIXED.read_text(encoding="utf-8")
print("correction find count in installed guard:", src.count(FIND))
(OUT / "patched").mkdir(exist_ok=True)
PATCHED = OUT / "patched" / "_inflight_pin_guard_patched.py"
with open(PATCHED, "w", encoding="utf-8", newline="\n") as f: f.write(src.replace(FIND, REPL))

def load(p, name):
    spec = importlib.util.spec_from_file_location(name, str(p)); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
sys.dont_write_bytecode = True
mods = {"fixed": load(FIXED, "g_fixed"), "pre_fix": load(PRE, "g_pre"), "patched": load(PATCHED, "g_patched")}

# selftests (subprocess, cwd OUT\tmp)
st = {}
for k, p in (("fixed", FIXED), ("pre_fix", PRE), ("patched", PATCHED)):
    r = subprocess.run([sys.executable, "-B", str(p), "--selftest"], capture_output=True, text=True, encoding="utf-8", env=ENV, cwd=str(OUT / "tmp"))
    try:
        d = json.loads(r.stdout); res = d if isinstance(d, list) else d.get("results", d.get("vectors", []))
        n = len(res); bad = [x.get("vector") for x in res if not x.get("ok")]
    except Exception:
        n = None; bad = None
    st[k] = {"exit": r.returncode, "vectors": n, "failed": bad, "stdout_len": len(r.stdout), "stdout_head": r.stdout[:160] if n is None else "", "stderr_tail": r.stderr[-200:]}
    print("selftest", k, st[k])

# the tree
D = "b" * 64
ROOT = OUT / "tmp" / "gv_tree"; M8 = ROOT / "M8"; sp = M8 / "sp_durable"; B = sp / "Book"
def w(p, text=""):
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f: f.write(text)
BS = chr(92)
def pin(rel_): return "| `SP" + BS + rel_.replace("/", BS) + "` | `" + D + "` |\n"
w(B / "data" / "inner" / "rows.json", "[]"); w(B / "data" / "other.json", "[]"); w(B / "tools" / "t.py", "x=1\n")
w(B / "dat" / "free.json", "[]"); (B / "empty").mkdir(parents=True, exist_ok=True)
w(M8 / "LEDGER.v1.md", "ledger\n"); w(M8 / "substrate" / "tools" / "g.py", "y=1\n"); (M8 / "elsewhere").mkdir(parents=True, exist_ok=True)
w(sp / "Other" / "o.json", "{}"); w(sp / "campaign" / "c.py", "z=1\n"); (sp / "Quiet").mkdir(parents=True, exist_ok=True)
w(B / "lanes" / "BRIEF_E.md", "# brief for e_a1\n\n| input | sha256 |\n|---|---|\n" + pin("Book/data/inner/rows.json") + pin("Book/tools/t.py")
  + pin("../LEDGER.v1.md") + pin("../substrate/tools/g.py") + pin("Other/o.json") + pin("campaign/c.py"))
w(B / "lanes2" / "BRIEF_F.md", "# brief for f_a1\n\n" + pin("Book/data/other.json"))
REC = B / "receipts" / "nc_attempt_receipts.jsonl"
launch = [{"record_kind": "launch", "execution_id": "e_a1#e1", "attempt_id": "e_a1", "brief": "SP" + BS + "Book" + BS + "lanes" + BS + "BRIEF_E.md"},
          {"record_kind": "launch", "execution_id": "f_a1#e1", "attempt_id": "f_a1", "brief": "Book/lanes2/BRIEF_F.md"}]
def receipts(rows): w(REC, "".join(json.dumps(r) + "\n" for r in rows))
os.chdir(OUT / "tmp")

def verdict(m, target):
    try:
        out = m.check(sp, "Book", [target])
    except Exception as e:
        return "EXC:" + type(e).__name__, None
    (k, v), = out["targets"].items()
    return v["verdict"], v
results = []; wrong = 0
def vec(name, target, want_fixed, want_pre, extra=None):
    global wrong
    got = {k: verdict(m, target) for k, m in mods.items()}
    ok = got["fixed"][0] == want_fixed and got["pre_fix"][0] == want_pre
    ex = None
    if extra and got["fixed"][1]:
        ex = extra(got["fixed"][1]); ok = ok and ex
    wrong += (not ok)
    results.append({"name": name, "target": str(target).replace(str(ROOT), "<tree>"), "want_fixed": want_fixed, "fixed": got["fixed"][0], "want_pre_fix": want_pre,
                    "pre_fix": got["pre_fix"][0], "patched": got["patched"][0], "patched_ok": got["patched"][0] == want_fixed, "extra_ok": ex, "ok": ok,
                    "fixed_pinned_files": [x.get("pinned_files") for x in (got["fixed"][1] or {}).get("pinned_by", [])]})
    print("%-66s want %-6s fixed %-6s | pre want %-6s got %-6s | patched %-6s %s" % (name, want_fixed, got["fixed"][0], want_pre, got["pre_fix"][0], got["patched"][0], "ok" if ok else "WRONG"))

receipts(launch)
print("in_flight:", {k: m.in_flight(sp, "Book") for k, m in mods.items()})
vec("A01 folder with a pinned file nested inside (Book/data)", "Book/data", "PINNED", "CLEAR",
    lambda v: sorted(f for x in v["pinned_by"] for f in x["pinned_files"]) == ["Book/data/inner/rows.json", "Book/data/other.json"] and v.get("target_kind") == "folder")
vec("A02 nested folder (Book/data/inner)", "Book/data/inner", "PINNED", "CLEAR", lambda v: [x["execution_id"] for x in v["pinned_by"]] == ["e_a1#e1"])
vec("A03 folder with no pinned file (Book/empty)", "Book/empty", "CLEAR", "CLEAR")
vec("A04 prefix-sibling folder, unpinned (Book/dat)", "Book/dat", "CLEAR", "CLEAR")
vec("A05 file target, pinned", "Book/data/inner/rows.json", "PINNED", "PINNED")
vec("A06 file target, unpinned", "Book/dat/free.json", "CLEAR", "CLEAR")
vec("A07 the book folder itself", "Book", "PINNED", "CLEAR")
vec("A08 folder holding only an execution's own brief (Book/lanes)", "Book/lanes", "PINNED", "CLEAR")
vec("A09 SP root, absolute", sp, "PINNED", "CLEAR", lambda v: not any(f.startswith("../") for x in v["pinned_by"] for f in x["pinned_files"]))
vec("A10 another book's folder holding a pinned file (Other)", "Other", "PINNED", "CLEAR")
vec("A11 folder by absolute path (Book/tools)", B / "tools", "PINNED", "CLEAR")
vec("A12 folder, backslash spelling", "Book" + BS + "data", "PINNED", "CLEAR")
vec("A13 folder, sp_durable/ prefix", "sp_durable/Book/data", "PINNED", "CLEAR")
vec("A14 folder, trailing slash", "Book/data/", "PINNED", "CLEAR")
vec("A15 folder, other letter case (Windows)", "book/DATA", "PINNED", "CLEAR")
vec("A16 campaign folder holding a pinned file", "campaign", "PINNED", "CLEAR")
vec("A17 folder under SP with no pin (Quiet)", "Quiet", "CLEAR", "CLEAR")
vec("A18 destination file not yet written, in a folder", "Book/data/new.json", "CLEAR", "CLEAR")
vec("A19 file outside SP, pinned (the ledger), absolute", M8 / "LEDGER.v1.md", "PINNED", "PINNED")
vec("A20 FOLDER OUTSIDE SP holding a pinned file (M8/substrate/tools)", M8 / "substrate" / "tools", "PINNED", "CLEAR")
vec("A21 FOLDER OUTSIDE SP holding pinned files (M8 itself)", M8, "PINNED", "CLEAR")
vec("A22 folder outside SP with no pin (M8/elsewhere)", M8 / "elsewhere", "CLEAR", "CLEAR")
vec("A23 folder outside SP, relative spelling (../substrate)", "../substrate", "PINNED", "CLEAR")
# e_a1 lands; f_a1 still in flight
receipts(launch + [{"execution_id": "e_a1#e1", "outcome": "LANDED GREEN"}])
vec("B01 after e lands: Book/data still pinned by f only", "Book/data", "PINNED", "CLEAR", lambda v: [x["execution_id"] for x in v["pinned_by"]] == ["f_a1#e1"])
vec("B02 after e lands: Book/data/inner", "Book/data/inner", "CLEAR", "CLEAR")
vec("B03 after e lands: file rows.json", "Book/data/inner/rows.json", "CLEAR", "CLEAR")
vec("B04 after e lands: M8/substrate/tools", M8 / "substrate" / "tools", "CLEAR", "CLEAR")
# an outcome-less amendment must not land f
receipts(launch + [{"execution_id": "e_a1#e1", "outcome": "LANDED GREEN"}, {"amends_execution_id": "f_a1#e1", "note": "token fix"}])
vec("B05 outcome-less amendment of f: Book/data stays pinned", "Book/data", "PINNED", "CLEAR")
receipts(launch + [{"execution_id": "e_a1#e1", "outcome": "LANDED GREEN"}, {"execution_id": "f_a1#e1", "outcome": "LANDED"}])
vec("C01 after both land: Book", "Book", "CLEAR", "CLEAR")
vec("C02 after both land: Book/data", "Book/data", "CLEAR", "CLEAR")
vec("C03 after both land: SP root", sp, "CLEAR", "CLEAR")
vec("C04 after both land: file", "Book/data/inner/rows.json", "CLEAR", "CLEAR")
vec("C05 after both land: M8", M8, "CLEAR", "CLEAR")
patched_wrong = [r["name"] for r in results if not r["patched_ok"]]
print("vectors", len(results), "wrong", wrong, "| patched wrong:", patched_wrong)

# generator need() check (D2): what the 3 substrings read, and a same-line-count strengthening evaluated on the cured bytes
SPD = "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable"
ng_src = open(SPD + "/Rev/tools/ngram7.py", encoding="utf-8").read()
ng_pre = open(SPD + "/Rev/phase0_fix_inputs/ngram7.pre_cure.py", encoding="utf-8").read()
gen = open(SPD + "/Rev/tools/gen_toolkit_rev.py", encoding="utf-8").read()
GFIND = '     and "attribution_strings() + LICENCE_STRINGS" in ng_src,\n'
GREPL = ('     and \'+ "|".join(re.escape(s) for s in attribution_strings() + LICENCE_STRINGS))\' in ng_src and \'.get("attribution")\' in ng_src'
         ' and \'raise SystemExit(f"ngram7: attribution.greek or attribution.english missing\' in ng_src and "re.I" not in ng_src.split("def device_key_pattern():")[1].split("def rows_from")[0],\n')
def cur_need(s): return "def attribution_strings():" in s and 'for k in ("greek", "english")' in s and "attribution_strings() + LICENCE_STRINGS" in s
def new_need(s): return ("def attribution_strings():" in s and 'for k in ("greek", "english")' in s
     and '+ "|".join(re.escape(s) for s in attribution_strings() + LICENCE_STRINGS))' in s and '.get("attribution")' in s
     and 'raise SystemExit(f"ngram7: attribution.greek or attribution.english missing' in s and "re.I" not in s.split("def device_key_pattern():")[1].split("def rows_from")[0])
mut_ci = ng_src.replace("attribution_strings() + LICENCE_STRINGS))", "attribution_strings() + LICENCE_STRINGS), re.I)")
mut_open = ng_src.replace('        raise SystemExit(f"ngram7: attribution.greek or attribution.english missing from {INVENTORY.name}")\n', '        return ()\n')
mut_noesc = ng_src.replace('"|".join(re.escape(s) for s in attribution_strings() + LICENCE_STRINGS)', '"|".join(list(attribution_strings() + LICENCE_STRINGS)')
assert mut_ci != ng_src and mut_open != ng_src and mut_noesc != ng_src
need_res = {"gen_find_count": gen.count(GFIND), "current_need_on_cured": cur_need(ng_src), "current_need_on_pre_cure": cur_need(ng_pre),
            "current_need_on_mutant_case_insensitive": cur_need(mut_ci), "current_need_on_mutant_fail_open": cur_need(mut_open), "current_need_on_mutant_no_escape": cur_need(mut_noesc),
            "new_need_on_cured": new_need(ng_src), "new_need_on_pre_cure": new_need(ng_pre),
            "new_need_on_mutant_case_insensitive": new_need(mut_ci), "new_need_on_mutant_fail_open": new_need(mut_open), "new_need_on_mutant_no_escape": new_need(mut_noesc),
            "replacement_line_count_delta": GREPL.count("\n") - GFIND.count("\n"), "find": GFIND, "replace": GREPL}
import ast
try: ast.parse("need(1\n" + GREPL + '     "x")\n'); need_res["replacement_parses"] = True
except SyntaxError as e: need_res["replacement_parses"] = str(e)
print({k: v for k, v in need_res.items() if k not in ("find", "replace")})
json.dump({"selftests": st, "vectors": results, "counts": {"vectors": len(results), "wrong": wrong, "patched_wrong": patched_wrong},
           "guard_correction": {"find": FIND, "replace": REPL, "find_count": src.count(FIND), "patched_sha256": hashlib.sha256(PATCHED.read_bytes()).hexdigest()},
           "need_check": need_res}, open(OUT / "guard_result.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
