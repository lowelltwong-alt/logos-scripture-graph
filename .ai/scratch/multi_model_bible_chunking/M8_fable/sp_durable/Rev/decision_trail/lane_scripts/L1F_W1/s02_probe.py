# Lane L1F W1: dump the rows (wrapped), the ledger ranges, and a structure probe of the JSON pins to work\.
import json

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
M8 = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W1\work"


def wrap(s, width=230):
    out = []
    for para in s.split("\n"):
        line = ""
        for w in para.split(" "):
            if line and len(line) + 1 + len(w) > width:
                out.append(line)
                line = "    " + w
            else:
                line = w if not line else line + " " + w
        out.append(line)
    return "\n".join(out)


def wr(name, text):
    with open(WORK + "\\" + name, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(name, len(text.encode("utf-8")), "bytes", text.count("\n"), "lines")


# rows dump
rows = [json.loads(l) for l in open(WORK + r"\W1_rows.jsonl", encoding="utf-8").read().split("\n") if l.strip()]
buf = []
for r in rows:
    buf.append("=" * 20 + " " + str(r.get("decision_id")) + " (" + str(len(r)) + " fields)")
    for k, v in r.items():
        if isinstance(v, str):
            buf.append("[" + k + "] (str, " + str(len(v)) + " chars) " + wrap(v))
        else:
            buf.append("[" + k + "] (" + type(v).__name__ + ") " + wrap(json.dumps(v, ensure_ascii=False)))
wr("rows_dump.txt", "\n".join(buf) + "\n")
print("row ids", [r.get("decision_id") for r in rows])
print("field names", list(rows[0].keys()))
print("same keys in every row", all(list(r.keys()) == list(rows[0].keys()) for r in rows))

# ledger ranges
led = open(M8 + r"\ERROR_PATTERN_LEDGER.v1.md", encoding="utf-8").read().split("\n")
buf = []
for a, b in ((3412, 3434), (3974, 4012), (4132, 4163)):
    buf.append("---- ledger " + str(a) + "-" + str(b))
    for i in range(a, b + 1):
        buf.append(str(i) + " " + wrap(led[i - 1]))
wr("ledger_ranges.txt", "\n".join(buf) + "\n")


# JSON structure probe
def summ(o, name, depth, maxd, out):
    pad = "  " * depth
    if isinstance(o, dict):
        out.append(pad + name + ": dict(" + str(len(o)) + ") keys=" + ", ".join(list(map(str, o.keys()))[:40]))
        if depth < maxd:
            for i, (k, v) in enumerate(o.items()):
                if i >= 14:
                    out.append(pad + "  ...")
                    break
                summ(v, str(k), depth + 1, maxd, out)
    elif isinstance(o, list):
        out.append(pad + name + ": list(" + str(len(o)) + ")")
        if o and depth < maxd:
            summ(o[0], "[0]", depth + 1, maxd, out)
    else:
        s = json.dumps(o, ensure_ascii=False)
        out.append(pad + name + ": " + (s if len(s) <= 160 else s[:160] + "...<" + str(len(s)) + ">"))


out = []
for rel, maxd in (
    (r"\Rev\strategy_plan_Rev.json", 3),
    (r"\Rev\pmarks_Rev.json", 3),
    (r"\Rev\web_greek_offset_map.json", 3),
    (r"\Rev\verse_inventory.json", 1),
    (r"\Rev\rev_device_inventory.json", 3),
    (r"\Rev\rev_web_departures.v1.json", 3),
):
    o = json.load(open(SP + rel, encoding="utf-8"))
    out.append("#### " + rel)
    summ(o, "root", 0, maxd, out)
for rel, key in (
    (r"\Rev\phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"),
    (r"\Rev\phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"),
    (r"\Rev\phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings"),
):
    o = json.load(open(SP + rel, encoding="utf-8"))[key]
    out.append("#### " + rel + " :: " + key + " (" + str(len(json.dumps(o, ensure_ascii=False))) + " chars)")
    summ(o, key, 0, 2, out)
wr("probe.txt", "\n".join(wrap(x) for x in out) + "\n")
