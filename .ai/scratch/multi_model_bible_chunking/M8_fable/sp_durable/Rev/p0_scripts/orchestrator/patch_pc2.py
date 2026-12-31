import json, shutil, subprocess, sys
from pathlib import Path
S = Path(sys.argv[1]); lensp = Path(sys.argv[2]); p = S / "pilot_check.py"
t = p.read_text(encoding="utf-8")
old = '"words rows of this book whose lexeme_keys hold the key" in str(l.get("src")):'
new = '("words rows of this book whose lexeme_keys hold the key" in str(l.get("src")) or (part + "_word_study.v1.jsonl") in str(l.get("src"))):'
assert t.count(old) == 1, t.count(old)
shutil.copyfile(p, S / "pilot_check.pre_w9_src.py")
p.write_text(t.replace(old, new), encoding="utf-8", newline="\n")
lens = json.loads(lensp.read_text(encoding="utf-8"))
def rows(o):
    if isinstance(o, dict):
        if {"row", "field", "tier", "src"} <= set(o) and str(o["field"]).startswith("book_occurrences") and "W9_word_study" in str(o["src"]): yield o
        for v in o.values(): yield from rows(v)
    elif isinstance(o, list):
        for v in o: yield from rows(v)
def run(name, mut):
    d = json.loads(lensp.read_text(encoding="utf-8")); r = list(rows(d)); 
    if mut: mut(r[0])
    f = S / ("plant_" + name + ".json"); f.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8", newline="\n")
    q = subprocess.run([sys.executable, "-I", "-X", "utf8", "-B", "pilot_check.py", str(f), "W9"], capture_output=True, text=True, encoding="utf-8", cwd=str(S))
    j = json.loads(q.stdout.splitlines()[0]); print(name, "rc", q.returncode, "problems", j["problems"], "rows matched", len(r))
run("unchanged", None)
run("wrong_tier", lambda l: l.__setitem__("tier", "REPORTED"))
run("wrong_source", lambda l: l.__setitem__("src", "A:REV.csv"))
run("other_part_extract", lambda l: l.__setitem__("src", "W8_word_study.v1.jsonl lemma row"))
