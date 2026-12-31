import json, re
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
pat = re.compile(r"\b(Catholic|Protestant|Orthodox|Reformed|Lutheran|Anglican|Baptist|evangelical|dispensational\w*|preterist\w*|futurist\w*|historicist\w*|idealist\w*|(a|pre|post)-?millenni\w*|rapture|Church Fathers?|patristic|Augustine|Irenaeus|Origen|Jerome|Chrysostom|Tyconius|Victorinus|Andreas|Oecumenius|Luther|Calvin|tradition(al|s)?|church(es)? (hold|read|teach)\w*|school(s)? of)\b", re.I)
hits = []; files = 0
for i in range(1, 11):
    P = "W%d" % i; a = SP / ("Rev/review/accepted/%s_rows.jsonl" % P); f = a if a.exists() else SP / ("Rev/writer_landed/%s/%s_rows.jsonl" % (P, P)); files += 1
    for l in f.read_text(encoding="utf-8").splitlines():
        r = json.loads(l)
        for k, v in r.items():
            for m in pat.finditer(json.dumps(v, ensure_ascii=False)):
                s = json.dumps(v, ensure_ascii=False); hits.append((r["span"], k, m.group(0), s[max(0, m.start() - 110): m.end() + 110].replace("\\n", " ")))
print("files", files, "hits", len(hits))
from collections import Counter
print(Counter(h[2].lower() for h in hits).most_common(12))
for h in hits[:40]: print(h[0], h[1], "|", h[2], "|", h[3][:260])
