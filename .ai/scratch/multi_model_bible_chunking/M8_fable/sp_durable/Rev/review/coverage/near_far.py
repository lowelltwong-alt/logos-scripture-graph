"""near_far.py BOOK.jsonl: every 'near side' / 'far side' in prose or tag; near must name a verse inside the row, far one outside it (first verse named after the word)."""
import json, re, sys, collections
C = collections.Counter(); bad = []
for l in open(sys.argv[1], encoding="utf-8"):
    r = json.loads(l); a, b = [tuple(map(int, x.replace("Rev.", "").split("."))) for x in r["span"].split("-")]
    for f, v in r.items():
        for s in ([v] if isinstance(v, str) else [str(x) for x in v] if isinstance(v, list) else []):
            for m in re.finditer(r"\[[\w-]*:(near|far)\]", s):
                w = re.match(r"(?:rp|sbl|web):Rev\.(\d+)\.(\d+)", s)
                if w: ok = (a <= (int(w[1]), int(w[2])) <= b) == (m[1] == "near"); C["tag", m[1], ok] += 1; ok or bad.append((r["span"], f, s[:90]))
            for m in re.finditer(r"\b(near|far) side\b", s, re.I):
                w = re.search(r"\b(\d{1,2})[:.](\d{1,2})\b", s[m.end():m.end() + 160])
                if not w: C["prose", m[1].lower(), "no verse"] += 1; continue
                ok = (a <= (int(w[1]), int(w[2])) <= b) == (m[1].lower() == "near"); C["prose", m[1].lower(), ok] += 1; ok or bad.append((r["span"], f, s[max(0, m.start() - 25):m.end() + 120]))
print(dict(C)); [print("  ", x) for x in bad]
