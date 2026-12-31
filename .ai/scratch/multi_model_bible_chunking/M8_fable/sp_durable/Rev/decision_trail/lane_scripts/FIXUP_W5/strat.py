import json, re
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_FIXUP_W5\work"
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
s = open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8").read()
parts = re.split(r"(?m)^(?=## )", s)
for p in parts:
    h = p.split("\n", 1)[0]
    print("HEAD", h, len(p))
for p in parts:
    h = p.split("\n", 1)[0]
    if re.match(r"## §?(2|6|10|11)\b", h) or re.match(r"## §(2|6|10|11)\b", h):
        print(p)
    elif re.match(r"## §5\b", h):
        for l in p.split("\n"):
            if re.search(r"\b8:[5-7]\b|8:12/8:13|P16", l):
                print("S5>", l)
    elif re.match(r"## §7\b", h):
        for l in p.split("\n"):
            if re.search(r"\b8:[6-7]\b|one-verse", l):
                print("S7>", l)
led = open(SP + r"\..\ERROR_PATTERN_LEDGER.v1.md", encoding="utf-8").read().split("\n")
print("LEDGER 3412-3434"); print("\n".join(led[3411:3434]))
