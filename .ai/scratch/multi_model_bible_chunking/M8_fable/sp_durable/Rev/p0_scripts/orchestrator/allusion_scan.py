import json, re
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
P = re.compile(r"\b(allu\w+|echo\w*|quot(es|ing|ation of)|Old Testament|Hebrew Bible|Septuagint|LXX|Genesis|Exodus|Leviticus|Numbers|Deuteronomy|Psalm\w*|Isaiah|Jeremiah|Ezekiel|Daniel|Hosea|Joel|Amos|Zechariah|Malachi|Gospel|Paul\w*|Jewish|Judaism|Greco-Roman|Roman|Rome|Nero|Domitian|emperor\w*|imperial|first.century|historical(ly)?|background|readers?|interpret\w*|common(ly)?|widely|usually|traditional\w*|symbol\w*|represent\w*|stands for|signif(y|ies)|meaning of|means that|identif\w+)\b", re.I)
n = 0
for i in range(1, 11):
    W = "W%d" % i; a = SP / ("Rev/review/accepted/%s_rows.jsonl" % W); f = a if a.exists() else SP / ("Rev/writer_landed/%s/%s_rows.jsonl" % (W, W))
    for l in f.read_text(encoding="utf-8").splitlines():
        r = json.loads(l)
        for k, v in r.items():
            if not isinstance(v, str) or k in ("decision_id", "book", "model_id", "span", "confidence", "unit_type", "parent_collection"): continue
            for s in re.split(r"(?<=[.)])\s+(?=[A-Z\u0391-\u03A9])", v):
                m = P.search(s)
                if m and not re.search(r"\binterpretation\b (row|type|example)|type oracle|reader (may|would)|\bthe reader\b", s): n += 1; print(n, r["span"], k, "|", m.group(0), "|", s[:330])
