import re, sys
f = sys.argv[1]; pat = re.compile(sys.argv[2])
P = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Matt\Matt_" + f + ".txt"
n = 0
for line in open(P, encoding="utf-8"):
    if pat.search(line):
        n += 1
        print(line.strip()[:int(sys.argv[3]) if len(sys.argv) > 3 else 160])
print("COUNT", n)
