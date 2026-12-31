"""Q8: the colour word at 6:4 and 12:3 in both witnesses, what the word-study extracts report for the tokens,
and every row of the draft book whose own words name the colour."""
import json, os, re, unicodedata
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBQ2\work"
ROWFILES = ["W1_rows.jsonl", "W2_rows.jsonl", "W3_rows.jsonl", "draft_W4_rows.jsonl", "W5_rows.jsonl",
            "draft_W6_rows.jsonl", "W7_rows.jsonl", "W8_rows.jsonl", "W9_rows.jsonl", "W10_rows.jsonl"]
def strip(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c)).lower()
def wit(fn):
    d = {}
    with open(os.path.join(SP, "Rev", fn), "r", encoding="utf-8") as f:
        for line in f:
            m = re.match(r"^(Rev\.\d+\.\d+)\t(.*)$", line.rstrip("\n"))
            if m:
                d[m.group(1)] = m.group(2)
    return d
rp, sbl = wit("Rev_rp.txt"), wit("Rev_sbl.txt")
for v in ("Rev.6.4", "Rev.12.3"):
    for name, w in (("RP", rp), ("SBL", sbl)):
        toks = w[v].split()
        idx = [i for i, t in enumerate(toks) if strip(t).strip(",.·;⸀⸁⸂⸃").startswith("πυρ")]
        print(v, name, "tokens", len(toks), "| colour token index", idx, "| window:", " ".join(toks[max(0, idx[0] - 3): idx[0] + 4]) if idx else "none")
    print("   one-rho form in RP:", "πυρο" in strip(rp[v]), "| two-rho form in SBL:", "πυρρο" in strip(sbl[v]))
print("-- every verse of either witness holding the stem (accent-stripped 'πυρρ' or token 'πυρος'):")
for name, w in (("RP", rp), ("SBL", sbl)):
    print("  ", name, [v for v in w if "πυρρ" in strip(w[v])], "| token πυρος:", [v for v in w if re.search(r"(^|\s)πυρος($|[\s,.·;])", strip(w[v]))])
def scan(fn, verse):
    n = 0
    with open(os.path.join(SP, "Rev", "review", "extracts", fn), "r", encoding="utf-8") as f:
        for line in f:
            if verse not in line:
                continue
            try:
                o = json.loads(line)
            except Exception:
                continue
            flat = json.dumps(o, ensure_ascii=False)
            vals = [x for x in o.values() if isinstance(x, str)]
            if not any(strip(x).startswith("πυρ") for x in vals):
                continue
            if not any(isinstance(x, str) and verse in x and len(x) < 40 for x in vals):
                continue
            n += 1
            small = {k: (x if not isinstance(x, (dict, list)) else json.dumps(x, ensure_ascii=False)[:160]) for k, x in o.items()}
            print("  ", fn[:2], json.dumps(small, ensure_ascii=False)[:900])
    print("   word rows printed for", verse, ":", n)
scan("W4_word_study.v1.jsonl", "Rev.6.4")
scan("W6_word_study.v1.jsonl", "Rev.12.3")
print("-- rows whose fields hold the English colour word or 'fiery' / 'of fire':")
for fn in ROWFILES:
    with open(os.path.join(WORK, fn), "r", encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            r = json.loads(line)
            for k, x in r.items():
                t = x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)
                for m in re.finditer(r"\b(red|fiery|of fire|scarlet)\b", t):
                    print("  ", r["decision_id"], r["span"], k, "…" + t[max(0, m.start() - 60): m.end() + 40].replace("\n", " ") + "…")
for rid, fn in (("W4-002", "draft_W4_rows.jsonl"), ("W6-002", "draft_W6_rows.jsonl")):
    with open(os.path.join(WORK, fn), "r", encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            if r["decision_id"] == rid:
                allt = json.dumps(r, ensure_ascii=False)
                print(rid, "title:", r["literature_type_guess"], "| count 'the red horse' in title:", r["literature_type_guess"].count("the red horse"),
                      "| one-rho token in row:", strip(allt).count("πυρος"), "| two-rho token in row:", strip(allt).count("πυρρος"), "| 'Rev.12.3' tokens:", allt.count("Rev.12.3"), "| 'δράκων' in row:", allt.count("δράκων"))
