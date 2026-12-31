import json, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = SP + "\\Rev\\"
st = open(R + "book_strategy_Rev.md", encoding="utf-8").read().split("\n")
print("STRATEGY lines", len(st))
sec = ""
pat = re.compile(r"4:1\b|4:2\b|4:8|4:9|4:10|4:11|5:1\b|5:2\b|5:5|5:6|5:9|5:10|5:11|5:12|5:13|5:14|legein|limit \(a\)|ruling 3|medium_low|whole-chapter|three to nine|1:10")
for i, l in enumerate(st, 1):
    if l.startswith("#"):
        sec = l[:60]
    if sec.startswith(("## §8", "## §10", "## §11")):
        continue
    if pat.search(l):
        print("[%d] {%s} %s" % (i, sec[:30], l[:1500]))
pl = json.load(open(R + "strategy_plan_Rev.json", encoding="utf-8"))
print("\nPLAN keys", list(pl.keys()))
s = json.dumps(pl, ensure_ascii=False)
def walk(o, path=""):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == "cal_no_onset" or (isinstance(v, str) and "cal_no_onset" in v and len(path) < 60):
                print("PLAN", path + "/" + k, json.dumps(v, ensure_ascii=False)[:3500])
            walk(v, path + "/" + str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            if isinstance(v, dict) and any(x == "cal_no_onset" for x in v.values() if isinstance(x, str)):
                print("PLAN", path, i, json.dumps(v, ensure_ascii=False)[:3500])
            walk(v, path + "[%d]" % i)
walk(pl)
inv = json.load(open(R + "rev_device_inventory.json", encoding="utf-8"))
print("\nINV keys", {k: type(v).__name__ for k, v in inv.items()})
for k, v in inv.items():
    print(" ", k, json.dumps(v, ensure_ascii=False)[:500])
