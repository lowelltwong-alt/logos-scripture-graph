import json, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W8\work"
WEB, ch = {}, 0
for l in open(SP + "\\Rev_web_clean.txt", encoding="utf-8-sig").read().split("\n"):
    m = re.match(r"^=+ REVELATION (\d+) =+", l)
    if m:
        ch = int(m.group(1)); continue
    m = re.match(r"^\[v\] (\d+) (.*)$", l)
    if m:
        WEB[(ch, int(m.group(1)))] = m.group(2)
print("WEB verses:", len(WEB))
print("18:2 has quote:", "Fallen, fallen is Babylon the great" in WEB[(18, 2)], "| 19:3 has quote:", "A second said" in WEB[(19, 3)])
def mk(k):
    return "".join(c for c in WEB.get(k, "") if c in "\u201c\u201d\u2018\u2019\"")
print("18:", " ".join("%d[%s]" % (v, mk((18, v))) for v in range(1, 25)))
print("19:", " ".join("%d[%s]" % (v, mk((19, v))) for v in range(1, 11)))
print("19:7 tail:", WEB[(19, 7)][-40:], "|| 18:20 tail:", WEB[(18, 20)][-40:])
R = json.load(open(W + "\\W8_rows.jsonl.validator_report.json", encoding="utf-8-sig"))
for f in R["universals"]["flags"]:
    print("UNIV", f.get("path"), "|", f.get("claim"))
print("REGISTER by_class:", R["register"].get("by_class"))
