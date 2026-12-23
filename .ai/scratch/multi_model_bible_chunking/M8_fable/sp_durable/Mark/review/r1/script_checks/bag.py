import collections, json, re, sys
src = open(sys.argv[1] + "/editions.py", encoding="utf-8").read().split("R = [json")[0]; exec(src)
E = json.load(open(sys.argv[1] + "/out.json", encoding="utf-8")); bag = lambda k, v: collections.Counter(T[k].get(v, "").split())
print("ORDER CLAIMS")
for e in E:
    q = e["sentence"]
    if re.search(r"(?i)another (word )?order|different order|same words|word order", q):
        for v in {cv(x) for x in re.findall(r"(?:sbl:|rp:)Mark\.(\d+\.\d+)", q)} or {cv(x) for x in re.findall(r"\d+:\d+", q)}:
            d = bag("rp", v); d.subtract(bag("sbl", v)); d = {k: c for k, c in d.items() if c}; print(" ", e["row"], "%d:%d" % v, q[:110].replace("\n", " "), "| verse differs by", dict(list(d.items())[:6]))
n = collections.Counter(); print("WORDS ONLY")
for e in E:
    if e["class"] != "words": continue
    q = e["sentence"]
    if re.search(r"MEASURED", q): n["count, checked in the fact sweep"] += 1
    elif re.search(r"\(EXTRACTED: (both|Mark_)|\(both|EXTRACTED: SBLGNT text|both texts\)|sbl:Mark", q) and not re.search(r"SBLGNT (has|reads|prints|lacks|omits|gives|names)|differ|lacks|without|adds|same|alike|both editions|both witnesses|in both", q.split("(EXTRACTED")[0]): n["only the source label names the edition"] += 1
    else: n["read"] += 1; e["r"] = 1
print(dict(n)); open(sys.argv[1] + "/read.txt", "w", encoding="utf-8").write("\n".join("%s | %s" % (e["row"], e["sentence"]) for e in E if e.get("r")))
