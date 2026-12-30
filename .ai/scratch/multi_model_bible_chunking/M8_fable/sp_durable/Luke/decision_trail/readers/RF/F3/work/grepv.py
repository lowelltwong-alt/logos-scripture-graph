import sys, io, unicodedata
p = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Luke\Luke_rp.txt"
lines = io.open(p, encoding="utf-8").read().splitlines()
print("FORMAT:", repr(lines[0][:90]))
def norm(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    return s.lower().replace(",", "").replace("’", "'")
for pat in sys.argv[1:]:
    n = norm(pat)
    hits = [l for l in lines if n in norm(l)]
    print("==", pat, len(hits))
    for h in hits:
        i = norm(h).find(n)
        print("   ", h[:14].strip(), "|", h[max(0, i - 25): i + 60] if i > 25 else h[:90])
