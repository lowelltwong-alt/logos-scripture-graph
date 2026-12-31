import json, subprocess, sys
from pathlib import Path
D = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad"); p = D / "rev_p0/pilot_check.py"; t = p.read_text(encoding="utf-8")
a = '            if (l.get("tier"), l.get("src")) not in have and not (l.get("tier") in'; assert t.count(a) == 1
t = t.replace(a, '''            if str(l.get("field", "")).startswith("book_occurrences") and l.get("tier") == "MEASURED" and ("MEASURED", None) in have and "words rows of this book whose lexeme_keys hold the key" in str(l.get("src")):
                n["method_text_as_src"] = n.get("method_text_as_src", 0) + 1; continue   # the extract gives no src here, only this method text
''' + a); p.write_text(t, encoding="utf-8", newline="\n")
def run(path, part):
    q = subprocess.run([sys.executable, "-I", "-X", "utf8", "-B", str(p), str(path), part], capture_output=True, text=True, encoding="utf-8", cwd=str(D / "rev_p0")); return q.returncode, q.stdout
o = D / "rev_r/lane_L2O_W6/lens_L2O_W6.json"; rc, s = run(o, "W6"); print("L2O W6 rc", rc); print("\n".join(x[:260] for x in s.splitlines() if x.startswith("  - "))[:2400])
print("L2O W4", run(D / "rev_r/lane_L2O_W4/lens_L2O_W4.json", "W4")[0], "L2 W6", run(D / "rev_r/lane_L2_W6/lens_L2_W6.json", "W6")[0])
def plant(fn, name):
    j = json.loads(o.read_text(encoding="utf-8")); k = [0]
    def walk(x):
        if isinstance(x, dict):
            if str(x.get("field", "")).startswith("book_occurrences") and "lexeme_keys" in str(x.get("src")) and not k[0]: fn(x); k[0] = 1
            for v in x.values(): walk(v)
        elif isinstance(x, list):
            for v in x: walk(v)
    walk(j); q = D / "rev_p0/_plant.json"; q.write_text(json.dumps(j, ensure_ascii=False), encoding="utf-8"); r = run(q, "W6"); print(name, "planted", k[0], "rc", r[0], [x[:150] for x in r[1].splitlines() if x.startswith("  - ")][:1]); q.unlink()
plant(lambda x: x.update(tier="REPORTED"), "wrong tier"); plant(lambda x: x.update(src="TBESG"), "wrong source")
