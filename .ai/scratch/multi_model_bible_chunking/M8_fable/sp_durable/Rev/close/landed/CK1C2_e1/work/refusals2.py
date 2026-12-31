"""E-65 refusal on D3 (no other_book_ok in the shared kit), mirror only; the spec is restored by its bytes."""
import json, os, subprocess, sys
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1C2"
MSP = os.path.join(OUT, "mirror", "M8_fable", "sp_durable")
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
rel = os.path.join(MSP, "Rev", "review", "lane_spec_D3.json")
orig = open(rel, "rb").read()
R = []
for cid, word in (("R2b", "Hebrews"), ("R3b", "Acts"), ("R4b", "Job"), ("R4c", "Mark"), ("R4d", "Ruth")):
    d = json.loads(orig.decode("utf-8"))
    d["title"] = d["title"] + " and the " + word + " close"
    open(rel, "wb").write((json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode())
    p = subprocess.run([sys.executable, "-B", "Rev/review/build_close_launch_rev.py", "--spec", "lane_spec_D3.json", "--dry-run", "--scr",
                        os.path.join(OUT, "refusal_scr", cid)], cwd=MSP, capture_output=True, text=True, encoding="utf-8", errors="replace", env=ENV)
    txt = (p.stderr + p.stdout).strip()
    R.append({"id": cid, "case": "D3 brief whose title names another book: %s (E-65)" % word, "rc": p.returncode,
              "refused": p.returncode != 0 and "names another book" in txt, "said": txt[-160:]})
open(rel, "wb").write(orig)
R.append({"spec_restored": open(rel, "rb").read() == orig})
old = json.load(open(os.path.join(OUT, "work", "refusals.json"), encoding="utf-8"))
json.dump(old + R, open(os.path.join(OUT, "work", "refusals.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
for r in R:
    print(json.dumps(r, ensure_ascii=False)[:300])
