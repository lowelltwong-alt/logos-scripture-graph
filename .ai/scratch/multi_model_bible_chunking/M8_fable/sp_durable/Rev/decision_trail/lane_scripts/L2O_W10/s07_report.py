import json
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W10\work"
rep = json.load(open(W + r"\W10_rows.jsonl.validator_report.json", encoding="utf-8"))
print("top keys", list(rep.keys()))
mem = rep
for name in ("refs_mirror", "universals", "register"):
    m = mem.get(name) if isinstance(mem, dict) else None
    s = json.dumps(m, ensure_ascii=False)
    print("==", name, len(s)); print(s[:1100])
# extract layer for two sbl tokens
X = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\review\extracts\W10_word_study.v1.jsonl"
want = ("ἔπεσα", "εἶπέν", "Κἀγὼ", "Ἰωάννης", "Ἰησοῦς", "ἐγὼ")
with open(X, encoding="utf-8") as f:
    for line in f:
        if line.startswith('{"id"'):
            r = json.loads(line)
            if r["ref"] in ("Rev.22.6", "Rev.22.8", "Rev.22.16", "Rev.22.18") and r["token"].strip("⸀,.·") in want:
                print(r["id"], r["token"], r["parse_code"], (r.get("parse_decoded") or {}).get("summary"), r["lemma"]["value"], r["lemma"]["src"], r.get("lexeme_keys"), r.get("contested_keys"), (r.get("twin") or {}).get("value"))
