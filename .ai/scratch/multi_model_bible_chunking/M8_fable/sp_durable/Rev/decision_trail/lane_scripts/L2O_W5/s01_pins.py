import hashlib, json, re, shutil
M8 = "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable"
SP = M8 + "/sp_durable"
OUT = "C:/Users/lowel/AppData/Local/Temp/claude/s/436798171448/scratchpad/rev_r/lane_L2O_W5"
brief = open(SP + "/Rev/review/BRIEF_L2O_W5.md", encoding="utf-8").read()
sec = brief.split("## PINNED INPUTS")[1].split("How you may use each input")[0]
pins = re.findall(r"^\| `SP\\(.+?)` \| `([0-9a-f]{64})` \|$", sec, re.M)
ok = 0
out = []
for p, d in pins:
    path = (SP + "/" + p.replace("\\", "/")).replace("/sp_durable/../", "/")
    b = open(path, "rb").read()
    h = hashlib.sha256(b).hexdigest()
    m = h == d
    ok += m
    out.append({"path": path, "pin": d, "got": h, "match": m})
    if not m:
        print("MISMATCH", path, h)
print("pins", len(pins), "matched", ok)
open(OUT + "/work/pins.json", "w", encoding="utf-8", newline="\n").write(json.dumps(out, indent=1))
shutil.copyfile(SP + "/Rev/writer_landed/W5/W5_rows.jsonl", OUT + "/work/W5_rows.jsonl")
rows = [json.loads(l) for l in open(OUT + "/work/W5_rows.jsonl", encoding="utf-8")]
print(len(rows), list(rows[0].keys()), len(rows[0]))
for r in rows:
    print(r["decision_id"], r["span"], r["unit_type"], r["confidence"], r["parent_collection"][:4], len(json.dumps(r, ensure_ascii=False)))
with open(OUT + "/work/w5_text.txt", "w", encoding="utf-8", newline="\n") as f:
    rp = dict(l.rstrip("\n").split("\t", 1) for l in open(SP + "/Rev/Rev_rp.txt", encoding="utf-8") if "\t" in l)
    sb = dict(l.rstrip("\n").split("\t", 1) for l in open(SP + "/Rev/Rev_sbl.txt", encoding="utf-8") if "\t" in l)
    wb = dict(l.rstrip("\n").split("\t", 1) for l in open(SP + "/Rev/Rev_web_clean.txt", encoding="utf-8") if "\t" in l)
    for k in rp:
        c, v = map(int, k.split(".")[1:])
        if (8, 1) <= (c, v) <= (11, 19):
            f.write(f"{k}\nR {rp[k]}\nS {sb.get(k)}\nW {wb.get(k)}\n")
