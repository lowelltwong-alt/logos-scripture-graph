"""Do Rom V1's attribution-line masking and the NG2 literals in ngram7.py loosen the 7-gram gate? Read-only on SP; writes only in OUT.

Runs the pre-V1 pre-image and the installed ngram7.py side by side.
REAL rows (the nine landed parts):
  R1  the new tool finds no (gram, row) pair the old one did not (masking only breaks segments);
  R2  every (gram, row) pair the new tool drops holds at least one token of an exact attribution line of that row;
  R3  every row that loses a pair holds an exact attribution line (so nothing is masked in a row without one).
SYNTHETIC rows (10 rows = the gate), unique filler per row:
  S1  a shared authored sentence, no attribution line: RED before and after;
  S2  only the exact attribution lines shared: RED before, GREEN after (the intended narrowing);
  S3  exact lines followed by a shared authored sentence: still RED after, on grams of the authored sentence;
  S4  a salted English line (one word changed) shared: RED after (not masked, counts as prose);
  S5  the English line in another letter case shared: RED after (the match is case-sensitive).
NG2 (class BOSS amendment): R2 and R3 count the five literals as well as the lines, and
  N0  the tool's literals are exactly the installed amendment's;
  N1-N5  must fail: salted statement, statement without its tier word, authored sentence, authored sentence ending in a
         literal, reworded label; N6 a re-cased statement; all RED after;
  N7, N8  must pass: only the exact statement, or only an exact label and pilcrow clause, shared: GREEN after.
usage: test_ngram7_mask.py OUT_DIR   (exit 0 = every check holds)
"""
import json, re, subprocess, sys
from pathlib import Path

SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
TOOLS = SP / "Rom" / "tools"
NEW, OLD = TOOLS / "ngram7.py", TOOLS / "ngram7.py.pre_6d2dd1e9e919"
OUT = Path(sys.argv[1])
if not OUT.is_absolute() or OUT.resolve().drive.startswith("\\\\") or OUT.resolve().is_relative_to(SP.resolve().parent):
    sys.exit("REFUSED: OUT_DIR must be an absolute path outside M8_fable (E-67)")
OUT.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(TOOLS))
sys.dont_write_bytecode = True
from rom_lib import norm_english  # noqa: E402

ATTR = json.loads((SP / "Rom" / "rom_device_inventory.json").read_text(encoding="utf-8"))["attribution"]
GK, EN = ATTR["greek"], ATTR["english"]
import ngram7  # noqa: E402  (NG2: its literals are compared with the installed amendment)
LIT = json.loads((SP / "Rom/review/landed/ruling_TB_BOOK_NG2_amendment.json").read_text(encoding="utf-8"))["tool_rule"]["what_is_masked"]
toks = lambda s: re.findall(r"[a-z]+", norm_english(s).lower())  # noqa: E731
ATTR_TOKS = set(toks(GK)) | set(toks(EN))
RES = []


def run(tool, files, dump):
    cmd = [sys.executable, "-B", str(tool)] + [str(f) for f in files] + (["--dump-grams"] if dump else [])
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    return json.loads(r.stdout)


def check(name, ok, detail):
    RES.append({"check": name, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name, json.dumps(detail, ensure_ascii=False)[:230])


def strings(o):
    if isinstance(o, dict):
        for v in o.values():
            yield from strings(v)
    elif isinstance(o, list):
        for v in o:
            yield from strings(v)
    elif isinstance(o, str):
        yield o


# ---- real rows
files = [SP / "Rom" / "writer" / ("W%d_rows.jsonl" % i) for i in range(1, 10)]
rows = {}
for f in files:
    for ln in f.read_text(encoding="utf-8").splitlines():
        if ln.strip():
            r = json.loads(ln)
            rows[r["decision_id"]] = r
has_line = {rid: any(GK in s or EN in s or any(x in s for x in LIT) for s in strings(r)) for rid, r in rows.items()}
n_gk = sum(s.count(GK) for r in rows.values() for s in strings(r))
n_en = sum(s.count(EN) for r in rows.values() for s in strings(r))
go, gn = run(OLD, files, True), run(NEW, files, True)
old_pairs = {(g, rid) for g, ids in go.items() for rid in ids}
new_pairs = {(g, rid) for g, ids in gn.items() for rid in ids}
added, dropped = new_pairs - old_pairs, old_pairs - new_pairs
check("R1 new finds no pair the old did not", not added, {"added": len(added), "sample": sorted(added)[:2]})
no_tok = [(g, rid) for g, rid in dropped if not (set(g.split()) & (ATTR_TOKS | {t for x in LIT for t in toks(x)}))]
check("R2 every dropped pair holds an attribution-line token", not no_tok,
      {"dropped": len(dropped), "without_token": len(no_tok), "sample": no_tok[:2]})
no_line = sorted({rid for _, rid in dropped if not has_line[rid]})
check("R3 every row that loses a pair holds an exact line", not no_line,
      {"rows_losing": len({rid for _, rid in dropped}), "without_line": no_line[:5]})
so, sn = run(OLD, files, False), run(NEW, files, False)
real = {"rows": len(rows), "rows_with_exact_line": sum(has_line.values()), "greek_line_occurrences": n_gk,
        "english_line_occurrences": n_en, "old_status": so["status"], "old_offending": len(so["offending_7grams"]),
        "new_status": sn["status"], "new_offending": len(sn["offending_7grams"]),
        "pairs_old": len(old_pairs), "pairs_new": len(new_pairs), "pairs_dropped": len(dropped)}
print("REAL", json.dumps(real))

# ---- synthetic rows
AUTH = "zorvath quimble drestan polvary munchet brisald tovrenic halpsom wexilar joddrin nampreth cuvaldo"
SALT = EN.replace(EN.split()[1], "zzsalted", 1)
assert SALT != EN and len(toks(EN)) >= 7 and len(toks(AUTH)) == 12


def synth(tag, shared):
    f = OUT / ("syn_%s.jsonl" % tag)
    out = []
    for i in range(10):
        a = "".join(chr(97 + int(c)) for c in "%02d" % i)
        fill = " ".join("u%s%sx" % (a, chr(97 + k)) for k in range(9))
        out.append(json.dumps({"decision_id": "S%s-%03d" % (tag, i), "rationale": fill + " " + shared + " " + fill[::-1]},
                              ensure_ascii=False))
    f.write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    return run(OLD, [f], False), run(NEW, [f], False)


o, n = synth("1", AUTH)
check("S1 shared authored sentence is RED before and after", o["status"] == "RED" == n["status"],
      {"old": len(o["offending_7grams"]), "new": len(n["offending_7grams"])})
o, n = synth("2", GK + " " + EN)
check("S2 only the exact lines shared: RED before, GREEN after", o["status"] == "RED" and n["status"] == "GREEN",
      {"old": len(o["offending_7grams"]), "new": len(n["offending_7grams"])})
o, n = synth("3", GK + " " + EN + " " + AUTH)
auth_grams = {" ".join(toks(AUTH)[i:i + 7]) for i in range(6)}
got = {x["gram"] for x in n["offending_7grams"]}
check("S3 authored sentence beside the lines is still RED", n["status"] == "RED" and auth_grams <= got,
      {"new": len(got), "authored_grams_caught": len(auth_grams & got), "of": len(auth_grams)})
o, n = synth("4", SALT)
check("S4 a salted line counts as prose (RED after)", n["status"] == "RED", {"old": o["status"], "new": n["status"]})
o, n = synth("5", EN.swapcase())
check("S5 another letter case is not masked (RED after)", n["status"] == "RED", {"old": o["status"], "new": n["status"]})

check("N0 the tool's literals are the amendment's", list(ngram7.NG2_LITERALS) == LIT, {"n": len(LIT)})
R3S = "The " + LIT[0] + "."
PIL = "An " + LIT[2] + " 3:1 and"
for i, (nm, txt, want) in enumerate([
        ("a salted statement", "The traditions holding each reading are not named here, since no reception source is staged (UNAVAILABLE).", "RED"),
        ("the statement without its tier word", R3S.replace(" (UNAVAILABLE)", ""), "RED"),
        ("an authored sentence with no literal", AUTH, "RED"),
        ("an authored sentence that ends in a literal", AUTH + " " + LIT[2], "RED"),
        ("a reworded label", "SBLGNT sign verses in the span, given here as a bare location list", "RED"),
        ("the statement in another letter case", R3S.swapcase(), "RED"),
        ("only the exact statement", R3S, "GREEN"),
        ("only an exact label and pilcrow clause", "SBLGNT sign verses in the span, " + LIT[1] + ": none (EXTRACTED). " + PIL, "GREEN")], 1):
    o, n = synth("n%d" % i, txt if i < 8 else txt.replace("SBLGNT sign verses in the span, ", "Sign verses here, "))
    check("N%d %s shared: %s after" % (i, nm, want), o["status"] == "RED" and n["status"] == want, {"old": o["status"], "new": n["status"], "left": len(n["offending_7grams"])})

ok = all(r["ok"] for r in RES)
(OUT / "ngram7_mask_test.json").write_text(json.dumps({"real": real, "checks": RES, "all_ok": ok}, indent=1, ensure_ascii=False),
                                           encoding="utf-8", newline="\n")
print("CHECKS", len(RES), "FAILED", sum(not r["ok"] for r in RES))
sys.exit(0 if ok else 1)
