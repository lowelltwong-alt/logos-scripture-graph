import json, hashlib
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_PBRW4"
W = OUT + "\\work"
fr = json.load(open(SP + r"\Rev\review\landed\ruling_PB_W4.json", encoding="utf-8"))
print("first ruling keys", list(fr.keys()))
print("verdict", fr.get("verdict"), "n rulings", len(fr.get("rulings", [])), "n corr", len(fr.get("corrections_in_order", [])))
br = fr.get("boundary_rulings")
print("boundary_rulings", None if br is None else len(br))
mine = json.load(open(OUT + "\\ruling_PBRW4.json", encoding="utf-8"))
mb = {b["boundary"]: b for b in mine["boundary_rulings"]}
for b in (br or []):
    if b.get("boundary") in mb:
        print(" B", b["boundary"], "first:", b.get("decision"), b.get("confidence"), "| fresh:", mb[b["boundary"]]["decision"], mb[b["boundary"]]["confidence"])
        print("    first why:", (b.get("why") or "")[:420])
        print("    first would_change:", (b.get("would_change_it") or "")[:260])
print("first boundaries listed", [b.get("boundary") for b in (br or [])])
acc_b = open(SP + r"\Rev\review\accepted\W4_rows.jsonl", "rb").read()
open(W + "\\W4_rows_accepted.jsonl", "wb").write(acc_b)
acc = [json.loads(l) for l in acc_b.decode("utf-8").split("\n") if l.strip()]
cor = [json.loads(l) for l in open(W + "\\W4_rows_corrected.jsonl", encoding="utf-8").read().split("\n") if l.strip()]
land = [json.loads(l) for l in open(W + "\\W4_rows.jsonl", encoding="utf-8").read().split("\n") if l.strip()]
for a, c, l in list(zip(acc, cor, land))[:6]:
    for k in a:
        if a[k] != c[k]:
            if isinstance(a[k], str):
                i = 0
                while i < min(len(a[k]), len(c[k])) and a[k][i] == c[k][i]:
                    i += 1
                print("DIFF", a["decision_id"], k, "| accepted==landed:", a[k] == l[k], "| acc:", a[k][max(0, i - 40):i + 110].replace("\n", " "), "| fresh:", c[k][max(0, i - 40):i + 110].replace("\n", " "))
            else:
                print("DIFF", a["decision_id"], k, "non-string; accepted==landed:", a[k] == l[k])
fer_first = [x["finding_id"] for x in fr.get("for_fable_end_review", [])]
print("first FER ids (all)", fer_first)
print("first end_review len", len(fr.get("end_review", [])), "dismissed", len(fr.get("dismissed", [])))
