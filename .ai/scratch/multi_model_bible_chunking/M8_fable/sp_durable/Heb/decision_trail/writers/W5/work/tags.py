import json, subprocess, sys, os
W, rows = sys.argv[1], [json.loads(l) for l in open(sys.argv[2], encoding="utf-8")]
L = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb\lexical\lexical_layer.py"
tags = sorted({t for r in rows for t in r["strong_or_hebrew_tags_used"]})
bad = []
for t in tags:
    p = subprocess.run([sys.executable, "-I", "-X", "utf8", "-B", L, "lemma", "--book", "Heb", t], capture_output=True, text=True, encoding="utf-8")
    open(f"{W}/lem2_{t}.txt", "w", encoding="utf-8", newline="\n").write(p.stdout)
    if p.returncode or not p.stdout.strip(): bad.append((t, p.returncode, p.stderr[-120:]))
print(len(tags), "tags run; bad:", bad)
