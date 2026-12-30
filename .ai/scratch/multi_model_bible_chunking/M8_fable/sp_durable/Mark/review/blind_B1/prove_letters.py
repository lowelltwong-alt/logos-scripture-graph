"""Matthew's check_small_letters_any_book.py, as it stands, run on the bare-text papers of Mark. It knows packet pages, so both forms of our papers are first laid out as it wants them (references in place of numbers, SBL for SBLGNT, its own note, SBLGNT without its critical signs).
It looks for a repeated opening mark only inside one verse. A repeat at the head of a verse, which is where they stand, is looked for here, over the whole book.
usage, from sp_durable: prove_letters.py FULL_FOLDER SMALL_FOLDER MAP.json CHECK.py WORK_FOLDER OUT.json"""
import hashlib, json, re, shutil, subprocess, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); F, B, MP, CK, K, O = map(Path, sys.argv[1:7]); V = json.loads(MP.read_text(encoding="utf-8"))["verse"]; NOTE = re.search(r'NOTE = "(.*?)"; qd', CK.read_text(encoding="utf-8"))[1]
if K.exists(): shutil.rmtree(K)
for n, D in (("full", F), ("small", B)):
    (K / n).mkdir(parents=True)
    for p in sorted(D.glob("T*.md")):
        t = re.sub(r"(?m)^SBLGNT: ", "SBL: ", re.sub(r"(?m)^## (\d+)$", lambda m: "## " + V[m[1]], p.read_text(encoding="utf-8")))
        if n == "small": a, b = t.split("\n", 1); t = a + NOTE + "\n" + b
        (K / n / (p.stem + "_text.md")).write_text(t, encoding="utf-8", newline="\n")
(K / "sbl.txt").write_text(re.sub("[⸀⸁⸂⸃⸄⸅⟦⟧]", "", Path("Mark/Mark_sbl.txt").read_text(encoding="utf-8")), encoding="utf-8", newline="\n")
def run(small="small"): return json.loads(subprocess.run([sys.executable, "-B", str(CK), str(K / "full"), str(K / small), "Mark/Mark_rp.txt", str(K / "sbl.txt"), "Mark"], capture_output=True, text=True, encoding="utf-8").stdout)
def repeats(D):   # over the whole book, verse after verse: an opening double mark while one is open and no single-quoted saying has opened since
    W = {}; g = []; st = []
    for p in sorted(D.glob("*.md")): W.update((m[1], m[2]) for m in re.finditer(r"(?m)^## (\S+)\nRP: .*\nSBL: .*\nWEB: (.*)$", p.read_text(encoding="utf-8")))
    assert set(W) == set(V.values())
    for v in V.values():
        s = W[v]
        for i, c in enumerate(s):
            if c in "“‘":
                if st and st[-1] == c: g.append(v)
                else: st.append(c)
            elif c == "”" and st and st[-1] == "“": st.pop()
            elif c == "’" and st and st[-1] == "‘" and not s[i + 1:i + 2].isalpha(): st.pop()
    return g
o = {"matthews_check": run(), "matthews_check_sha256": hashlib.sha256(CK.read_bytes()).hexdigest(), "repeats_over_the_whole_book": {"in the text as printed": repeats(K / "full"), "in the papers": repeats(K / "small")}}; tests = {}
def plant(name, fn, one, f="T03_text.md"):
    q = K / "bad"; shutil.rmtree(q, ignore_errors=True); shutil.copytree(K / "small", q); s = (q / f).read_text(encoding="utf-8"); z = fn(s); assert z != s, name; (q / f).write_text(z, encoding="utf-8", newline="\n"); tests[name] = {"matthews check finds it": run("bad")["status"] == "FAIL", "the whole-book look finds it": bool(repeats(q)) if one else None}
plant("a Greek letter changed", lambda s: s.replace("RP: κ", "RP: λ", 1), 0); plant("an English word changed", lambda s: s.replace(" the ", " a ", 1), 0); plant("a line gone", lambda s: s.replace("\n\n", "\n", 1), 0)
plant("the repeat at the head of 9:42 put back", lambda s: re.sub(r"(?m)(^## 9:42\nRP: .*\nSBL: .*\nWEB: )", r"\1“", s, count=1), 1, next(p.name for p in sorted((K / "small").glob("*.md")) if "\n## 9:42\n" in p.read_text(encoding="utf-8")))
o["planted_faults"] = tests; ok = o["matthews_check"]["status"] == "PASS" and not o["repeats_over_the_whole_book"]["in the papers"] and all(any(x.values()) for x in tests.values()); o["holds"] = ok
O.write_bytes((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print(json.dumps(o, ensure_ascii=False)); sys.exit(not ok)
