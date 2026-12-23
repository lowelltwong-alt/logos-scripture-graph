"""After K3 and K4: two questions that quoted the wrong grade name. Questions about wording go to open_questions.v1.md, because the index reads every question in this file as an open doubt about the passage's division. usage: fix_questions_2.py QUESTIONS FINAL_DISPUTES OUT"""
import json, sys
sys.dont_write_bytecode = True
Q, F = (json.load(open(p, encoding="utf-8")) for p in sys.argv[1:3]); E = {e["decision_id"]: e for e in F["entries"]}; n = 0
for q in Q["questions"]:
    if "held low" in q["what"]:
        assert len(q["decision_ids"]) == 1; q["what"], q["corrected_after"] = E[q["decision_ids"][0]]["still_open"].split(" The Fable reader")[0].split(" The Sonnet reader")[0].replace(" For the end review.", "").strip(), "K3-12, K4-20"; n += 1
assert n == 2 and not any("held low" in q["what"] for q in Q["questions"]) and max(q["n"] for q in Q["questions"]) == len(Q["questions"]) == 29
Q["wording_questions"] = "Four more questions for the same review stand in fable_end_review/open_questions.v1.md, G to J. They ask about words and not about a division: how the row at 14:12-16 words its rival; five rows that say low for the grade medium_low; seven reasons that don't say what holds them at medium; 44 findings about things the record could also say. They are named here so that nobody misses them, because the index does not show them."
open(sys.argv[3], "w", encoding="utf-8", newline="\n").write(json.dumps(Q, ensure_ascii=False, indent=1) + "\n"); print(len(Q["questions"]), "questions; reworded:", [(q["n"], q["what"]) for q in Q["questions"] if q.get("corrected_after") == "K3-12, K4-20"])
