"""The end-review questions quote the open points of disputes.json, so the readers' corrections go into them too. usage: fix_questions.py QUESTIONS FINAL_DISPUTES OUT"""
import json, sys
sys.dont_write_bytecode = True
Q, F = (json.load(open(p, encoding="utf-8")) for p in sys.argv[1:3]); f = {e["decision_id"]: e["still_open"].replace(" For the end review.", "").strip() for e in F["entries"]}
NEW = {5: (f["W4-001"], "K1-18"), 10: (f["W4-011"], "K1-21"), 12: (f["W6-003"], "K1-30"), 28: (f["W11-009"], "K2-26"),
       14: ("Whether 10:23-31 is one section. The Sonnet reader called it a near-equal call. The Fable reader wrote that the row calls the split a choice between near equals, and that medium_low is right.", "K2-02"),
       27: ("Whether 15:40-41 stands alone, ends the death or opens the burial. All three readers who marked their own breaks here, the two full readers and the confirm reader, drew one at 15:39/15:40 before seeing our rows, and all three had read the book plan before that. Afterwards all three kept 15:33-41 whole: the two full readers called it close, and the confirm reader wrote that both readings are supportable.", "the coordinating session's ruling R72")}
for q in Q["questions"]:
    if q["n"] in NEW: q["what"], q["corrected_after"] = NEW[q["n"]]
s = json.dumps(Q, ensure_ascii=False, indent=1); assert "asked for it to go" not in s; open(sys.argv[3], "w", encoding="utf-8", newline="\n").write(s + "\n"); print(len(Q["questions"]), "questions,", len(NEW), "reworded")
