"""R6c record-reader kit: todo_R6c.json (mk_r6_kit.py's todo logic) and BRIEF_WBR6c.template.md derived from the installed
BRIEF_WBR6.template.md by replacing only its reader-specific parts. usage: mk_r6c_kit.py PAPERS_DIR KIT_DIR ROWS"""
import hashlib, json, re, sys
from pathlib import Path
PD, KD, ROWS = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]); KD.mkdir(parents=True, exist_ok=True)
R = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"); sha = lambda b: hashlib.sha256(b).hexdigest()
M = json.loads((PD / "papers.json").read_text(encoding="utf-8")); ID = {r["span"]: r["decision_id"] for r in map(json.loads, ROWS.read_text(encoding="utf-8").splitlines())}; assert sha(ROWS.read_bytes()) == M["rows_sha256"]
r = M["readers"][0]; w = r["reader"]; assert w == "R6c"; att = "rev_record_check_r6c_a1"
todo = {"schema": "m8_record_todo.v1", "book": "Rev", "reader": w, "attempt": att, "rows_sha256": M["rows_sha256"], "disputes_sha256": M["disputes_sha256"], "reasons": [{"file": x["file"], "sha256": x["sha256"], "ids": [ID[s] for p in x["passages"] for s in p]} for x in r["reasons"]],
        "records": [{"file": x["file"], "sha256": x["sha256"], "ids": [[ID[s] for s in p] for p in x["passages"]]} for x in r["records"]], "span": {ID[s]: s for x in r["reasons"] for p in x["passages"] for s in p}}
(KD / "todo_R6c.json").write_text(json.dumps(todo, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
T = (R / "phase0_lanes/BRIEF_WBR6.template.md").read_text(encoding="utf-8")
sub = [("RECORD READER BRIEF R6:", "RECORD READER BRIEF R6c:"),
       ("You are record reader R6, a sixth reader added for three passages that became hard after the first five had read the record; these three passages are yours alone.",
        "You are record reader R6c, a fresh reader of three passages whose record was corrected after an earlier reader had read it; these three passages are yours alone. Each passage's records now also print what the merged close checkers wrote on it, copied from their own records."),
       ("rev_record_check_r6_a1", att), ("R6_A01", "R6c_A01"), ("R6_B01", "R6c_B01"), ("R6_B02", "R6c_B02"), ("R6-01", "R6c-01"), ("todo_R6.json", "todo_R6c.json"), ("record_check_R6.json", "record_check_R6c.json")]
for a, b in sub:
    assert a in T, a[:70]; T = T.replace(a, b)
left = sorted({x.group(0) for x in re.finditer(r"\bR6(?!c)\w*|\br6(?!c)\w*|\bsixth\b", T)}); print("left over:", left)
(KD / "BRIEF_WBR6c.template.md").write_text(T, encoding="utf-8", newline="\n"); print("todo_R6c", sha((KD / "todo_R6c.json").read_bytes())[:12], "| template", sha(T.encode())[:12], len(T))
